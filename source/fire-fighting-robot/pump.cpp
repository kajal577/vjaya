
#include <Arduino.h>
#include "config.h"
#include "pump.h"

void pumpBegin() {

    pinMode(PUMP_PIN, OUTPUT);

    pumpOff();

}

void pumpOn() {

    digitalWrite(PUMP_PIN, PUMP_ON_STATE);

}

void pumpOff() {

    digitalWrite(PUMP_PIN, PUMP_OFF_STATE);

}
