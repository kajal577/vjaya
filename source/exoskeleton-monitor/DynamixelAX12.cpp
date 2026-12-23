#include "DynamixelAX12.h"
#include "Config.h"

#define INST_PING  0x01
#define INST_READ  0x02

#define REG_PRESENT_POSITION  36
#define REG_PRESENT_VOLTAGE   42
#define REG_PRESENT_TEMP      43

DynamixelAX12::DynamixelAX12(HardwareSerial &serialPort)
  : serial(serialPort) {
}

void DynamixelAX12::begin(
  uint32_t baudRate,
  int rxPin,
  int txPin
) {
  serial.begin(
    baudRate,
    SERIAL_8N1,
    rxPin,
    txPin
  );
}

uint8_t DynamixelAX12::calculateChecksum(
  const uint8_t *packet,
  uint8_t length
) {
  uint16_t sum = 0;

  for (uint8_t i = 2; i < length; i++) {
    sum += packet[i];
  }

  return (uint8_t)(~sum);
}

bool DynamixelAX12::transact(
  uint8_t id,
  uint8_t instruction,
  const uint8_t *parameters,
  uint8_t parameterCount,
  uint8_t *response,
  uint8_t &responseLength,
  uint8_t &error
) {
  uint8_t packet[16];

  uint8_t packetLength = parameterCount + 6;

  packet[0] = 0xFF;
  packet[1] = 0xFF;
  packet[2] = id;
  packet[3] = parameterCount + 2;
  packet[4] = instruction;

  for (uint8_t i = 0; i < parameterCount; i++) {
    packet[5 + i] = parameters[i];
  }

  packet[5 + parameterCount] =
    calculateChecksum(packet, 5 + parameterCount);

  while (serial.available()) {
    serial.read();
  }

  serial.write(packet, packetLength);
  serial.flush();

  // Allow the automatic-direction adapter to switch to receive.
  delay(DXL_SETTLE_MS);

  uint32_t start = millis();

  uint8_t state = 0;
  uint8_t index = 0;
  uint8_t expectedLength = 0;

  responseLength = 0;
  error = 0;

  while (millis() - start < DXL_TIMEOUT_MS) {

    if (!serial.available()) {
      delay(1);
      continue;
    }

    uint8_t value = serial.read();

    if (state == 0) {
      if (value == 0xFF) {
        state = 1;
      }
    }
    else if (state == 1) {
      if (value == 0xFF) {
        state = 2;
      } else {
        state = 0;
      }
    }
    else {
      if (index == 0) {
        response[0] = value;
        index = 1;
      }
      else if (index == 1) {
        response[1] = value;
        expectedLength = value + 2;

        if (expectedLength > 16 || expectedLength < 2) {
          return false;
        }

        index = 2;
      }
      else {
        if (index >= 16) {
          return false;
        }

        response[index++] = value;

        if (index >= expectedLength) {
          responseLength = index;

          // Validate status packet checksum.
          uint16_t sum = 0;

          for (uint8_t i = 0; i < responseLength; i++) {
            sum += response[i];
          }

          if ((sum & 0xFF) != 0xFF) {
            return false;
          }

          error = response[2];

          return true;
        }
      }
    }
  }

  return false;
}

bool DynamixelAX12::ping(uint8_t id) {
  uint8_t response[16];
  uint8_t responseLength = 0;
  uint8_t error = 0;

  return transact(
    id,
    INST_PING,
    nullptr,
    0,
    response,
    responseLength,
    error
  );
}

bool DynamixelAX12::readRegister(
  uint8_t id,
  uint8_t address,
  uint8_t size,
  uint8_t *data,
  uint8_t &error
) {
  uint8_t parameters[2] = {
    address,
    size
  };

  uint8_t response[16];
  uint8_t responseLength = 0;

  bool success = transact(
    id,
    INST_READ,
    parameters,
    2,
    response,
    responseLength,
    error
  );

  if (!success) {
    return false;
  }

  if (responseLength != size + 4) {
    return false;
  }

  for (uint8_t i = 0; i < size; i++) {
    data[i] = response[3 + i];
  }

  return true;
}

bool DynamixelAX12::readPosition(
  uint8_t id,
  int &position
) {
  uint8_t data[2];
  uint8_t error = 0;

  if (!readRegister(
    id,
    REG_PRESENT_POSITION,
    2,
    data,
    error
  )) {
    return false;
  }

  position = data[0] | (data[1] << 8);

  return true;
}

bool DynamixelAX12::readVoltage(
  uint8_t id,
  float &voltage
) {
  uint8_t data[1];
  uint8_t error = 0;

  if (!readRegister(
    id,
    REG_PRESENT_VOLTAGE,
    1,
    data,
    error
  )) {
    return false;
  }

  voltage = data[0] * 0.1f;

  return true;
}

bool DynamixelAX12::readTemperature(
  uint8_t id,
  int &temperature
) {
  uint8_t data[1];
  uint8_t error = 0;

  if (!readRegister(
    id,
    REG_PRESENT_TEMP,
    1,
    data,
    error
  )) {
    return false;
  }

  temperature = data[0];

  return true;
}

bool DynamixelAX12::readMonitoringData(
  uint8_t id,
  AX12Data &data
) {
  data.positionValid = readPosition(
    id,
    data.position
  );

  data.voltageValid = readVoltage(
    id,
    data.voltage
  );

  data.temperatureValid = readTemperature(
    id,
    data.temperature
  );

  data.hardwareError = 0;

  return (
    data.positionValid &&
    data.voltageValid &&
    data.temperatureValid
  );
}