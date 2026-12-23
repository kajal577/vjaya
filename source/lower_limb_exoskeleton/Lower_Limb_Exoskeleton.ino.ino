
/*
  VJaYa Robotics
  Lower Limb Exoskeleton

  Controller: ESP32 DevKit V1
  Actuators: PWM Servo Motors
  Sensors: Rotary Encoders
  IMU: MPU6050

  BENCH TEST ONLY.
  NOT FOR HUMAN-WORN OPERATION.

  Serial commands:

  HELP
  STATUS
  ENABLE
  DISABLE
  ZERO

  SET HIP 90
  SET KNEE 90
  SET ANKLE 90

  NEUTRAL
  RESET
*/

#include <Arduino.h>
#include <math.h>

#include "config.h"
#include "actuator.h"
#include "sensors.h"
#include "imu.h"
#include "safety.h"

ActuatorController actuators;
SensorController sensors;
ImuController imu;
SafetyController safety;

String commandBuffer;

uint32_t lastPrintMs = 0;

// =================================
// HELP
// =================================

void printHelp() {

    Serial.println();
    Serial.println("=== VJaYa Lower Limb Exoskeleton ===");

    Serial.println("HELP");
    Serial.println("STATUS");
    Serial.println("ENABLE");
    Serial.println("DISABLE");
    Serial.println("ZERO");

    Serial.println("SET HIP <angle>");
    Serial.println("SET KNEE <angle>");
    Serial.println("SET ANKLE <angle>");

    Serial.println("NEUTRAL");
    Serial.println("RESET");

    Serial.println();
}

// =================================
// JOINT STATUS
// =================================

void printJoint(
    const char* name,
    JointId id
) {

    JointSensorReading reading =
        sensors.getReading(id);

    Serial.print(name);

    Serial.print(" Encoder Count: ");
    Serial.print(reading.rawCount);

    Serial.print(" Encoder Angle: ");
    Serial.print(reading.angleDeg, 2);

    Serial.print(" Servo Command: ");
    Serial.println(
        actuators.getCommandedAngle(id),
        1
    );
}

// =================================
// SYSTEM STATUS
// =================================

void printStatus() {

    Serial.println();
    Serial.println("===== SYSTEM STATUS =====");

    Serial.print("Servo Outputs: ");

    Serial.println(
        actuators.isEnabled() ?
        "ENABLED" : "DISABLED"
    );

    Serial.print("Safety: ");

    Serial.println(
        safety.isLatched() ?
        "FAULT" : "CLEAR"
    );

    Serial.print("Fault Reason: ");

    Serial.println(
        safety.faultReason()
    );

    Serial.print("Emergency Stop: ");

    Serial.println(
        digitalRead(Config::ESTOP_PIN) == LOW ?
        "ACTIVE" : "RELEASED"
    );

    printJoint("HIP", JointId::HIP);
    printJoint("KNEE", JointId::KNEE);
    printJoint("ANKLE", JointId::ANKLE);

    ImuReading r = imu.read();

    Serial.print("IMU: ");

    if (!r.valid) {

        Serial.println("NOT AVAILABLE");

    } else {

        Serial.print("Acceleration: ");

        Serial.print(r.accelX);
        Serial.print(", ");

        Serial.print(r.accelY);
        Serial.print(", ");

        Serial.println(r.accelZ);

        Serial.print("Gyroscope: ");

        Serial.print(r.gyroX);
        Serial.print(", ");

        Serial.print(r.gyroY);
        Serial.print(", ");

        Serial.println(r.gyroZ);
    }

    Serial.println("=========================");
}

// =================================
// ANGLE PARSING
// =================================

bool parseAngle(
    const String &value,
    float &angle
) {

    if (value.length() == 0) {
        return false;
    }

    char* endPtr = nullptr;

    angle = strtof(
        value.c_str(),
        &endPtr
    );

    return
        endPtr != value.c_str() &&
        *endPtr == '\0' &&
        isfinite(angle);
}

// =================================
// COMMAND HANDLER
// =================================

void processCommand(String command) {

    command.trim();
    command.toUpperCase();

    if (command.length() == 0) {
        return;
    }

    // HELP

    if (command == "HELP") {

        printHelp();
        return;
    }

    // STATUS

    if (command == "STATUS") {

        printStatus();
        return;
    }

    // DISABLE

    if (command == "DISABLE") {

        actuators.disable();

        Serial.println(
            "Servo outputs detached."
        );

        return;
    }

    // ZERO

    if (command == "ZERO") {

        sensors.zeroAll();

        Serial.println(
            "Encoder zero positions updated."
        );

        return;
    }

    // RESET

    if (command == "RESET") {

        bool estopReleased =
            digitalRead(Config::ESTOP_PIN) == HIGH;

        if (safety.resetIfSafe(estopReleased)) {

            Serial.println(
                "Software fault cleared. Servos remain disabled."
            );

        } else {

            Serial.println(
                "RESET denied: release emergency stop first."
            );
        }

        return;
    }

    // ENABLE

    if (command == "ENABLE") {

        if (safety.isLatched()) {

            Serial.println(
                "ENABLE denied: safety fault active."
            );

            return;
        }

        if (digitalRead(Config::ESTOP_PIN) == LOW) {

            Serial.println(
                "ENABLE denied: emergency stop active."
            );

            return;
        }

        if (!actuators.enable()) {

            Serial.println(
                "ERROR: Servo attachment failed."
            );

            actuators.disable();

            return;
        }

        Serial.println(
            "Servo signals enabled at centre command."
        );

        return;
    }

    // NEUTRAL

    if (command == "NEUTRAL") {

        if (
            safety.isLatched() ||
            !actuators.isEnabled()
        ) {

            Serial.println(
                "NEUTRAL denied: enable servos and clear fault."
            );

            return;
        }

        actuators.setAllNeutral();

        Serial.println(
            "Neutral commands sent."
        );

        return;
    }

    // SET JOINT ANGLE

    if (command.startsWith("SET ")) {

        int firstSpace =
            command.indexOf(' ');

        int secondSpace =
            command.indexOf(
                ' ',
                firstSpace + 1
            );

        if (secondSpace < 0) {

            Serial.println(
                "Syntax: SET HIP|KNEE|ANKLE <angle>"
            );

            return;
        }

        String jointName =
            command.substring(
                firstSpace + 1,
                secondSpace
            );

        String angleText =
            command.substring(
                secondSpace + 1
            );

        float angle = 0.0f;

        if (!parseAngle(angleText, angle)) {

            Serial.println("Invalid angle.");

            return;
        }

        if (
            safety.isLatched() ||
            !actuators.isEnabled()
        ) {

            Serial.println(
                "Command denied: safety fault or servos disabled."
            );

            return;
        }

        JointId joint;

        if (jointName == "HIP") {

            joint = JointId::HIP;

        } else if (jointName == "KNEE") {

            joint = JointId::KNEE;

        } else if (jointName == "ANKLE") {

            joint = JointId::ANKLE;

        } else {

            Serial.println(
                "Unknown joint. Use HIP, KNEE or ANKLE."
            );

            return;
        }

        if (
            !actuators.setJointAngle(
                joint,
                angle
            )
        ) {

            Serial.println(
                "Angle rejected. Check configured limits."
            );

            return;
        }

        Serial.println(
            "Servo command accepted."
        );

        return;
    }

    Serial.println(
        "Unknown command. Type HELP."
    );
}

// =================================
// SERIAL INPUT
// =================================

void readSerialCommands() {

    while (Serial.available()) {

        char c =
            static_cast<char>(Serial.read());

        if (c == '\n' || c == '\r') {

            if (commandBuffer.length() > 0) {

                processCommand(commandBuffer);

                commandBuffer = "";
            }

        } else if (
            commandBuffer.length() <
            Config::COMMAND_LINE_MAX
        ) {

            commandBuffer += c;

        } else {

            commandBuffer = "";

            Serial.println(
                "Command too long. Cleared."
            );
        }
    }
}

// =================================
// SETUP
// =================================

void setup() {

    Serial.begin(Config::SERIAL_BAUD);

    delay(500);

    Serial.println();

    Serial.println(
        "VJaYa Lower Limb Exoskeleton Starting..."
    );

    Serial.println(
        "BENCH TEST ONLY - DO NOT WEAR."
    );

    sensors.begin();

    actuators.begin();

    safety.begin();

    imu.begin();

    Serial.println(
        "Initialization complete."
    );

    Serial.println(
        "Servo outputs remain disabled."
    );

    printHelp();

    printStatus();
}

// =================================
// MAIN LOOP
// =================================

void loop() {

    readSerialCommands();

    sensors.update();

    // Safety monitoring

    if (!safety.update(sensors)) {

        if (actuators.isEnabled()) {

            actuators.disable();
        }
    }

    // Periodic sensor monitoring

    uint32_t now = millis();

    if (
        now - lastPrintMs >=
        Config::SENSOR_PRINT_INTERVAL_MS
    ) {

        lastPrintMs = now;

        JointSensorReading hip =
            sensors.getReading(JointId::HIP);

        JointSensorReading knee =
            sensors.getReading(JointId::KNEE);

        JointSensorReading ankle =
            sensors.getReading(JointId::ANKLE);

        Serial.print("ENC(deg) H=");

        Serial.print(hip.angleDeg, 1);

        Serial.print(" K=");

        Serial.print(knee.angleDeg, 1);

        Serial.print(" A=");

        Serial.print(ankle.angleDeg, 1);

        Serial.print(" | SERVO=");

        Serial.print(
            actuators.isEnabled() ?
            "ON" : "OFF"
        );

        Serial.print(" | SAFETY=");

        Serial.println(
            safety.isLatched() ?
            "FAULT" : "OK"
        );
    }

    delay(2);
}
