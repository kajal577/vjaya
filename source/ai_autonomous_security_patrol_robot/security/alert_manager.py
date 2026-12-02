
import logging

logger = logging.getLogger(__name__)


class AlertManager:

    def __init__(self, event_logger):

        self.event_logger = event_logger
        self.alert_history = []

    def send_alert(self, alert_type, message, details=None):

        alert = self.event_logger.log_event(
            alert_type,
            message,
            details
        )

        self.alert_history.append(alert)

        logger.warning(
            "SECURITY ALERT: %s",
            message
        )

        return alert

    def human_detected(self, detection):

        return self.send_alert(
            "HUMAN_DETECTED",
            "A person was detected by the patrol robot.",
            detection
        )

    def intrusion_detected(self, zone, detection):

        return self.send_alert(
            "INTRUSION_DETECTED",
            f"Person detected inside restricted zone: {zone}",
            detection
        )

    def obstacle_detected(self, distance):

        return self.send_alert(
            "OBSTACLE_DETECTED",
            "Obstacle detected during patrol.",
            {"distance": distance}
        )

    def get_alerts(self):

        return list(self.alert_history)
