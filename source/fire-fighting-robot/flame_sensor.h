
#ifndef FLAME_SENSOR_H
#define FLAME_SENSOR_H

void flameSensorBegin();

bool isLeftFlameDetected();
bool isCenterFlameDetected();
bool isRightFlameDetected();

bool isAnyFlameDetected();

#endif
