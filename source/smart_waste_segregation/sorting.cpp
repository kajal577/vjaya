
#include "sorting.h"
#include <Servo.h>

static Servo sortingServo;

void initializeSorting() {

    sortingServo.attach(SORTING_SERVO_PIN);

    sortingServo.write(SERVO_HOME_ANGLE);

    delay(500);

}

void moveGateTo(uint8_t angle) {

    angle = constrain(angle, 0, 180);

    sortingServo.write(angle);

    delay(500);

}

void sortWaste(WasteType type) {

    int targetAngle = SERVO_HOME_ANGLE;

    switch (type) {

        case WASTE_METAL:

            targetAngle = SERVO_METAL_ANGLE;

            break;

        case WASTE_WET:

            targetAngle = SERVO_WET_ANGLE;

            break;

        case WASTE_DRY:

            targetAngle = SERVO_DRY_ANGLE;

            break;

    }

    Serial.print("Sorting Angle: ");

    Serial.println(targetAngle);

    moveGateTo(targetAngle);

    delay(SERVO_HOLD_TIME_MS);

    // Return sorting gate to home position

    moveGateTo(SERVO_HOME_ANGLE);

    Serial.println("Sorting Complete!");

}
