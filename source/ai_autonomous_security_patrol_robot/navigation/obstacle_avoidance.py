
import math


class ObstacleAvoidance:

    def __init__(self, stop_distance=0.45):

        self.stop_distance = stop_distance
        self.scan_data = []
        self.blocked = False
        self.closest_distance = float("inf")

    def update_scan(self, scan):

        self.scan_data = scan or []
        valid = []

        for distance in self.scan_data:

            if (
                distance is not None
                and math.isfinite(distance)
                and distance > 0
            ):
                valid.append(distance)

        if not valid:

            self.closest_distance = float("inf")
            self.blocked = False
            return

        self.closest_distance = min(valid)

        self.blocked = (
            self.closest_distance <= self.stop_distance
        )

    def is_blocked(self):

        return self.blocked

    def get_closest_distance(self):

        return self.closest_distance

    def get_safe_direction(self):

        if not self.scan_data:
            return "UNKNOWN"

        size = len(self.scan_data)

        left = self.scan_data[:size // 2]
        right = self.scan_data[size // 2:]

        def average(values):

            valid = [
                x for x in values
                if x is not None
                and math.isfinite(x)
                and x > 0
            ]

            if not valid:
                return 0

            return sum(valid) / len(valid)

        if average(left) > average(right):
            return "LEFT"

        return "RIGHT"
