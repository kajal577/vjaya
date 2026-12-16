
#include <Arduino.h>
#include "config.h"
#include "flame_sensor.h"

void flameSensorBegin() {

    pinMode(FLAME_LEFT_PIN, INPUT);
    pinMode(FLAME_CENTER_PIN, INPUT);
    pinMode(FLAME_RIGHT_PIN, INPUT);

}

bool isLeftFlameDetected() {

    return digitalRead(FLAME_LEFT_PIN) == FLAME_ACTIVE_STATE;

}

bool isCenterFlameDetected() {

    return digitalRead(FLAME_CENTER_PIN) == FLAME_ACTIVE_STATE;

}

bool isRightFlameDetected() {

    return digitalRead(FLAME_RIGHT_PIN) == FLAME_ACTIVE_STATE;

}

bool isAnyFlameDetected() {

    return isLeftFlameDetected() ||
           isCenterFlameDetected() ||
           isRightFlameDetected();

}
