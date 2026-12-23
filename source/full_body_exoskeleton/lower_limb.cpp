#include "lower_limb.h"

void LowerLimb::begin(
    Actuator* actuatorRef,
    Sensors* sensorsRef
) {

    actuator = actuatorRef;
    sensors = sensorsRef;

    Serial.println("Lower limb module initialized.");
}

bool LowerLimb::setHipAngle(
    bool left,
    float angle
) {

    if (actuator == nullptr) {
        return false;
    }

    JointID joint = left
        ? LEFT_HIP
        : RIGHT_HIP;

    return actuator->setAngle(joint, angle);
}

bool LowerLimb::setKneeAngle(
    bool left,
    float angle
) {

    if (actuator == nullptr) {
        return false;
    }

    JointID joint = left
        ? LEFT_KNEE
        : RIGHT_KNEE;

    return actuator->setAngle(joint, angle);
}

void LowerLimb::update() {

    // Sensor monitoring is handled by the main controller.
}

void LowerLimb::printStatus() {

    if (sensors == nullptr) {
        return;
    }

    Serial.println("--- LOWER LIMB STATUS ---");

    Serial.print("Left Hip: ");
    Serial.println(
        sensors->getEncoderCount(LEFT_HIP)
    );

    Serial.print("Right Hip: ");
    Serial.println(
        sensors->getEncoderCount(RIGHT_HIP)
    );

    Serial.print("Left Knee: ");
    Serial.println(
        sensors->getEncoderCount(LEFT_KNEE)
    );

    Serial.print("Right Knee: ");
    Serial.println(
        sensors->getEncoderCount(RIGHT_KNEE)
    );
}