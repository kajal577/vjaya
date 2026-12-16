
#include <Arduino.h>
#include <math.h>

#include "config.h"
#include "servo_control.h"
#include "snake_movement.h"

static bool movementEnabled = false;

static unsigned long previousUpdateTime = 0;

static float movementTime = 0.0;

void initializeSnakeMovement() {

    movementEnabled = false;

    movementTime = 0.0;

    previousUpdateTime = millis();

    moveAllServosToCenter();
}

void updateSnakeMovement() {

    if (!movementEnabled) {
        return;
    }

    unsigned long currentTime = millis();

    if (currentTime - previousUpdateTime < UPDATE_INTERVAL_MS) {
        return;
    }

    float deltaTime =
        (currentTime - previousUpdateTime) / 1000.0;

    previousUpdateTime = currentTime;

    movementTime += deltaTime;

    const float TWO_PI = 6.283185307;

    float angularFrequency =
        TWO_PI * WAVE_FREQUENCY;

    for (uint8_t i = 0; i < SERVO_COUNT; i++) {

        float phase =
            angularFrequency * movementTime
            + (i * PHASE_DIFFERENCE);

        float wave =
            sin(phase);

        float angle =
            SERVO_CENTER_ANGLE
            + (WAVE_AMPLITUDE * wave);

        setServoAngle(i, angle);
    }
}

void startSnakeMovement() {

    movementEnabled = true;

    previousUpdateTime = millis();
}

void stopSnakeMovement() {

    movementEnabled = false;

    moveAllServosToCenter();
}

bool isSnakeMoving() {

    return movementEnabled;
}
