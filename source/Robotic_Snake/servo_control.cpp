
#include <Arduino.h>
#include <Servo.h>

#include "config.h"
#include "servo_control.h"

static Servo snakeServos[SERVO_COUNT];

void initializeServos() {

    for (uint8_t i = 0; i < SERVO_COUNT; i++) {

        snakeServos[i].attach(SERVO_PINS[i]);

        snakeServos[i].write(SERVO_CENTER_ANGLE);

        delay(100);
    }
}

void setServoAngle(uint8_t servoIndex, float angle) {

    if (servoIndex >= SERVO_COUNT) {
        return;
    }

    angle = constrain(
        angle,
        SERVO_MIN_ANGLE,
        SERVO_MAX_ANGLE
    );

    snakeServos[servoIndex].write((int)angle);
}

void moveAllServosToCenter() {

    for (uint8_t i = 0; i < SERVO_COUNT; i++) {

        setServoAngle(i, SERVO_CENTER_ANGLE);
    }
}

void detachAllServos() {

    for (uint8_t i = 0; i < SERVO_COUNT; i++) {

        if (snakeServos[i].attached()) {
            snakeServos[i].detach();
        }
    }
}
