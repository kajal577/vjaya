
#ifndef SERVO_CONTROL_H
#define SERVO_CONTROL_H

#include <Arduino.h>
#include <Servo.h>
#include "config.h"

class ServoControl {

public:

    void begin();

    bool moveServo(uint8_t servoNumber, int angle);

    void moveHome();

    int getAngle(uint8_t servoNumber) const;

private:

    Servo servos[SERVO_COUNT];

    int currentAngles[SERVO_COUNT];

};

#endif
