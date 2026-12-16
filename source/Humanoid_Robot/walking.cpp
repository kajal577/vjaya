
#include "walking.h"
#include "servo_control.h"
#include "config.h"

enum {
    LEFT_HIP = 0,
    RIGHT_HIP,
    LEFT_LEG,
    RIGHT_LEG
};

void stopWalking() {
    // Walking is performed one cycle at a time.
}

void walkOneCycle() {

    // LEFT LEG MOVEMENT

    moveServoSmooth(
        RIGHT_HIP,
        HOME_RIGHT_HIP + HIP_SWING_DEG,
        MOVE_DELAY_MS
    );

    moveServoSmooth(
        LEFT_LEG,
        HOME_LEFT_LEG - LEG_LIFT_DEG,
        MOVE_DELAY_MS
    );

    moveServoSmooth(
        LEFT_HIP,
        HOME_LEFT_HIP + HIP_SWING_DEG,
        MOVE_DELAY_MS
    );

    delay(100);

    // RETURN LEFT LEG

    moveServoSmooth(LEFT_LEG, HOME_LEFT_LEG, MOVE_DELAY_MS);

    moveServoSmooth(RIGHT_HIP, HOME_RIGHT_HIP, MOVE_DELAY_MS);

    moveServoSmooth(LEFT_HIP, HOME_LEFT_HIP, MOVE_DELAY_MS);

    // RIGHT LEG MOVEMENT

    moveServoSmooth(
        LEFT_HIP,
        HOME_LEFT_HIP - HIP_SWING_DEG,
        MOVE_DELAY_MS
    );

    moveServoSmooth(
        RIGHT_LEG,
        HOME_RIGHT_LEG - LEG_LIFT_DEG,
        MOVE_DELAY_MS
    );

    moveServoSmooth(
        RIGHT_HIP,
        HOME_RIGHT_HIP - HIP_SWING_DEG,
        MOVE_DELAY_MS
    );

    delay(100);

    // RETURN TO HOME

    moveServoSmooth(RIGHT_LEG, HOME_RIGHT_LEG, MOVE_DELAY_MS);

    moveServoSmooth(LEFT_HIP, HOME_LEFT_HIP, MOVE_DELAY_MS);

    moveServoSmooth(RIGHT_HIP, HOME_RIGHT_HIP, MOVE_DELAY_MS);
}
