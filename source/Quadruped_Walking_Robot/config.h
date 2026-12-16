
#ifndef CONFIG_H
#define CONFIG_H

// PCA9685 I2C address
#define PCA9685_ADDRESS 0x40

// Servo pulse range - adjust for your servo model if necessary
#define SERVO_MIN_PULSE  110
#define SERVO_MAX_PULSE  500
#define SERVO_FREQUENCY  50

// Leg numbers
#define FRONT_LEFT   0
#define FRONT_RIGHT  1
#define REAR_LEFT    2
#define REAR_RIGHT   3

// PCA9685 channel mapping
// Each leg has one hip servo and one knee servo.
const uint8_t HIP_CHANNEL[4] = {
  0,  // Front Left
  2,  // Front Right
  4,  // Rear Left
  6   // Rear Right
};

const uint8_t KNEE_CHANNEL[4] = {
  1,  // Front Left
  3,  // Front Right
  5,  // Rear Left
  7   // Rear Right
};

// Servo calibration.
// Change these values to match your mechanical assembly.
const int SERVO_OFFSET[16] = {
  0, 0, 0, 0, 0, 0, 0, 0,
  0, 0, 0, 0, 0, 0, 0, 0
};

// Set an entry to true if that servo moves in the opposite direction.
const bool SERVO_REVERSE[16] = {
  false, false, false, false,
  false, false, false, false,
  false, false, false, false,
  false, false, false, false
};

// Starting posture
const int HIP_HOME = 70;
const int KNEE_HOME = 90;

// Walking angles
const int HIP_FORWARD = 110;
const int HIP_BACKWARD = 70;
const int KNEE_LIFT = 65;

// Movement timing in milliseconds
const int SERVO_MOVE_DELAY = 15;
const int STEP_PAUSE = 100;

// Smooth movement increments
const int MOVEMENT_STEPS = 5;

#endif
