#include "controller.h"

bool Controller::begin() {

    initialized = false;

    Serial.println();
    Serial.println("==============================");
    Serial.println(SYSTEM_NAME);
    Serial.println("Initializing control system...");
    Serial.println("==============================");

    safety.begin();

    if (!actuator.begin()) {

        Serial.println("Actuator initialization failed.");

        return false;
    }

    if (!sensors.begin()) {

        Serial.println("Sensor initialization failed.");

        actuator.disableAll();

        return false;
    }

    upperLimb.begin(&actuator, &sensors);

    lowerLimb.begin(&actuator, &sensors);

    initialized = true;

    Serial.println();
    Serial.println("System initialization completed.");

    printHelp();

    return true;
}

void Controller::update() {

    if (!initialized) {
        return;
    }

    sensors.update();

    safety.update();

    if (!safety.isSafe()) {

        actuator.disableAll();

        return;
    }

    upperLimb.update();

    lowerLimb.update();
}

bool Controller::setJointAngle(
    JointID joint,
    float angle
) {

    if (!initialized) {
        return false;
    }

    if (!safety.isSafe()) {

        Serial.println(
            "COMMAND BLOCKED: Safety fault."
        );

        actuator.disableAll();

        return false;
    }

    if (joint >= JOINT_COUNT) {
        return false;
    }

    return actuator.setAngle(joint, angle);
}

void Controller::processSerial() {

    if (!Serial.available()) {
        return;
    }

    String command = Serial.readStringUntil('\n');

    command.trim();

    command.toUpperCase();

    handleCommand(command);
}

void Controller::handleCommand(String command) {

    if (command == "HELP") {

        printHelp();

        return;
    }

    if (command == "STATUS") {

        printSystemStatus();

        return;
    }

    if (command == "ENCODERS") {

        printEncoderData();

        return;
    }

    if (command == "RESET") {

        if (safety.reset()) {

            Serial.println(
                "Safety system ready for new commands."
            );

        }

        return;
    }

    if (command == "STOP") {

        actuator.disableAll();

        Serial.println(
            "Servo signals disabled."
        );

        return;
    }

    // Command format:
    // S,JOINT_ID,ANGLE
    //
    // Example:
    // S,0,90

    if (command.startsWith("S,")) {

        int firstComma = command.indexOf(',');

        int secondComma = command.indexOf(
            ',',
            firstComma + 1
        );

        if (secondComma < 0) {

            Serial.println("Invalid command format.");

            return;
        }

        int jointNumber = command.substring(
            firstComma + 1,
            secondComma
        ).toInt();

        float angle = command.substring(
            secondComma + 1
        ).toFloat();

        if (jointNumber < 0 ||
            jointNumber >= JOINT_COUNT) {

            Serial.println("Invalid joint ID.");

            return;
        }

        if (setJointAngle(
            (JointID)jointNumber,
            angle
        )) {

            Serial.print("Command accepted: ");

            Serial.print(JOINT_NAMES[jointNumber]);

            Serial.print(" = ");

            Serial.println(angle);

        } else {

            Serial.println(
                "Command rejected. Check safety and angle limits."
            );

        }

        return;
    }

    Serial.println("Unknown command. Type HELP.");
}

void Controller::printHelp() {

    Serial.println();
    Serial.println("===== SERIAL COMMANDS =====");

    Serial.println("HELP       - Show commands");

    Serial.println("STATUS     - System status");

    Serial.println("ENCODERS   - Display encoder counts");

    Serial.println("STOP       - Disable servo signals");

    Serial.println("RESET      - Reset safety latch");

    Serial.println("S,ID,ANGLE - Set joint servo angle");

    Serial.println();

    Serial.println("Joint IDs:");

    for (int i = 0; i < JOINT_COUNT; i++) {

        Serial.print(i);

        Serial.print(" = ");

        Serial.println(JOINT_NAMES[i]);

    }

    Serial.println();
    Serial.println("Example: S,0,90");
    Serial.println("===========================");
}

void Controller::printEncoderData() {

    Serial.println();
    Serial.println("===== ENCODER DATA =====");

    for (int i = 0; i < JOINT_COUNT; i++) {

        JointID joint = (JointID)i;

        Serial.print(JOINT_NAMES[i]);

        Serial.print(" : ");

        Serial.print(
            sensors.getEncoderCount(joint)
        );

        Serial.print(" counts | ");

        Serial.print(
            sensors.getEncoderAngle(joint)
        );

        Serial.println(" calculated degrees");

    }

    Serial.println("========================");
}

void Controller::printSystemStatus() {

    Serial.println();
    Serial.println("===== SYSTEM STATUS =====");

    Serial.print("Initialized: ");

    Serial.println(initialized ? "YES" : "NO");

    Serial.print("Safety: ");

    Serial.println(
        safety.isSafe() ? "READY" : "FAULT"
    );

    Serial.print("Emergency Stop: ");

    Serial.println(
        safety.isEmergencyStopActive()
        ? "ACTIVE"
        : "INACTIVE"
    );

    Serial.println();

    upperLimb.printStatus();

    lowerLimb.printStatus();

    Serial.println("=========================");
}