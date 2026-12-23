
#pragma once

#include <Arduino.h>
#include <Adafruit_MPU6050.h>
#include <Adafruit_Sensor.h>

struct ImuReading {

    float accelX;
    float accelY;
    float accelZ;

    float gyroX;
    float gyroY;
    float gyroZ;

    bool valid;
};

class ImuController {

public:
    bool begin();

    ImuReading read();

private:
    Adafruit_MPU6050 _mpu;

    bool _ready = false;
};
