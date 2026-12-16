
#include "config.h"
#include "sensors.h"
#include "tracker.h"

void setup() {
    Serial.begin(9600);

    initializeSensors();
    initializeTracker();

    Serial.println("VJaYa Dual Axis Solar Tracker Started");
}

void loop() {
    // Read all four LDR sensors
    LDRReadings readings = readSensors();

    // Display sensor values
    Serial.print("Top Left: ");
    Serial.print(readings.topLeft);

    Serial.print(" | Top Right: ");
    Serial.print(readings.topRight);

    Serial.print(" | Bottom Left: ");
    Serial.print(readings.bottomLeft);

    Serial.print(" | Bottom Right: ");
    Serial.println(readings.bottomRight);

    // Adjust both servo motors
    trackSun(readings);

    delay(TRACKING_DELAY);
}
