
#ifndef CONFIG_H
#define CONFIG_H

// LDR sensor pins
#define LDR_TOP_LEFT      A0
#define LDR_TOP_RIGHT     A1
#define LDR_BOTTOM_LEFT   A2
#define LDR_BOTTOM_RIGHT  A3

// Servo signal pins
#define HORIZONTAL_SERVO_PIN 9
#define VERTICAL_SERVO_PIN   10

// Initial servo positions
#define HORIZONTAL_INITIAL_ANGLE 90
#define VERTICAL_INITIAL_ANGLE   90

// Servo movement limits
#define SERVO_MIN_ANGLE 10
#define SERVO_MAX_ANGLE 170

// Tracking sensitivity
#define LIGHT_TOLERANCE 35

// Servo movement step
#define SERVO_STEP 1

// Delay between tracking cycles
#define TRACKING_DELAY 20

#endif
