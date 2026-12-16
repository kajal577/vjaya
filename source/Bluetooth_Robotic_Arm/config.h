
#ifndef CONFIG_H
#define CONFIG_H

#include <Arduino.h>

#define BLUETOOTH_RX_PIN 2
#define BLUETOOTH_TX_PIN 3

#define BLUETOOTH_BAUD_RATE 9600

#define SERVO_COUNT 4

const uint8_t SERVO_PINS[SERVO_COUNT] = {
    4, 5, 6, 7
};

const uint8_t SERVO_HOME_ANGLES[SERVO_COUNT] = {
    90, 90, 90, 90
};

#define SERVO_MIN_ANGLE 0
#define SERVO_MAX_ANGLE 180

#define BLUETOOTH_BUFFER_SIZE 32

#endif
