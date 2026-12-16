
#include "gait.h"
#include "config.h"

Adafruit_PWMServoDriver pwm = Adafruit_PWMServoDriver(PCA9685_ADDRESS);

extern char robotCommand;

int currentHip[4] = {
  HIP_HOME, HIP_HOME, HIP_HOME, HIP_HOME
};

int currentKnee[4] = {
  KNEE_HOME, KNEE_HOME, KNEE_HOME, KNEE_HOME
};

// Convert angle into PCA9685 pulse
void setServoAngle(uint8_t channel, int angle) {

  if (channel > 15) return;

  angle += SERVO_OFFSET[channel];

  if (SERVO_REVERSE[channel]) {
    angle = 180 - angle;
  }

  angle = constrain(angle, 0, 180);

  int pulse = map(
    angle,
    0,
    180,
    SERVO_MIN_PULSE,
    SERVO_MAX_PULSE
  );

  pwm.setPWM(channel, 0, pulse);
}

// Read serial commands while moving
static void readRobotCommand() {

  while (Serial.available() > 0) {

    char received = Serial.read();

    if (received == 'F' || received == 'f') {
      robotCommand = 'F';
    }
    else if (received == 'B' || received == 'b') {
      robotCommand = 'B';
    }
    else if (received == 'S' || received == 's') {
      robotCommand = 'S';
    }
  }
}

// Delay that can be interrupted by a new command
static bool movementDelay(unsigned long duration) {

  unsigned long startTime = millis();

  while (millis() - startTime < duration) {

    readRobotCommand();

    if (robotCommand == 'S') {
      return false;
    }

    delay(2);
  }

  return true;
}

// Smoothly move one leg to a target position
static bool moveLeg(uint8_t leg, int targetHip, int targetKnee) {

  if (leg > 3) return false;

  int startHip = currentHip[leg];
  int startKnee = currentKnee[leg];

  for (int i = 1; i <= MOVEMENT_STEPS; i++) {

    readRobotCommand();

    if (robotCommand == 'S') {
      return false;
    }

    int hip = startHip +
      ((targetHip - startHip) * i) / MOVEMENT_STEPS;

    int knee = startKnee +
      ((targetKnee - startKnee) * i) / MOVEMENT_STEPS;

    setServoAngle(HIP_CHANNEL[leg], hip);
    setServoAngle(KNEE_CHANNEL[leg], knee);

    if (!movementDelay(SERVO_MOVE_DELAY)) {
      return false;
    }
  }

  currentHip[leg] = targetHip;
  currentKnee[leg] = targetKnee;

  return true;
}

// Set one leg to a known starting position
void setLeg(uint8_t leg, int hipAngle, int kneeAngle) {

  if (leg > 3) return;

  setServoAngle(HIP_CHANNEL[leg], hipAngle);
  setServoAngle(KNEE_CHANNEL[leg], kneeAngle);

  currentHip[leg] = hipAngle;
  currentKnee[leg] = kneeAngle;
}

// Initialize PCA9685 and servos
void initializeServos() {

  pwm.begin();
  pwm.setPWMFreq(SERVO_FREQUENCY);

  delay(500);

  standPosition();
}

// Set all legs to the starting posture
void standPosition() {

  for (uint8_t leg = 0; leg < 4; leg++) {

    setLeg(leg, HIP_HOME, KNEE_HOME);
    delay(100);
  }
}

// Stop and return to the starting posture
void stopWalking() {

  for (uint8_t leg = 0; leg < 4; leg++) {

    moveLeg(leg, HIP_HOME, KNEE_HOME);
  }
}

// Move one leg through a forward or backward step
static bool stepLeg(uint8_t leg, bool forward) {

  int swingAngle = forward
    ? HIP_FORWARD
    : HIP_BACKWARD;

  int resetAngle = forward
    ? HIP_BACKWARD
    : HIP_FORWARD;

  // Lift the leg
  if (!moveLeg(leg, currentHip[leg], KNEE_LIFT)) {
    return false;
  }

  // Swing the leg
  if (!moveLeg(leg, swingAngle, KNEE_LIFT)) {
    return false;
  }

  // Put the leg down
  if (!moveLeg(leg, swingAngle, KNEE_HOME)) {
    return false;
  }

  // Move the leg back on the ground
  if (!moveLeg(leg, resetAngle, KNEE_HOME)) {
    return false;
  }

  return movementDelay(STEP_PAUSE);
}

// One complete forward walking cycle
void walkForward() {

  const uint8_t sequence[4] = {
    FRONT_LEFT,
    REAR_RIGHT,
    FRONT_RIGHT,
    REAR_LEFT
  };

  for (uint8_t i = 0; i < 4; i++) {

    readRobotCommand();

    if (robotCommand != 'F') return;

    if (!stepLeg(sequence[i], true)) return;
  }
}

// One complete backward walking cycle
void walkBackward() {

  const uint8_t sequence[4] = {
    FRONT_LEFT,
    REAR_RIGHT,
    FRONT_RIGHT,
    REAR_LEFT
  };

  for (uint8_t i = 0; i < 4; i++) {

    readRobotCommand();

    if (robotCommand != 'B') return;

    if (!stepLeg(sequence[i], false)) return;
  }
}
