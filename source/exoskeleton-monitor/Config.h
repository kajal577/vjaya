#ifndef CONFIG_H
#define CONFIG_H

// ESP32 UART2
#define DXL_RX_PIN 16
#define DXL_TX_PIN 17

// Emergency-stop status input
#define ESTOP_PIN 27

// Dynamixel AX-12A settings
#define DXL_ID 1
#define DXL_BAUDRATE 1000000

// Communication
#define DXL_TIMEOUT_MS 100
#define DXL_SETTLE_MS 5

// Monitoring intervals
#define MONITOR_INTERVAL_MS 1000

// Monitoring thresholds (diagnostic warnings only)
#define MIN_SERVO_VOLTAGE 9.0
#define MAX_SERVO_VOLTAGE 12.5
#define MAX_SERVO_TEMPERATURE 70

#endif