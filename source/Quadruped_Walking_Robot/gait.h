
#ifndef GAIT_H
#define GAIT_H

#include <Arduino.h>
#include <Adafruit_PWMServoDriver.h>

extern Adafruit_PWMServoDriver pwm;

void initializeServos();
void setServoAngle(uint8_t channel, int angle);
void setLeg(uint8_t leg, int hipAngle, int kneeAngle);
void standPosition();
void stopWalking();
void walkForward();
void walkBackward();

#endif
