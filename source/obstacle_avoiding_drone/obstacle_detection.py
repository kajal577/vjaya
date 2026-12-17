import time
from models import ObstacleAssessment

class ObstacleDetector:
    def __init__(self, config: dict):
        self.stop_distance = float(config["stop_distance_m"])
        self.caution_distance = float(config["caution_distance_m"])
        self.minimum_quality = int(config["minimum_quality"])
        self.stale_after = float(config["stale_after_s"])

    def assess(self, reading) -> ObstacleAssessment:
        age = time.monotonic() - reading.timestamp
        if (not reading.valid or reading.distance_m is None
                or reading.quality < self.minimum_quality
                or age > self.stale_after):
            return ObstacleAssessment("UNKNOWN", None,
                                      "Missing, weak, invalid, or stale LiDAR reading.")
        distance = reading.distance_m
        if distance <= self.stop_distance:
            return ObstacleAssessment("STOP", distance,
                                      "Obstacle is inside the configured stop threshold.")
        if distance <= self.caution_distance:
            return ObstacleAssessment("CAUTION", distance,
                                      "Obstacle is inside the caution threshold.")
        return ObstacleAssessment("CLEAR", distance,
                                  "No obstacle inside the configured forward sensor corridor.")
