#ifndef LOWER_LIMB_H
#define LOWER_LIMB_H

#include <Arduino.h>

#include "actuator.h"
#include "sensors.h"

class LowerLimb {

public:

    void begin(Actuator* actuator, Sensors* sensors);

    bool setHipAngle(bool left, float angle);

    bool setKneeAngle(bool left, float angle);

    void update();

    void printStatus();

private:

    Actuator* actuator;
    Sensors* sensors;

};

#endif