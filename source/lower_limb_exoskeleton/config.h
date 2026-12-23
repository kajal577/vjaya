
#pragma once

#include <Arduino.h>

namespace Config {

    // Servo signal pins
    constexpr uint8_t HIP_SERVO_PIN = 18;
    constexpr uint8_t KNEE_SERVO_PIN = 19;
    constexpr uint8_t ANKLE_SERVO_PIN = 23;

    // Encoder pins: A and B
    constexpr uint8_t HIP_ENCODER_A = 32;
    constexpr uint8_t HIP_ENCODER_B = 33;

    constexpr uint8_t KNEE_ENCODER_A = 25;
    constexpr uint8_t KNEE_ENCODER_B = 26;

    constexpr uint8_t ANKLE_ENCODER_A = 27;
    constexpr uint8_t ANKLE_ENCODER_B = 14;

    // MPU6050 I2C
    constexpr uint8_t I2C_SDA_PIN = 21;
    constexpr uint8_t I2C_SCL_PIN = 22;

    // Active LOW emergency-stop status input
    constexpr uint8_t ESTOP_PIN = 13;

    // Servo PWM
    constexpr uint16_t SERVO_MIN_US = 1000;
    constexpr uint16_t SERVO_MAX_US = 2000;
    constexpr uint16_t SERVO_FREQUENCY_HZ = 50;

    // Conservative bench-test command limits
    constexpr float HIP_SERVO_MIN_DEG = 70.0f;
    constexpr float HIP_SERVO_MAX_DEG = 110.0f;

    constexpr float KNEE_SERVO_MIN_DEG = 70.0f;
    constexpr float KNEE_SERVO_MAX_DEG = 110.0f;

    constexpr float ANKLE_SERVO_MIN_DEG = 70.0f;
    constexpr float ANKLE_SERVO_MAX_DEG = 110.0f;

    // Encoder calibration
    // Change according to your actual encoder and gearbox.
    constexpr float HIP_COUNTS_PER_REV = 1440.0f;
    constexpr float KNEE_COUNTS_PER_REV = 1440.0f;
    constexpr float ANKLE_COUNTS_PER_REV = 1440.0f;

    // Encoder software limits for unloaded bench testing
    constexpr float HIP_ENCODER_LIMIT_DEG = 45.0f;
    constexpr float KNEE_ENCODER_LIMIT_DEG = 45.0f;
    constexpr float ANKLE_ENCODER_LIMIT_DEG = 45.0f;

    constexpr uint32_t SERIAL_BAUD = 115200;
    constexpr uint32_t SENSOR_PRINT_INTERVAL_MS = 250;
    constexpr uint32_t COMMAND_LINE_MAX = 80;
}
