
#include <Arduino.h>
#include <Servo.h>

#include "config.h"
#include "tracker.h"

Servo horizontalServo;
Servo verticalServo;

int horizontalAngle = HORIZONTAL_INITIAL_ANGLE;
int verticalAngle = VERTICAL_INITIAL_ANGLE;

void initializeTracker() {
    horizontalServo.attach(HORIZONTAL_SERVO_PIN);
    verticalServo.attach(VERTICAL_SERVO_PIN);

    horizontalServo.write(horizontalAngle);
    verticalServo.write(verticalAngle);

    delay(500);
}

void trackSun(LDRReadings readings) {

    // Calculate average light intensity
    int topAverage =
        (readings.topLeft + readings.topRight) / 2;

    int bottomAverage =
        (readings.bottomLeft + readings.bottomRight) / 2;

    int leftAverage =
        (readings.topLeft + readings.bottomLeft) / 2;

    int rightAverage =
        (readings.topRight + readings.bottomRight) / 2;

    // Vertical tracking
    int verticalDifference = topAverage - bottomAverage;

    if (abs(verticalDifference) > LIGHT_TOLERANCE) {

        if (verticalDifference > 0) {
            verticalAngle += SERVO_STEP;
        } else {
            verticalAngle -= SERVO_STEP;
        }

        verticalAngle = constrain(
            verticalAngle,
            SERVO_MIN_ANGLE,
            SERVO_MAX_ANGLE
        );

        verticalServo.write(verticalAngle);
    }

    // Horizontal tracking
    int horizontalDifference = leftAverage - rightAverage;

    if (abs(horizontalDifference) > LIGHT_TOLERANCE) {

        if (horizontalDifference > 0) {
            horizontalAngle -= SERVO_STEP;
        } else {
            horizontalAngle += SERVO_STEP;
        }

        horizontalAngle = constrain(
            horizontalAngle,
            SERVO_MIN_ANGLE,
            SERVO_MAX_ANGLE
        );

        horizontalServo.write(horizontalAngle);
    }

    // Display servo positions
    Serial.print(" | Horizontal Angle: ");
    Serial.print(horizontalAngle);

    Serial.print(" | Vertical Angle: ");
    Serial.println(verticalAngle);
}
