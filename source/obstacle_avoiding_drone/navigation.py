from models import NavigationAdvice

class NavigationAdvisor:
    """
    Advisory-only logic. It does not steer, arm, take off, land, or send
    MAVLink setpoints. A single forward-facing range sensor cannot determine
    a safe alternate route.
    """
    def __init__(self, config: dict):
        self.advisory_only = bool(config.get("allow_advisory_only", True))

    def recommend(self, assessment, flight_state) -> NavigationAdvice:
        if not flight_state.connected:
            return NavigationAdvice("HOLD_TEST", "No flight-controller heartbeat.")
        if assessment.status == "UNKNOWN":
            return NavigationAdvice("HOLD_TEST", "Sensor data is not trustworthy.")
        if assessment.status == "STOP":
            return NavigationAdvice("STOP_RECOMMENDED",
                                    "Forward obstacle detected; do not continue toward it.")
        if assessment.status == "CAUTION":
            return NavigationAdvice("SLOW_OR_HOLD",
                                    "Caution distance reached; verify with a safe test setup.")
        return NavigationAdvice("CLEAR_FORWARD_ONLY",
                                "Forward sensor corridor is clear; this is not proof the full path is clear.")
