
#ifndef CONFIG_H
#define CONFIG_H

#include <Arduino.h>

// Number of servo motors
#define SERVO_COUNT 12

// Arduino Mega servo signal pins
static const uint8_t SERVO_PINS[SERVO_COUNT] = {
    2, 3, 4, 5, 6, 7,
    8, 9, 10, 11, 12, 13
};

// Servo movement configuration
#define SERVO_CENTER_ANGLE 90
#define SERVO_MIN_ANGLE    60
#define SERVO_MAX_ANGLE    120

// Wave movement settings
#define WAVE_AMPLITUDE       25.0
#define WAVE_FREQUENCY       0.5
#define PHASE_DIFFERENCE     0.523599

// Movement update interval
#define UPDATE_INTERVAL_MS 20

// Initial delay after servo initialization
#define STARTUP_DELAY_MS 1000

#endif
