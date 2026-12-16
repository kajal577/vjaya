
#include "sensors.h"
#include "config.h"

void initializeSensors() {
    pinMode(LDR_TOP_LEFT, INPUT);
    pinMode(LDR_TOP_RIGHT, INPUT);
    pinMode(LDR_BOTTOM_LEFT, INPUT);
    pinMode(LDR_BOTTOM_RIGHT, INPUT);
}

LDRReadings readSensors() {
    LDRReadings readings;

    readings.topLeft = analogRead(LDR_TOP_LEFT);
    readings.topRight = analogRead(LDR_TOP_RIGHT);
    readings.bottomLeft = analogRead(LDR_BOTTOM_LEFT);
    readings.bottomRight = analogRead(LDR_BOTTOM_RIGHT);

    return readings;
}
