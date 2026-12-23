#ifndef ACTUATOR_H
#define ACTUATOR_H

#include <Arduino.h>
#include <Adafruit_PWMServoDriver.h>

#include "config.h"

class Actuator {

public:

    bool begin();

    bool setAngle(JointID joint, float angle);

    void disableAll();

    void disableJoint(JointID joint);

    float getCommandedAngle(JointID joint);

    bool isInitialized();

private:

    Adafruit_PWMServoDriver pwm =
        Adafruit_PWMServoDriver(PCA9685_ADDRESS);

    float commandedAngles[JOINT_COUNT];

    bool initialized = false;

    uint16_t angleToPulse(float angle);

};

#endif