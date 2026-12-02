
import board
import busio
import config

from adafruit_pca9685 import PCA9685
from adafruit_motor import servo


class PCA9685Driver:

    def __init__(self):

        self.i2c = None
        self.pca = None
        self.servos = {}

        self.initialized = False

    def initialize(self):

        try:

            print("[HARDWARE] Initializing PCA9685...")

            self.i2c = busio.I2C(
                board.SCL,
                board.SDA
            )

            self.pca = PCA9685(
                self.i2c,
                address=int(
                    __import__("os").getenv(
                        "PCA9685_ADDRESS",
                        hex(config.I2C_ADDRESS)
                    ),
                    0
                )
            )

            self.pca.frequency = config.PWM_FREQUENCY

            for finger, channel in config.SERVO_CHANNELS.items():

                self.servos[finger] = servo.Servo(
                    self.pca.channels[channel],
                    min_pulse=500,
                    max_pulse=2500,
                    actuation_range=180
                )

            self.initialized = True

            print("[HARDWARE] PCA9685 initialized.")

            return True

        except Exception as error:

            print("[HARDWARE ERROR]", error)

            self.release()

            return False

    def set_angle(self, finger, angle):

        if not self.initialized:

            return False

        if finger not in self.servos:

            print("[HARDWARE] Unknown servo:", finger)

            return False

        try:

            self.servos[finger].angle = float(angle)

            return True

        except Exception as error:

            print("[SERVO ERROR]", finger, error)

            return False

    def set_all_angles(self, angles):

        if not self.initialized:
            return False

        success = True

        for finger, angle in angles.items():

            if not self.set_angle(finger, angle):

                success = False

        return success

    def release(self):

        if self.pca is not None:

            try:

                self.pca.deinit()

            except Exception:
                pass

            self.pca = None

        self.servos.clear()

        self.initialized = False

        print("[HARDWARE] PCA9685 released.")
