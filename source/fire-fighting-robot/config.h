
#ifndef CONFIG_H
#define CONFIG_H

// Flame sensor pins
#define FLAME_LEFT_PIN    2
#define FLAME_CENTER_PIN  3
#define FLAME_RIGHT_PIN   4

// Flame sensor logic
#define FLAME_ACTIVE_STATE LOW

// L298N motor driver pins
#define MOTOR_IN1 5
#define MOTOR_IN2 6
#define MOTOR_IN3 7
#define MOTOR_IN4 8

// Water pump driver pin
#define PUMP_PIN 9

// Pump relay logic
#define PUMP_ON_STATE  LOW
#define PUMP_OFF_STATE HIGH

// Pump operation duration
#define PUMP_DURATION 3000UL

#endif
