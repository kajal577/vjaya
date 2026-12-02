
import time

from gpiozero import DistanceSensor

from config import (
    HARDWARE_ENABLED,
    ULTRASONIC_TRIGGER_PIN,
    ULTRASONIC_ECHO_PIN,
    SENSOR_MAX_DISTANCE_M,
    OBSTACLE_DISTANCE_CM
)


class ObstacleDetection:

    def __init__(self):

        self.sensor = None

        self.distance_cm = None

        self.obstacle_detected = False

        self.connected = False

        if HARDWARE_ENABLED:
            self.initialize()

    # ======================================
    # INITIALIZE SENSOR
    # ======================================

    def initialize(self):

        try:

            self.sensor = DistanceSensor(
                echo=ULTRASONIC_ECHO_PIN,
                trigger=ULTRASONIC_TRIGGER_PIN,
                max_distance=SENSOR_MAX_DISTANCE_M,
                queue_len=3
            )

            self.connected = True

            print("[SENSOR] Ultrasonic sensor initialized")

        except Exception as error:

            print("[SENSOR ERROR]", error)

            self.connected = False

    # ======================================
    # READ DISTANCE
    # ======================================

    def get_distance(self):

        if not self.connected:
            return None

        try:

            distance = self.sensor.distance * 100

            self.distance_cm = round(
                distance,
                2
            )

            self.obstacle_detected = (
                self.distance_cm <= OBSTACLE_DISTANCE_CM
            )

            return self.distance_cm

        except Exception as error:

            print("[SENSOR ERROR]", error)

            return None

    # ======================================
    # CHECK OBSTACLE
    # ======================================

    def is_obstacle_detected(self):

        distance = self.get_distance()

        if distance is None:
            return False

        return distance <= OBSTACLE_DISTANCE_CM

    # ======================================
    # SENSOR STATUS
    # ======================================

    def get_status(self):

        return {
            "connected": self.connected,
            "distance_cm": self.distance_cm,
            "obstacle_detected": self.obstacle_detected
        }

    # ======================================
    # CLEANUP
    # ======================================

    def cleanup(self):

        if self.sensor:

            self.sensor.close()

            self.sensor = None

        self.connected = False
