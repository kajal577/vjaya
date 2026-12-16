
#include "config.h"
#include "servo_control.h"
#include "bluetooth.h"

ServoControl arm;
BluetoothControl bluetooth;

bool movementEnabled = true;

void processCommand(const char* command) {

    if (strcmp(command, "HOME") == 0) {
        if (movementEnabled) {
            arm.moveHome();
            bluetooth.sendMessage("OK:HOME");
        } else {
            bluetooth.sendMessage("ERR:STOPPED");
        }
        return;
    }

    if (strcmp(command, "STOP") == 0) {
        movementEnabled = false;
        bluetooth.sendMessage("OK:STOPPED");
        return;
    }

    if (strcmp(command, "RESUME") == 0) {
        movementEnabled = true;
        bluetooth.sendMessage("OK:RESUMED");
        return;
    }

    if (!movementEnabled) {
        bluetooth.sendMessage("ERR:Send RESUME first");
        return;
    }

    int servoNumber;
    int angle;

    if (!BluetoothControl::parseServoCommand(
        command, servoNumber, angle)) {

        bluetooth.sendMessage("ERR:Invalid command");
        return;
    }

    if (arm.moveServo(servoNumber, angle)) {
        bluetooth.sendMessage(
            "OK:S" + String(servoNumber) +
            ":" + String(angle)
        );
    } else {
        bluetooth.sendMessage("ERR:Servo movement failed");
    }
}

void setup() {

    Serial.begin(9600);

    bluetooth.begin();

    arm.begin();

    Serial.println("VJaYa Bluetooth Robotic Arm Ready");

    bluetooth.sendMessage("Robotic Arm Ready");
}

void loop() {

    char command[BLUETOOTH_BUFFER_SIZE];

    if (bluetooth.readCommand(command, sizeof(command))) {

        Serial.print("Received: ");
        Serial.println(command);

        processCommand(command);
    }
}
