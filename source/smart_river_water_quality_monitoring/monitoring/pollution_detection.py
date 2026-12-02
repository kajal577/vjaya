
from config import (
    PH_MIN,
    PH_MAX,
    TURBIDITY_MAX,
    TEMPERATURE_MAX
)


class PollutionDetector:

    def detect(self, readings):
        alerts = []

        ph = readings.get("ph")
        turbidity = readings.get("turbidity")
        temperature = readings.get("temperature")

        if ph is not None:
            if ph < PH_MIN:
                alerts.append({
                    "type": "WARNING",
                    "parameter": "pH",
                    "message": "Water is more acidic than the configured range."
                })

            elif ph > PH_MAX:
                alerts.append({
                    "type": "WARNING",
                    "parameter": "pH",
                    "message": "Water is more alkaline than the configured range."
                })

        if turbidity is not None and turbidity > TURBIDITY_MAX:
            alerts.append({
                "type": "WARNING",
                "parameter": "Turbidity",
                "message": "Turbidity exceeds the configured threshold."
            })

        if temperature is not None and temperature > TEMPERATURE_MAX:
            alerts.append({
                "type": "WARNING",
                "parameter": "Temperature",
                "message": "Water temperature exceeds the configured threshold."
            })

        if not readings.get("gps_valid"):
            alerts.append({
                "type": "INFO",
                "parameter": "GPS",
                "message": "GPS location is currently unavailable."
            })

        return alerts
