
from datetime import datetime, timezone


class WaterQualityMonitor:

    def process_readings(
        self,
        ph,
        turbidity,
        temperature,
        gps
    ):
        return {
            "timestamp": datetime.now(
                timezone.utc
            ).isoformat(),

            "ph": ph,
            "turbidity": turbidity,
            "temperature": temperature,

            "latitude": gps.get("latitude"),
            "longitude": gps.get("longitude"),
            "gps_valid": gps.get("gps_valid", False)
        }
