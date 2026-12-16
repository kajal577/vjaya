
#include "bluetooth.h"

#include <stdlib.h>
#include <string.h>
#include <ctype.h>

BluetoothControl::BluetoothControl()
    : bluetoothSerial(BLUETOOTH_RX_PIN, BLUETOOTH_TX_PIN),
      bufferIndex(0),
      overflowed(false) {

    inputBuffer[0] = '\0';
}

void BluetoothControl::begin() {

    bluetoothSerial.begin(BLUETOOTH_BAUD_RATE);
}

bool BluetoothControl::readCommand(
    char* output,
    size_t outputSize
) {

    while (bluetoothSerial.available() > 0) {

        char incoming = bluetoothSerial.read();

        if (incoming == '\r' || incoming == '\n') {

            if (bufferIndex == 0 && !overflowed) {
                continue;
            }

            inputBuffer[bufferIndex] = '\0';

            bool valid = !overflowed;

            overflowed = false;
            bufferIndex = 0;

            if (!valid) {
                sendMessage("ERR:Command too long");
                inputBuffer[0] = '\0';
                continue;
            }

            if (outputSize == 0) {
                inputBuffer[0] = '\0';
                return false;
            }

            strncpy(output, inputBuffer, outputSize - 1);

            output[outputSize - 1] = '\0';

            inputBuffer[0] = '\0';

            if (output[0] == '\0') {
                continue;
            }

            return true;
        }

        if (overflowed) {
            continue;
        }

        if (bufferIndex < sizeof(inputBuffer) - 1) {

            inputBuffer[bufferIndex++] = incoming;

        } else {

            overflowed = true;
        }
    }

    return false;
}

void BluetoothControl::sendMessage(const String& message) {

    bluetoothSerial.println(message);

    Serial.println(message);
}

bool BluetoothControl::parseServoCommand(
    const char* command,
    int& servoNumber,
    int& angle
) {

    if (command == nullptr) {
        return false;
    }

    if (toupper(command[0]) != 'S') {
        return false;
    }

    const char* separator = strchr(command, ':');

    if (separator == nullptr ||
        separator == command + 1 ||
        separator[1] == '\0') {

        return false;
    }

    if (strchr(separator + 1, ':') != nullptr) {
        return false;
    }

    char servoText[4] = {0};

    size_t servoLength =
        separator - (command + 1);

    if (servoLength == 0 || servoLength >= sizeof(servoText)) {
        return false;
    }

    strncpy(servoText, command + 1, servoLength);

    char* servoEnd = nullptr;

    long parsedServo = strtol(servoText, &servoEnd, 10);

    if (*servoEnd != '\0') {
        return false;
    }

    if (separator[1] == '+' || separator[1] == '-') {
        return false;
    }

    char* angleEnd = nullptr;

    long parsedAngle = strtol(separator + 1, &angleEnd, 10);

    if (*angleEnd != '\0') {
        return false;
    }

    if (parsedServo < 1 || parsedServo > SERVO_COUNT) {
        return false;
    }

    if (parsedAngle < SERVO_MIN_ANGLE ||
        parsedAngle > SERVO_MAX_ANGLE) {
        return false;
    }

    servoNumber = parsedServo;

    angle = parsedAngle;

    return true;
}
