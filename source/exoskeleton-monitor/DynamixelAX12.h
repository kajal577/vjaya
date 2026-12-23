#ifndef DYNAMIXEL_AX12_H
#define DYNAMIXEL_AX12_H

#include <Arduino.h>

struct AX12Data {
  int position;
  float voltage;
  int temperature;
  uint8_t hardwareError;

  bool positionValid;
  bool voltageValid;
  bool temperatureValid;
};

class DynamixelAX12 {
public:
  DynamixelAX12(HardwareSerial &serialPort);

  void begin(uint32_t baudRate, int rxPin, int txPin);

  bool ping(uint8_t id);

  bool readPosition(uint8_t id, int &position);
  bool readVoltage(uint8_t id, float &voltage);
  bool readTemperature(uint8_t id, int &temperature);

  bool readMonitoringData(uint8_t id, AX12Data &data);

private:
  HardwareSerial &serial;

  bool readRegister(
    uint8_t id,
    uint8_t address,
    uint8_t size,
    uint8_t *data,
    uint8_t &error
  );

  bool transact(
    uint8_t id,
    uint8_t instruction,
    const uint8_t *parameters,
    uint8_t parameterCount,
    uint8_t *response,
    uint8_t &responseLength,
    uint8_t &error
  );

  uint8_t calculateChecksum(
    const uint8_t *packet,
    uint8_t length
  );
};

#endif