#include "Config.h"
#include "DynamixelAX12.h"

HardwareSerial DynamixelSerial(2);

DynamixelAX12 servo(DynamixelSerial);

AX12Data servoData;

unsigned long lastMonitorTime = 0;

bool servoConnected = false;

void printSeparator() {
  Serial.println("--------------------------------");
}

void printDiagnostics() {

  Serial.println("\nVJaYa Exoskeleton Monitor");

  printSeparator();

  Serial.print("Servo ID: ");
  Serial.println(DXL_ID);

  Serial.print("Connection: ");
  Serial.println(
    servoConnected ? "CONNECTED" : "NOT CONNECTED"
  );

  if (!servoConnected) {
    Serial.println("FAULT: Dynamixel communication timeout");
    printSeparator();
    return;
  }

  if (servoData.positionValid) {
    Serial.print("Present Position: ");
    Serial.println(servoData.position);
  } else {
    Serial.println("FAULT: Position reading failed");
  }

  if (servoData.voltageValid) {
    Serial.print("Voltage: ");
    Serial.print(servoData.voltage, 1);
    Serial.println(" V");

    if (
      servoData.voltage < MIN_SERVO_VOLTAGE ||
      servoData.voltage > MAX_SERVO_VOLTAGE
    ) {
      Serial.println("WARNING: Voltage outside configured range");
    }
  } else {
    Serial.println("FAULT: Voltage reading failed");
  }

  if (servoData.temperatureValid) {
    Serial.print("Temperature: ");
    Serial.print(servoData.temperature);
    Serial.println(" C");

    if (servoData.temperature >= MAX_SERVO_TEMPERATURE) {
      Serial.println("WARNING: Temperature threshold reached");
    }
  } else {
    Serial.println("FAULT: Temperature reading failed");
  }

  Serial.print("Dynamixel Hardware Error Bits: 0x");
  Serial.println(servoData.hardwareError, HEX);

  if (servoData.hardwareError != 0) {
    Serial.println("WARNING: Dynamixel reports a hardware error");
  }

  bool estopActive = digitalRead(ESTOP_PIN) == LOW;

  Serial.print("E-Stop Input: ");
  Serial.println(estopActive ? "ACTIVE" : "INACTIVE");

  if (estopActive) {
    Serial.println("WARNING: E-Stop input is active");
  }

  printSeparator();
}

void setup() {

  Serial.begin(115200);

  delay(1000);

  pinMode(ESTOP_PIN, INPUT_PULLUP);

  Serial.println();
  Serial.println("VJaYa Robotics");
  Serial.println("AX-12A Exoskeleton Monitoring Firmware");

  DynamixelSerial.setTimeout(DXL_TIMEOUT_MS);

  servo.begin(
    DXL_BAUDRATE,
    DXL_RX_PIN,
    DXL_TX_PIN
  );

  Serial.println("Initializing Dynamixel communication...");

  delay(500);

  servoConnected = servo.ping(DXL_ID);

  if (servoConnected) {
    Serial.println("AX-12A detected.");
  } else {
    Serial.println("AX-12A not detected.");
    Serial.println("Check wiring, power, ID and baud rate.");
  }
}

void loop() {

  if (millis() - lastMonitorTime >= MONITOR_INTERVAL_MS) {

    lastMonitorTime = millis();

    servoConnected = servo.ping(DXL_ID);

    if (servoConnected) {
      servo.readMonitoringData(
        DXL_ID,
        servoData
      );
    } else {
      servoData.positionValid = false;
      servoData.voltageValid = false;
      servoData.temperatureValid = false;
      servoData.hardwareError = 0;
    }

    printDiagnostics();
  }
}