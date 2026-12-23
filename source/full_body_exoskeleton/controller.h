#ifndef CONTROLLER_H
#define CONTROLLER_H

#include <Arduino.h>

#include "config.h"
#include "actuator.h"
#include "sensors.h"
#include "upper_limb.h"
#include "lower_limb.h"
#include "safety.h"

class Controller {

public:

    bool begin();

    void update();

    void processSerial();

    bool setJointAngle(
        JointID joint,
        float angle
    );

    void printSystemStatus();

private:

    Actuator actuator;
    Sensors sensors;

    UpperLimb upperLimb;
    LowerLimb lowerLimb;

    Safety safety;

    bool initialized = false;

    void handleCommand(String command);

    void printHelp();

    void printEncoderData();

};

#endif