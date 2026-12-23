#ifndef SENSORS_H
#define SENSORS_H

#include <Arduino.h>
#include <Adafruit_MCP23X17.h>

#include "config.h"

class Sensors {

public:

    bool begin();

    void update();

    int32_t getEncoderCount(JointID joint);

    float getEncoderAngle(JointID joint);

    bool isInitialized();

private:

    Adafruit_MCP23X17 mcp;

    int32_t encoderCounts[JOINT_COUNT];

    uint8_t previousStates[JOINT_COUNT];

    bool initialized = false;

    void readEncoders();

};

#endif