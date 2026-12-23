#include "sensors.h"

static const int8_t QUADRATURE_TABLE[16] = {

     0, -1,  1,  0,
     1,  0,  0, -1,
    -1,  0,  0,  1,
     0,  1, -1,  0

};

bool Sensors::begin() {

    initialized = false;

    for (int i = 0; i < JOINT_COUNT; i++) {

        encoderCounts[i] = 0;
        previousStates[i] = 0;

    }

    if (!mcp.begin_I2C(MCP23017_ADDRESS)) {

        Serial.println("ERROR: MCP23017 not detected.");

        return false;
    }

    for (int i = 0; i < JOINT_COUNT; i++) {

        mcp.pinMode(
            ENCODER_A_PINS[i],
            INPUT_PULLUP
        );

        mcp.pinMode(
            ENCODER_B_PINS[i],
            INPUT_PULLUP
        );

        uint8_t a = mcp.digitalRead(
            ENCODER_A_PINS[i]
        );

        uint8_t b = mcp.digitalRead(
            ENCODER_B_PINS[i]
        );

        previousStates[i] = (a << 1) | b;

    }

    initialized = true;

    Serial.println("Encoder system initialized.");

    return true;
}

void Sensors::update() {

    if (!initialized) {
        return;
    }

    readEncoders();
}

void Sensors::readEncoders() {

    uint16_t gpio = mcp.readGPIOAB();

    for (int i = 0; i < JOINT_COUNT; i++) {

        uint8_t a = (gpio >> ENCODER_A_PINS[i]) & 1;

        uint8_t b = (gpio >> ENCODER_B_PINS[i]) & 1;

        uint8_t currentState = (a << 1) | b;

        uint8_t index =
            (previousStates[i] << 2) | currentState;

        encoderCounts[i] += QUADRATURE_TABLE[index];

        previousStates[i] = currentState;

    }
}

int32_t Sensors::getEncoderCount(JointID joint) {

    if (joint >= JOINT_COUNT) {
        return 0;
    }

    return encoderCounts[joint];
}

float Sensors::getEncoderAngle(JointID joint) {

    if (joint >= JOINT_COUNT) {
        return 0;
    }

    return encoderCounts[joint] /
           ENCODER_COUNTS_PER_DEGREE[joint];
}

bool Sensors::isInitialized() {

    return initialized;
}