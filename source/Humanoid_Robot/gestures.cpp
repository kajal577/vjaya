
#include "gestures.h"
#include "servo_control.h"
#include "config.h"

#define LEFT_ARM       4
#define RIGHT_ARM      5
#define HEAD           6
#define LEFT_ELBOW     7
#define RIGHT_ELBOW    8

void waveGesture() {

    moveServoSmooth(LEFT_ARM, 35, 8);

    for (int i = 0; i < 3; i++) {

        moveServoSmooth(LEFT_ELBOW, 55, 6);

        moveServoSmooth(LEFT_ELBOW, 115, 6);
    }

    moveServoSmooth(LEFT_ARM, HOME_LEFT_ARM, 8);

    moveServoSmooth(LEFT_ELBOW, HOME_LEFT_ELBOW, 8);
}

void greetingGesture() {

    moveServoSmooth(LEFT_ARM, 40, 8);

    moveServoSmooth(RIGHT_ARM, 140, 8);

    moveServoSmooth(HEAD, 100, 8);

    delay(500);

    moveServoSmooth(LEFT_ARM, HOME_LEFT_ARM, 8);

    moveServoSmooth(RIGHT_ARM, HOME_RIGHT_ARM, 8);

    moveServoSmooth(HEAD, HOME_HEAD, 8);
}

void handsUpGesture() {

    moveServoSmooth(LEFT_ARM, 20, 8);

    moveServoSmooth(RIGHT_ARM, 160, 8);
}

void lookLeft() {

    moveServoSmooth(HEAD, 55, 8);
}

void lookRight() {

    moveServoSmooth(HEAD, 125, 8);
}
