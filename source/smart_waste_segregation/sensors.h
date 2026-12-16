
#ifndef SENSORS_H
#define SENSORS_H

#include "config.h"

enum WasteType {
    WASTE_METAL,
    WASTE_WET,
    WASTE_DRY
};

void initializeSensors();

bool wasteDetected();
bool metalDetected();

int readMoisture();
bool moistureIsWet(int moistureValue);

WasteType classifyWaste();

void waitUntilWasteClears();

const __FlashStringHelper* wasteTypeName(WasteType type);

#endif
