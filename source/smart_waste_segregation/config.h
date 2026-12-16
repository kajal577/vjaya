
#ifndef CONFIG_H
#define CONFIG_H

#include <Arduino.h>

// Sensor pins
const int IR_SENSOR_PIN = 2;
const int METAL_SENSOR_PIN = 3;
const int MOISTURE_SENSOR_PIN = A0;

// Servo pin
const int SORTING_SERVO_PIN = 9;

// Sensor detection logic
const int IR_DETECTED_STATE = LOW;
const int METAL_DETECTED_STATE = LOW;

// Moisture threshold
const int WET_THRESHOLD = 500;

// Servo positions
const int SERVO_HOME_ANGLE = 90;
const int SERVO_METAL_ANGLE = 25;
const int SERVO_WET_ANGLE = 90;
const int SERVO_DRY_ANGLE = 155;

// Timing
const unsigned long SERVO_HOLD_TIME_MS = 1200;
const unsigned long CLEAR_WAIT_TIMEOUT_MS = 5000;

#endif
