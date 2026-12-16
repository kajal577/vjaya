
#include "config.h"
#include "gait.h"

// Current robot command
char robotCommand = 'S';

void setup() {

  Serial.begin(9600);

  Serial.println();
  Serial.println("================================");
  Serial.println(" VJaYa Quadruped Walking Robot");
  Serial.println("================================");

  initializeServos();

  Serial.println("Robot is ready!");
  Serial.println("F = Forward");
  Serial.println("B = Backward");
  Serial.println("S = Stop");

  Serial.println("Enter a command:");
}

void loop() {

  // Read incoming serial commands
  while (Serial.available() > 0) {

    char received = Serial.read();

    if (received == 'F' || received == 'f') {
      robotCommand = 'F';
      Serial.println("Moving Forward");
    }
    else if (received == 'B' || received == 'b') {
      robotCommand = 'B';
      Serial.println("Moving Backward");
    }
    else if (received == 'S' || received == 's') {
      robotCommand = 'S';
      Serial.println("Stopping Robot");
    }
  }

  // Execute the selected movement
  if (robotCommand == 'F') {

    walkForward();

  }
  else if (robotCommand == 'B') {

    walkBackward();

  }
  else {

    // Hold the robot in its starting posture
    static bool alreadyStopped = false;

    if (!alreadyStopped) {
      stopWalking();
      alreadyStopped = true;
    }

    if (robotCommand != 'S') {
      alreadyStopped = false;
    }
  }
}
