
#ifndef SENSORS_H
#define SENSORS_H

struct LDRReadings {
    int topLeft;
    int topRight;
    int bottomLeft;
    int bottomRight;
};

void initializeSensors();

LDRReadings readSensors();

#endif
