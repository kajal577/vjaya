
#include "sensors.h"
#include "config.h"

volatile long SensorController::_hipCount = 0;
volatile long SensorController::_kneeCount = 0;
volatile long SensorController::_ankleCount = 0;

volatile uint8_t SensorController::_hipLastState = 0;
volatile uint8_t SensorController::_kneeLastState = 0;
volatile uint8_t SensorController::_ankleLastState = 0;

static const int8_t QUAD_TABLE[16] = {
     0, -1,  1,  0,
     1,  0,  0, -1,
    -1,  0,  0,  1,
     0,  1, -1,  0
};

bool SensorController::begin() {

    pinMode(Config::HIP_ENCODER_A, INPUT_PULLUP);
    pinMode(Config::HIP_ENCODER_B, INPUT_PULLUP);

    pinMode(Config::KNEE_ENCODER_A, INPUT_PULLUP);
    pinMode(Config::KNEE_ENCODER_B, INPUT_PULLUP);

    pinMode(Config::ANKLE_ENCODER_A, INPUT_PULLUP);
    pinMode(Config::ANKLE_ENCODER_B, INPUT_PULLUP);

    _hipLastState =
        (digitalRead(Config::HIP_ENCODER_A) << 1) |
        digitalRead(Config::HIP_ENCODER_B);

    _kneeLastState =
        (digitalRead(Config::KNEE_ENCODER_A) << 1) |
        digitalRead(Config::KNEE_ENCODER_B);

    _ankleLastState =
        (digitalRead(Config::ANKLE_ENCODER_A) << 1) |
        digitalRead(Config::ANKLE_ENCODER_B);

    attachInterrupt(
        digitalPinToInterrupt(Config::HIP_ENCODER_A),
        hipEncoderISR,
        CHANGE
    );

    attachInterrupt(
        digitalPinToInterrupt(Config::HIP_ENCODER_B),
        hipEncoderISR,
        CHANGE
    );

    attachInterrupt(
        digitalPinToInterrupt(Config::KNEE_ENCODER_A),
        kneeEncoderISR,
        CHANGE
    );

    attachInterrupt(
        digitalPinToInterrupt(Config::KNEE_ENCODER_B),
        kneeEncoderISR,
        CHANGE
    );

    attachInterrupt(
        digitalPinToInterrupt(Config::ANKLE_ENCODER_A),
        ankleEncoderISR,
        CHANGE
    );

    attachInterrupt(
        digitalPinToInterrupt(Config::ANKLE_ENCODER_B),
        ankleEncoderISR,
        CHANGE
    );

    zeroAll();

    return true;
}

void IRAM_ATTR SensorController::hipEncoderISR() {

    const uint8_t current =
        (digitalRead(Config::HIP_ENCODER_A) << 1) |
        digitalRead(Config::HIP_ENCODER_B);

    const uint8_t previous = _hipLastState;

    _hipCount += QUAD_TABLE[(previous << 2) | current];

    _hipLastState = current;
}

void IRAM_ATTR SensorController::kneeEncoderISR() {

    const uint8_t current =
        (digitalRead(Config::KNEE_ENCODER_A) << 1) |
        digitalRead(Config::KNEE_ENCODER_B);

    const uint8_t previous = _kneeLastState;

    _kneeCount += QUAD_TABLE[(previous << 2) | current];

    _kneeLastState = current;
}

void IRAM_ATTR SensorController::ankleEncoderISR() {

    const uint8_t current =
        (digitalRead(Config::ANKLE_ENCODER_A) << 1) |
        digitalRead(Config::ANKLE_ENCODER_B);

    const uint8_t previous = _ankleLastState;

    _ankleCount += QUAD_TABLE[(previous << 2) | current];

    _ankleLastState = current;
}

void SensorController::update() {
    // Encoder counts are updated using interrupts.
}

JointSensorReading SensorController::getReading(
    JointId joint
) const {

    long count = 0;
    long zero = 0;
    float countsPerRev = 1.0f;

    noInterrupts();

    switch (joint) {

        case JointId::HIP:
            count = _hipCount;
            zero = _hipZero;
            countsPerRev = Config::HIP_COUNTS_PER_REV;
            break;

        case JointId::KNEE:
            count = _kneeCount;
            zero = _kneeZero;
            countsPerRev = Config::KNEE_COUNTS_PER_REV;
            break;

        case JointId::ANKLE:
            count = _ankleCount;
            zero = _ankleZero;
            countsPerRev = Config::ANKLE_COUNTS_PER_REV;
            break;

        default:
            interrupts();
            return {0, NAN};
    }

    interrupts();

    return {
        count,
        countsToDegrees(count, zero, countsPerRev)
    };
}

void SensorController::zeroAll() {

    noInterrupts();

    _hipZero = _hipCount;
    _kneeZero = _kneeCount;
    _ankleZero = _ankleCount;

    interrupts();
}

bool SensorController::withinConfiguredLimits() const {

    const JointSensorReading hip =
        getReading(JointId::HIP);

    const JointSensorReading knee =
        getReading(JointId::KNEE);

    const JointSensorReading ankle =
        getReading(JointId::ANKLE);

    return
        fabsf(hip.angleDeg) <= Config::HIP_ENCODER_LIMIT_DEG &&
        fabsf(knee.angleDeg) <= Config::KNEE_ENCODER_LIMIT_DEG &&
        fabsf(ankle.angleDeg) <= Config::ANKLE_ENCODER_LIMIT_DEG;
}

float SensorController::countsToDegrees(
    long count,
    long zero,
    float countsPerRev
) const {

    if (countsPerRev <= 0.0f) {
        return NAN;
    }

    return
        (static_cast<float>(count - zero) /
         countsPerRev) * 360.0f;
}
