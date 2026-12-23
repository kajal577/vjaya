#include "actuator.h"

bool Actuator::begin() {

    initialized = false;

    for (int i = 0; i < JOINT_COUNT; i++) {

        commandedAngles[i] = SERVO_START_ANGLE;

    }

    if (!pwm.begin()) {

        Serial.println("ERROR: PCA9685 not detected.");

        return false;
    }

    pwm.setPWMFreq(SERVO_FREQUENCY);

    delay(100);

    // Keep all servo signals disabled at startup.
    disableAll();

    initialized = true;

    Serial.println("Actuator system initialized.");

    return true;
}

uint16_t Actuator::angleToPulse(float angle) {

    angle = constrain(
        angle,
        SERVO_MIN_ANGLE,
        SERVO_MAX_ANGLE
    );

    uint16_t pulse = map(
        (long)angle,
        0,
        180,
        SERVO_MIN_PULSE,
        SERVO_MAX_PULSE
    );

    return (uint16_t)(
        (pulse * 4096UL * SERVO_FREQUENCY) / 1000000UL
    );
}

bool Actuator::setAngle(
    JointID joint,
    float angle
) {

    if (!initialized) {
        return false;
    }

    if (joint >= JOINT_COUNT) {
        return false;
    }

    if (angle < SERVO_MIN_ANGLE ||
        angle > SERVO_MAX_ANGLE) {

        return false;
    }

    uint16_t pulse = angleToPulse(angle);

    pwm.setPWM(
        SERVO_CHANNELS[joint],
        0,
        pulse
    );

    commandedAngles[joint] = angle;

    return true;
}

void Actuator::disableAll() {

    for (int i = 0; i < JOINT_COUNT; i++) {

        pwm.setPWM(
            SERVO_CHANNELS[i],
            0,
            4096
        );

    }
}

void Actuator::disableJoint(JointID joint) {

    if (joint >= JOINT_COUNT) {
        return;
    }

    pwm.setPWM(
        SERVO_CHANNELS[joint],
        0,
        4096
    );
}

float Actuator::getCommandedAngle(JointID joint) {

    if (joint >= JOINT_COUNT) {
        return -1;
    }

    return commandedAngles[joint];
}

bool Actuator::isInitialized() {

    return initialized;
}