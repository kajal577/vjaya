#include "upper_limb.h"

void UpperLimb::begin(
    Actuator* actuatorRef,
    Sensors* sensorsRef
) {

    actuator = actuatorRef;
    sensors = sensorsRef;

    Serial.println("Upper limb module initialized.");
}

bool UpperLimb::setShoulderAngle(
    bool left,
    float angle
) {

    if (actuator == nullptr) {
        return false;
    }

    JointID joint = left
        ? LEFT_SHOULDER
        : RIGHT_SHOULDER;

    return actuator->setAngle(joint, angle);
}

bool UpperLimb::setElbowAngle(
    bool left,
    float angle
) {

    if (actuator == nullptr) {
        return false;
    }

    JointID joint = left
        ? LEFT_ELBOW
        : RIGHT_ELBOW;

    return actuator->setAngle(joint, angle);
}

void UpperLimb::update() {

    // Sensor monitoring is handled by the main controller.
}

void UpperLimb::printStatus() {

    if (sensors == nullptr) {
        return;
    }

    Serial.println("--- UPPER LIMB STATUS ---");

    Serial.print("Left Shoulder: ");
    Serial.println(
        sensors->getEncoderCount(LEFT_SHOULDER)
    );

    Serial.print("Right Shoulder: ");
    Serial.println(
        sensors->getEncoderCount(RIGHT_SHOULDER)
    );

    Serial.print("Left Elbow: ");
    Serial.println(
        sensors->getEncoderCount(LEFT_ELBOW)
    );

    Serial.print("Right Elbow: ");
    Serial.println(
        sensors->getEncoderCount(RIGHT_ELBOW)
    );
}