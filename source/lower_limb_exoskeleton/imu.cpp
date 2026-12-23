
#include "imu.h"
#include "config.h"
#include <Wire.h>

bool ImuController::begin() {

    Wire.begin(
        Config::I2C_SDA_PIN,
        Config::I2C_SCL_PIN
    );

    _ready = _mpu.begin(0x68, &Wire);

    if (!_ready) {

        Serial.println(
            "WARNING: MPU6050 not detected."
        );

        return false;
    }

    _mpu.setAccelerometerRange(
        MPU6050_RANGE_4_G
    );

    _mpu.setGyroRange(
        MPU6050_RANGE_500_DEG
    );

    _mpu.setFilterBandwidth(
        MPU6050_BAND_21_HZ
    );

    Serial.println("MPU6050 initialized.");

    return true;
}

ImuReading ImuController::read() {

    if (!_ready) {

        return {
            0, 0, 0,
            0, 0, 0,
            false
        };
    }

    sensors_event_t accel;
    sensors_event_t gyro;
    sensors_event_t temperature;

    _mpu.getEvent(
        &accel,
        &gyro,
        &temperature
    );

    return {

        accel.acceleration.x,
        accel.acceleration.y,
        accel.acceleration.z,

        gyro.gyro.x,
        gyro.gyro.y,
        gyro.gyro.z,

        true
    };
}
