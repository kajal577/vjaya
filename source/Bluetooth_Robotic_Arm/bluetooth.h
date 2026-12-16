
#ifndef BLUETOOTH_H
#define BLUETOOTH_H

#include <Arduino.h>
#include <SoftwareSerial.h>
#include "config.h"

class BluetoothControl {

public:

    BluetoothControl();

    void begin();

    bool readCommand(char* output, size_t outputSize);

    void sendMessage(const String& message);

    static bool parseServoCommand(
        const char* command,
        int& servoNumber,
        int& angle
    );

private:

    SoftwareSerial bluetoothSerial;

    char inputBuffer[BLUETOOTH_BUFFER_SIZE];

    size_t bufferIndex;

    bool overflowed;

};

#endif
