#ifndef CONFIG_H
#define CONFIG_H

#include <Arduino.h>

// -------------------------------
// SYSTEM CONFIGURATION
// -------------------------------

#define SYSTEM_NAME "VJaYa Full Body Exoskeleton"

#define SERIAL_BAUD 115200

// I2C configuration
#define I2C_SDA 21
#define I2C_SCL 22

#define PCA9685_ADDRESS 0x40
#define MCP23017_ADDRESS 0x20

// Emergency stop input
#define EMERGENCY_STOP_PIN 27

// Emergency stop is active LOW
#define EMERGENCY_STOP_ACTIVE LOW

// Servo configuration
#define SERVO_FREQUENCY 50

#define SERVO_MIN_PULSE 500
#define SERVO_MAX_PULSE 2500

#define SERVO_MIN_ANGLE 20
#define SERVO_MAX_ANGLE 160

#define SERVO_START_ANGLE 90

// Encoder configuration
#define ENCODER_COUNT 8

// Maximum accepted encoder count change per loop.
// This is a diagnostic threshold, not a certified safety limit.
#define ENCODER_MAX_DELTA 500

// -------------------------------
// JOINT IDENTIFIERS
// -------------------------------

enum JointID {

    LEFT_SHOULDER = 0,
    RIGHT_SHOULDER,

    LEFT_ELBOW,
    RIGHT_ELBOW,

    LEFT_HIP,
    RIGHT_HIP,

    LEFT_KNEE,
    RIGHT_KNEE,

    JOINT_COUNT

};

// -------------------------------
// JOINT NAMES
// -------------------------------

static const char* JOINT_NAMES[JOINT_COUNT] = {

    "Left Shoulder",
    "Right Shoulder",

    "Left Elbow",
    "Right Elbow",

    "Left Hip",
    "Right Hip",

    "Left Knee",
    "Right Knee"

};

// PCA9685 channels
static const uint8_t SERVO_CHANNELS[JOINT_COUNT] = {

    0, 1, 2, 3, 4, 5, 6, 7

};

// MCP23017 encoder pins
static const uint8_t ENCODER_A_PINS[JOINT_COUNT] = {

    0, 2, 4, 6, 8, 10, 12, 14

};

static const uint8_t ENCODER_B_PINS[JOINT_COUNT] = {

    1, 3, 5, 7, 9, 11, 13, 15

};

// Encoder counts per degree.
// Set these values after calibrating each joint.
static const float ENCODER_COUNTS_PER_DEGREE[JOINT_COUNT] = {

    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0

};

#endif