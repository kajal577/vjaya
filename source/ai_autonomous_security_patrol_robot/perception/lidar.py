
import math
import threading


class LidarMonitor:

    def __init__(self):

        self.scan_data = []
        self.angle_min = 0.0
        self.angle_increment = 0.0

        self.lock = threading.Lock()

    def update_scan(self, ranges, angle_min=0.0, angle_increment=0.0):

        with self.lock:

            self.scan_data = list(ranges)
            self.angle_min = angle_min
            self.angle_increment = angle_increment

    def get_scan(self):

        with self.lock:
            return list(self.scan_data)

    def get_closest_obstacle(self):

        with self.lock:

            valid = [
                value for value in self.scan_data
                if math.isfinite(value) and value > 0
            ]

            if not valid:
                return None

            return min(valid)

    def get_scan_status(self):

        distance = self.get_closest_obstacle()

        if distance is None:
            return "NO DATA"

        return f"{distance:.2f} meters"

    def clear(self):

        with self.lock:
            self.scan_data = []
