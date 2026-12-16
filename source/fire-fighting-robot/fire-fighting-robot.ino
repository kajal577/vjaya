
#include "config.h"
#include "flame_sensor.h"
#include "motor.h"
#include "pump.h"

// Pump state
bool pumpRunning = false;
bool waitingForFlameClear = false;

unsigned long pumpStartTime = 0;

// Start fire extinguishing operation
void startFireFighting() {

    stopMotors();

    pumpOn();

    pumpRunning = true;
    pumpStartTime = millis();

}

// Update pump operation without blocking
void updatePump() {

    if (pumpRunning) {

        if (millis() - pumpStartTime >= PUMP_DURATION) {

            pumpOff();

            pumpRunning = false;

            waitingForFlameClear = true;

            stopMotors();

        }

    }

}

// Setup
void setup() {

    flameSensorBegin();

    motorBegin();

    pumpBegin();

    stopMotors();

    pumpOff();

}

// Main loop
void loop() {

    // Update pump timer
    updatePump();

    // Do not move while pump is operating
    if (pumpRunning) {
        stopMotors();
        return;
    }

    // Wait until flame sensors stop detecting flame
    // before allowing another pump activation.
    if (waitingForFlameClear) {

        stopMotors();

        if (!isAnyFlameDetected()) {

            waitingForFlameClear = false;

        }

        return;
    }

    // Read flame sensors
    bool leftFlame = isLeftFlameDetected();
    bool centerFlame = isCenterFlameDetected();
    bool rightFlame = isRightFlameDetected();

    // Centre flame: stop and activate water pump
    if (centerFlame) {

        startFireFighting();

    }

    // Flame detected on both sides
    else if (leftFlame && rightFlame) {

        moveForward();

    }

    // Flame detected on left
    else if (leftFlame) {

        turnLeft();

    }

    // Flame detected on right
    else if (rightFlame) {

        turnRight();

    }

    // No flame detected
    else {

        stopMotors();

    }

}
