
#include "servo_control.h"

void ServoControl::begin() {

    for (uint8_t i = 0; i < SERVO_COUNT; i++) {

        currentAngles[i] = SERVO_HOME_ANGLES[i];

        servos[i].attach(SERVO_PINS[i]);
    }

    for (uint8_t i = 0; i < SERVO_COUNT; i++) {

        servos[i].write(currentAngles[i]);

        delay(250);
    }
}

bool ServoControl::moveServo(uint8_t servoNumber, int angle) {

    if (servoNumber < 1 || servoNumber > SERVO_COUNT) {
        return false;
    }

    if (angle < SERVO_MIN_ANGLE ||
        angle > SERVO_MAX_ANGLE) {
        return false;
    }

    uint8_t index = servoNumber - 1;

    servos[index].write(angle);

    currentAngles[index] = angle;

    return true;
}

void ServoControl::moveHome() {

    for (uint8_t i = 0; i < SERVO_COUNT; i++) {

        servos[i].write(SERVO_HOME_ANGLES[i]);

        currentAngles[i] = SERVO_HOME_ANGLES[i];

        delay(200);
    }
}

int ServoControl::getAngle(uint8_t servoNumber) const {

    if (servoNumber < 1 || servoNumber > SERVO_COUNT) {
        return -1;
    }

    return currentAngles[servoNumber - 1];
}
