#ifndef UPPER_LIMB_H
#define UPPER_LIMB_H

#include <Arduino.h>

#include "actuator.h"
#include "sensors.h"

class UpperLimb {

public:

    void begin(Actuator* actuator, Sensors* sensors);

    bool setShoulderAngle(bool left, float angle);

    bool setElbowAngle(bool left, float angle);

    void update();

    void printStatus();

private:

    Actuator* actuator;
    Sensors* sensors;

};

#endif