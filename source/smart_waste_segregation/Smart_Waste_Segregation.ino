
#include "config.h"
#include "sensors.h"
#include "sorting.h"

void setup() {
    Serial.begin(9600);

    initializeSensors();
    initializeSorting();

    Serial.println("VJaYa Smart Waste Segregation System");
    Serial.println("System Ready!");
}

void loop() {

    if (!wasteDetected()) {
        return;
    }

    delay(250);

    WasteType type = classifyWaste();

    Serial.print("Waste Detected: ");
    Serial.println(wasteTypeName(type));

    sortWaste(type);

    waitUntilWasteClears();

    delay(400);
}
