#include "safety.h"

void Safety::begin() {

    pinMode(
        EMERGENCY_STOP_PIN,
        INPUT_PULLUP
    );

    faultLatched = false;

    Serial.println("Safety module initialized.");
}

bool Safety::isEmergencyStopActive() {

    return digitalRead(EMERGENCY_STOP_PIN) ==
           EMERGENCY_STOP_ACTIVE;
}

void Safety::update() {

    if (isEmergencyStopActive()) {

        if (!faultLatched) {

            Serial.println(
                "EMERGENCY STOP ACTIVATED!"
            );

        }

        faultLatched = true;
    }
}

bool Safety::isSafe() {

    return !faultLatched &&
           !isEmergencyStopActive();
}

bool Safety::reset() {

    if (isEmergencyStopActive()) {

        Serial.println(
            "RESET DENIED: Emergency stop is active."
        );

        return false;
    }

    faultLatched = false;

    Serial.println("Safety fault reset.");

    return true;
}

bool Safety::isFaultLatched() {

    return faultLatched;
}