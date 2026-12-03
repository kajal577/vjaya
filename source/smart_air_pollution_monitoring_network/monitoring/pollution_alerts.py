
from config import (
    PM25_WARNING,
    PM25_DANGER,
    CO2_WARNING,
    CO2_DANGER
)


class PollutionAlertManager:

    def check(self, pm25, co2):

        alerts = []

        if pm25 is not None:

            if pm25 >= PM25_DANGER:
                alerts.append({
                    "type": "danger",
                    "sensor": "PM2.5",
                    "message": "Dangerously high PM2.5 concentration."
                })

            elif pm25 >= PM25_WARNING:
                alerts.append({
                    "type": "warning",
                    "sensor": "PM2.5",
                    "message": "PM2.5 concentration is elevated."
                })

        if co2 is not None:

            if co2 >= CO2_DANGER:
                alerts.append({
                    "type": "danger",
                    "sensor": "CO2",
                    "message": "CO2 concentration is very high."
                })

            elif co2 >= CO2_WARNING:
                alerts.append({
                    "type": "warning",
                    "sensor": "CO2",
                    "message": "CO2 concentration is elevated."
                })

        return alerts
