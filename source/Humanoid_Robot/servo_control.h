
#ifndef SERVO_CONTROL_H
#define SERVO_CONTROL_H

#include <Arduino.h>

void servoBegin();
void setHomePose();

void moveServoSmooth(
    uint8_t servoIndex,
    int targetAngle,
    uint8_t stepDelayMs = 10
);

void writeServoAngle(
    uint8_t servoIndex,
    int angle
);

#endif
