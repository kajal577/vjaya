#ifndef SAFETY_H
#define SAFETY_H

#include <Arduino.h>

#include "config.h"

class Safety {

public:

    void begin();

    void update();

    bool isSafe();

    bool isEmergencyStopActive();

    bool reset();

    bool isFaultLatched();

private:

    bool faultLatched = false;

};

#endif