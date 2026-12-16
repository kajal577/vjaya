
#ifndef CONFIG_H
#define CONFIG_H

#include <Arduino.h>

// SERVO PINS
#define LEFT_HIP_PIN       3
#define RIGHT_HIP_PIN      4
#define LEFT_LEG_PIN       5
#define RIGHT_LEG_PIN      6
#define LEFT_ARM_PIN       7
#define RIGHT_ARM_PIN      8
#define HEAD_PIN           9
#define LEFT_ELBOW_PIN     10
#define RIGHT_ELBOW_PIN    11

// VOICE MODULE PINS
#define VOICE_RX_PIN       2
#define VOICE_TX_PIN       12

#define VOICE_BAUD         9600

// SERVO HOME POSITIONS
#define HOME_LEFT_HIP      90
#define HOME_RIGHT_HIP     90
#define HOME_LEFT_LEG      90
#define HOME_RIGHT_LEG     90
#define HOME_LEFT_ARM      70
#define HOME_RIGHT_ARM     110
#define HOME_HEAD          90
#define HOME_LEFT_ELBOW    90
#define HOME_RIGHT_ELBOW   90

// MOVEMENT SETTINGS
#define HIP_SWING_DEG      12
#define LEG_LIFT_DEG       12
#define MOVE_DELAY_MS      12

#endif
