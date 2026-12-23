
#include "safety.h"
#include "config.h"

void SafetyController::begin() {

    pinMode(
        Config::ESTOP_PIN,
        INPUT_PULLUP
    );

    _latched = false;
    _faultReason = "None";
}

bool SafetyController::update(
    const SensorController &sensors
) {

    // Active LOW emergency-stop status

    if (digitalRead(Config::ESTOP_PIN) == LOW) {

        _latched = true;

        _faultReason =
            "Emergency-stop input active";
    }

    // Encoder angle monitoring

    if (!sensors.withinConfiguredLimits()) {

        _latched = true;

        _faultReason =
            "Encoder angle limit exceeded";
    }

    return !_latched;
}

bool SafetyController::isLatched() const {

    return _latched;
}

bool SafetyController::resetIfSafe(
    bool estopReleased
) {

    if (!estopReleased) {
        return false;
    }

    _latched = false;

    _faultReason = "None";

    return true;
}

const char* SafetyController::faultReason() const {

    return _faultReason;
}
