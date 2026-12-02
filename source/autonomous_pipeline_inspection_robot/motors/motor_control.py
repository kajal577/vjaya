
from gpiozero import Motor
from config import (
    HARDWARE_ENABLED,
    LEFT_MOTOR_FORWARD,
    LEFT_MOTOR_BACKWARD,
    RIGHT_MOTOR_FORWARD,
    RIGHT_MOTOR_BACKWARD,
    DEFAULT_SPEED,
    MAX_SPEED
)


class MotorControl:

    def __init__(self):

        self.left_motor = None
        self.right_motor = None

        self.speed = DEFAULT_SPEED

        self.connected = False

        self.last_command = "STOP"

        if HARDWARE_ENABLED:
            self.initialize()

    # ======================================
    # INITIALIZE MOTORS
    # ======================================

    def initialize(self):

        try:

            self.left_motor = Motor(
                forward=LEFT_MOTOR_FORWARD,
                backward=LEFT_MOTOR_BACKWARD,
                pwm=True
            )

            self.right_motor = Motor(
                forward=RIGHT_MOTOR_FORWARD,
                backward=RIGHT_MOTOR_BACKWARD,
                pwm=True
            )

            self.connected = True

            print("[MOTOR] Motors initialized")

        except Exception as error:

            print("[MOTOR ERROR]", error)

            self.connected = False

    # ======================================
    # SET SPEED
    # ======================================

    def set_speed(self, speed):

        speed = float(speed)

        self.speed = max(
            0.0,
            min(speed, MAX_SPEED)
        )

        return self.speed

    # ======================================
    # FORWARD
    # ======================================

    def forward(self, speed=None):

        if speed is not None:
            self.set_speed(speed)

        if not self.connected:
            return False

        self.left_motor.forward(self.speed)

        self.right_motor.forward(self.speed)

        self.last_command = "FORWARD"

        return True

    # ======================================
    # BACKWARD
    # ======================================

    def backward(self, speed=None):

        if speed is not None:
            self.set_speed(speed)

        if not self.connected:
            return False

        self.left_motor.backward(self.speed)

        self.right_motor.backward(self.speed)

        self.last_command = "BACKWARD"

        return True

    # ======================================
    # TURN LEFT
    # ======================================

    def left(self, speed=None):

        if speed is not None:
            self.set_speed(speed)

        if not self.connected:
            return False

        self.left_motor.backward(self.speed)

        self.right_motor.forward(self.speed)

        self.last_command = "LEFT"

        return True

    # ======================================
    # TURN RIGHT
    # ======================================

    def right(self, speed=None):

        if speed is not None:
            self.set_speed(speed)

        if not self.connected:
            return False

        self.left_motor.forward(self.speed)

        self.right_motor.backward(self.speed)

        self.last_command = "RIGHT"

        return True

    # ======================================
    # STOP MOTORS
    # ======================================

    def stop(self):

        if self.connected:

            self.left_motor.stop()

            self.right_motor.stop()

        self.last_command = "STOP"

        return True

    # ======================================
    # STATUS
    # ======================================

    def get_status(self):

        return {
            "connected": self.connected,
            "speed": self.speed,
            "last_command": self.last_command
        }

    # ======================================
    # CLEANUP
    # ======================================

    def cleanup(self):

        self.stop()

        if self.left_motor:
            self.left_motor.close()

        if self.right_motor:
            self.right_motor.close()

        self.connected = False
