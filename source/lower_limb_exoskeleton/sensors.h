
#pragma once

#include <Arduino.h>
#include "actuator.h"

struct JointSensorReading {
    long rawCount;
    float angleDeg;
};

class SensorController {
public:
    bool begin();
    void update();

    JointSensorReading getReading(JointId joint) const;

    void zeroAll();

    bool withinConfiguredLimits() const;

private:
    static void IRAM_ATTR hipEncoderISR();
    static void IRAM_ATTR kneeEncoderISR();
    static void IRAM_ATTR ankleEncoderISR();

    static volatile long _hipCount;
    static volatile long _kneeCount;
    static volatile long _ankleCount;

    static volatile uint8_t _hipLastState;
    static volatile uint8_t _kneeLastState;
    static volatile uint8_t _ankleLastState;

    long _hipZero = 0;
    long _kneeZero = 0;
    long _ankleZero = 0;

    float countsToDegrees(
        long count,
        long zero,
        float countsPerRev
    ) const;
};
