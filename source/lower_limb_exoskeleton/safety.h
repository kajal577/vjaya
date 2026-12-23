
#pragma once

#include <Arduino.h>
#include "sensors.h"
#include "actuator.h"

class SafetyController {

public:
    void begin();

    bool update(
        const SensorController &sensors
    );

    bool isLatched() const;

    bool resetIfSafe(
        bool estopReleased
    );

    const char* faultReason() const;

private:
    bool _latched = false;

    const char* _faultReason = "None";
};
