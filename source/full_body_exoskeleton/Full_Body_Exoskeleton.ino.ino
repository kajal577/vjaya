/*
  ================================================
       VJaYa Robotics
       FULL BODY EXOSKELETON
  ================================================

  Controller:
      ESP32 DevKit V1

  Actuators:
      Servo Motors

  Sensors:
      Rotary Encoders

  Servo Driver:
      PCA9685

  Encoder Interface:
      MCP23017

  Architecture:
      Modular Arduino C++

  Modules:
      Actuator
      Sensors
      Upper Limb
      Lower Limb
      Controller
      Safety

  ================================================
*/

#include <Arduino.h>
#include <Wire.h>

#include "config.h"
#include "controller.h"

// Main controller object
Controller exoskeletonController;

// System initialization
void setup() {

    Serial.begin(SERIAL_BAUD);

    Serial.setTimeout(20);

    delay(1000);

    Serial.println();
    Serial.println("================================");

    Serial.println("VJaYa Robotics");

    Serial.println("Full Body Exoskeleton");

    Serial.println("ESP32 DevKit V1");

    Serial.println("================================");

    // Initialize I2C
    Wire.begin(
        I2C_SDA,
        I2C_SCL
    );

    Wire.setClock(100000);

    // Initialize complete system
    if (!exoskeletonController.begin()) {

        Serial.println();

        Serial.println(
            "SYSTEM INITIALIZATION FAILED!"
        );

        Serial.println(
            "Check hardware connections."
        );

        while (true) {

            delay(1000);

        }
    }

    Serial.println();

    Serial.println(
        "VJaYa Full Body Exoskeleton Ready."
    );

    Serial.println(
        "Type HELP in Serial Monitor."
    );
}

// Main execution loop
void loop() {

    // Update sensor readings
    // Check emergency stop
    // Monitor system safety
    // Update limb modules

    exoskeletonController.update();

    // Receive serial commands
    exoskeletonController.processSerial();

    delay(2);
}