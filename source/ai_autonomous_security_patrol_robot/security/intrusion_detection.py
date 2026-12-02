
import cv2
import logging
from datetime import datetime

import config

logger = logging.getLogger(__name__)


class IntrusionDetector:

    def __init__(
        self,
        restricted_zones,
        event_logger,
        alert_manager
    ):

        self.restricted_zones = restricted_zones
        self.event_logger = event_logger
        self.alert_manager = alert_manager

        self.last_alerts = {}

        self.cooldown_seconds = 10

    def is_inside_restricted_zone(self, x, y):

        for index, zone in enumerate(self.restricted_zones):

            min_x, min_y, max_x, max_y = zone

            if (
                min_x <= x <= max_x
                and min_y <= y <= max_y
            ):

                return index

        return None

    def save_evidence(self, frame):

        if frame is None:
            return None

        filename = (
            "security_"
            + datetime.now().strftime("%Y%m%d_%H%M%S_%f")
            + ".jpg"
        )

        filepath = config.CAPTURE_DIR / filename

        success = cv2.imwrite(
            str(filepath),
            frame
        )

        if success:
            return str(filepath)

        return None

    def process_detection(self, detection, frame=None):

        evidence = self.save_evidence(frame)

        details = {
            "detection": detection,
            "evidence": evidence
        }

        self.event_logger.log_event(
            "HUMAN_DETECTED",
            "Human detected by security camera.",
            details
        )

        # Restricted-zone decisions require a position
        # transformed into map coordinates by localization.

        map_position = detection.get("map_position")

        if map_position is None:
            return {
                "status": "PERSON_DETECTED",
                "intrusion": False,
                "reason": "Map position unavailable."
            }

        x, y = map_position

        zone_index = self.is_inside_restricted_zone(x, y)

        if zone_index is None:

            return {
                "status": "PERSON_DETECTED",
                "intrusion": False
            }

        current_time = datetime.now().timestamp()

        previous_time = self.last_alerts.get(zone_index, 0)

        if current_time - previous_time < self.cooldown_seconds:

            return {
                "status": "ALERT_COOLDOWN",
                "intrusion": True
            }

        self.last_alerts[zone_index] = current_time

        zone_name = f"Restricted Zone {zone_index + 1}"

        self.alert_manager.intrusion_detected(
            zone_name,
            details
        )

        logger.warning(
            "Unauthorized zone entry detected: %s",
            zone_name
        )

        return {
            "status": "INTRUSION_DETECTED",
            "intrusion": True,
            "zone": zone_name
        }
