
#include "config.h"
#include "servo_control.h"
#include "snake_movement.h"

void setup() {

    Serial.begin(9600);

    Serial.println();
    Serial.println("==============================");
    Serial.println(" VJaYa ROBOTIC SNAKE");
    Serial.println("==============================");

    Serial.println("Initializing servo motors...");

    initializeServos();

    delay(STARTUP_DELAY_MS);

    initializeSnakeMovement();

    Serial.println("Robotic Snake Ready!");

    Serial.println("Commands:");
    Serial.println("1 = Start snake movement");
    Serial.println("0 = Stop snake movement");

    Serial.println("==============================");

    startSnakeMovement();
}

void loop() {

    // Read serial commands
    if (Serial.available() > 0) {

        char command = Serial.read();

        switch (command) {

            case '1':

                startSnakeMovement();

                Serial.println("Snake movement STARTED");

                break;

            case '0':

                stopSnakeMovement();

                Serial.println("Snake movement STOPPED");

                break;

            default:

                break;
        }
    }

    // Update coordinated servo movement
    updateSnakeMovement();
}
