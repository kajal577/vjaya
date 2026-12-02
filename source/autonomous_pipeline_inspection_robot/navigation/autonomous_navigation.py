
import threading
import time

from motors.motor_control import MotorControl
from sensors.obstacle_detection import ObstacleDetection

from config import (
    AUTO_SPEED,
    NAVIGATION_INTERVAL,
    MAX_INSPECTION_TIME,
    STOP_ON_OBSTACLE
)


class AutonomousNavigation:

    def __init__(
        self,
        motor_controller,
        obstacle_sensor
    ):

        self.motors = motor_controller

        self.sensor = obstacle_sensor

        self.running = False

        self.paused = False

        self.start_time = None

        self.thread = None

        self.lock = threading.Lock()

        self.status = "IDLE"

        self.last_distance = None

        self.last_error = None

    # ======================================
    # START AUTONOMOUS MODE
    # ======================================

    def start(self):

        with self.lock:

            if self.running:
                return True

            if not self.motors.connected:
                return False

            if not self.sensor.connected:
                self.last_error = (
                    "Obstacle sensor unavailable"
                )
                return False

            self.running = True

            self.paused = False

            self.start_time = time.time()

            self.status = "RUNNING"

            self.last_error = None

            self.thread = threading.Thread(
                target=self._navigation_loop,
                daemon=True
            )

            self.thread.start()

        print("[NAVIGATION] Autonomous mode started")

        return True

    # ======================================
    # NAVIGATION LOOP
    # ======================================

    def _navigation_loop(self):

        try:

            while self.running:

                if self.paused:

                    self.motors.stop()

                    time.sleep(0.1)

                    continue

                elapsed = (
                    time.time() - self.start_time
                )

                if elapsed >= MAX_INSPECTION_TIME:

                    self.stop()

                    self.status = "TIME_LIMIT_REACHED"

                    break

                distance = self.sensor.get_distance()

                self.last_distance = distance

                if distance is None:

                    self.motors.stop()

                    self.last_error = (
                        "Unable to read obstacle sensor"
                    )

                    self.status = "SENSOR_ERROR"

                    self.running = False

                    break

                if (
                    STOP_ON_OBSTACLE
                    and distance <= 20
                ):

                    self.motors.stop()

                    self.status = "OBSTACLE_DETECTED"

                    print(
                        "[NAVIGATION] Obstacle detected:",
                        distance,
                        "cm"
                    )

                    self.running = False

                    break

                self.motors.forward(
                    AUTO_SPEED
                )

                self.status = "MOVING_FORWARD"

                time.sleep(
                    NAVIGATION_INTERVAL
                )

        except Exception as error:

            self.last_error = str(error)

            self.status = "ERROR"

            print("[NAVIGATION ERROR]", error)

            self.running = False

        finally:

            self.motors.stop()

            if self.status == "RUNNING":
                self.status = "STOPPED"

    # ======================================
    # PAUSE NAVIGATION
    # ======================================

    def pause(self):

        if not self.running:
            return False

        self.paused = True

        self.motors.stop()

        self.status = "PAUSED"

        return True

    # ======================================
    # RESUME NAVIGATION
    # ======================================

    def resume(self):

        if not self.running:
            return False

        self.paused = False

        self.status = "RUNNING"

        return True

    # ======================================
    # STOP NAVIGATION
    # ======================================

    def stop(self):

        self.running = False

        self.motors.stop()

        self.status = "STOPPED"

        if (
            self.thread
            and self.thread.is_alive()
            and threading.current_thread() != self.thread
        ):

            self.thread.join(timeout=2)

        print("[NAVIGATION] Autonomous mode stopped")

        return True

    # ======================================
    # NAVIGATION STATUS
    # ======================================

    def get_status(self):

        return {
            "running": self.running,
            "paused": self.paused,
            "status": self.status,
            "distance_cm": self.last_distance,
            "elapsed_seconds": (
                round(time.time() - self.start_time, 1)
                if self.start_time else 0
            ),
            "error": self.last_error
        }
