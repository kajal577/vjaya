
#include "servo_control.h"
#include "config.h"
#include <Servo.h>

enum ServoIndex {
    LEFT_HIP = 0,
    RIGHT_HIP,
    LEFT_LEG,
    RIGHT_LEG,
    LEFT_ARM,
    RIGHT_ARM,
    HEAD,
    LEFT_ELBOW,
    RIGHT_ELBOW,
    SERVO_COUNT
};

static Servo servos[SERVO_COUNT];

static const uint8_t servoPins[SERVO_COUNT] = {
    LEFT_HIP_PIN,
    RIGHT_HIP_PIN,
    LEFT_LEG_PIN,
    RIGHT_LEG_PIN,
    LEFT_ARM_PIN,
    RIGHT_ARM_PIN,
    HEAD_PIN,
    LEFT_ELBOW_PIN,
    RIGHT_ELBOW_PIN
};

static int currentAngles[SERVO_COUNT] = {
    HOME_LEFT_HIP,
    HOME_RIGHT_HIP,
    HOME_LEFT_LEG,
    HOME_RIGHT_LEG,
    HOME_LEFT_ARM,
    HOME_RIGHT_ARM,
    HOME_HEAD,
    HOME_LEFT_ELBOW,
    HOME_RIGHT_ELBOW
};

void servoBegin() {

    for (int i = 0; i < SERVO_COUNT; i++) {

        servos[i].attach(servoPins[i]);

        servos[i].write(currentAngles[i]);

        delay(100);
    }
}

void writeServoAngle(uint8_t servoIndex, int angle) {

    if (servoIndex >= SERVO_COUNT) return;

    angle = constrain(angle, 10, 170);

    servos[servoIndex].write(angle);

    currentAngles[servoIndex] = angle;
}

void moveServoSmooth(
    uint8_t servoIndex,
    int targetAngle,
    uint8_t stepDelayMs
) {

    if (servoIndex >= SERVO_COUNT) return;

    targetAngle = constrain(targetAngle, 10, 170);

    int startAngle = currentAngles[servoIndex];

    int direction = (targetAngle > startAngle) ? 1 : -1;

    while (startAngle != targetAngle) {

        startAngle += direction;

        servos[servoIndex].write(startAngle);

        delay(stepDelayMs);
    }

    currentAngles[servoIndex] = targetAngle;
}

void setHomePose() {

    for (int i = 0; i < SERVO_COUNT; i++) {

        moveServoSmooth(i, currentAngles[i], 5);
    }

    moveServoSmooth(0, HOME_LEFT_HIP, 5);
    moveServoSmooth(1, HOME_RIGHT_HIP, 5);
    moveServoSmooth(2, HOME_LEFT_LEG, 5);
    moveServoSmooth(3, HOME_RIGHT_LEG, 5);
    moveServoSmooth(4, HOME_LEFT_ARM, 5);
    moveServoSmooth(5, HOME_RIGHT_ARM, 5);
    moveServoSmooth(6, HOME_HEAD, 5);
    moveServoSmooth(7, HOME_LEFT_ELBOW, 5);
    moveServoSmooth(8, HOME_RIGHT_ELBOW, 5);
}
