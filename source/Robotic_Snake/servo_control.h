
#ifndef SERVO_CONTROL_H
#define SERVO_CONTROL_H

#include <Arduino.h>

void initializeServos();

void setServoAngle(uint8_t servoIndex, float angle);

void moveAllServosToCenter();

void detachAllServos();

#endif
