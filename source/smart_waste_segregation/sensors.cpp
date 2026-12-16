
#include "sensors.h"

void initializeSensors() {

    pinMode(IR_SENSOR_PIN, INPUT);
    pinMode(METAL_SENSOR_PIN, INPUT_PULLUP);

}

bool wasteDetected() {

    return digitalRead(IR_SENSOR_PIN) == IR_DETECTED_STATE;

}

bool metalDetected() {

    return digitalRead(METAL_SENSOR_PIN) == METAL_DETECTED_STATE;

}

int readMoisture() {

    long total = 0;

    for (int i = 0; i < 5; i++) {

        total += analogRead(MOISTURE_SENSOR_PIN);

        delay(10);
    }

    return total / 5;

}

bool moistureIsWet(int moistureValue) {

    return moistureValue < WET_THRESHOLD;

}

WasteType classifyWaste() {

    // First priority: metallic waste

    if (metalDetected()) {

        return WASTE_METAL;

    }

    int moistureValue = readMoisture();

    Serial.print("Moisture Value: ");
    Serial.println(moistureValue);

    // Second priority: wet waste

    if (moistureIsWet(moistureValue)) {

        return WASTE_WET;

    }

    // Otherwise: dry waste

    return WASTE_DRY;

}

void waitUntilWasteClears() {

    unsigned long startTime = millis();

    while (wasteDetected() &&
           millis() - startTime < CLEAR_WAIT_TIMEOUT_MS) {

        delay(50);

    }

}

const __FlashStringHelper* wasteTypeName(WasteType type) {

    switch (type) {

        case WASTE_METAL:
            return F("METALLIC");

        case WASTE_WET:
            return F("WET");

        case WASTE_DRY:
            return F("DRY");

        default:
            return F("UNKNOWN");

    }

}
