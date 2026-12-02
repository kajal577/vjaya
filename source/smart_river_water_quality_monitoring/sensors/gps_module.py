
import random
import serial
import pynmea2

from config import (
    HARDWARE_MODE,
    GPS_PORT,
    GPS_BAUDRATE
)


class GPSModule:

    def __init__(self):
        self.connection = None

        if HARDWARE_MODE == "real":
            self.connection = serial.Serial(
                GPS_PORT,
                GPS_BAUDRATE,
                timeout=2
            )

    def read(self):
        if HARDWARE_MODE == "mock":
            return {
                "latitude": round(
                    25.5941 + random.uniform(-0.001, 0.001), 6
                ),
                "longitude": round(
                    85.1376 + random.uniform(-0.001, 0.001), 6
                ),
                "gps_valid": True
            }

        try:
            for _ in range(10):
                line = self.connection.readline().decode(
                    "ascii",
                    errors="replace"
                ).strip()

                if not line.startswith(("$GPGGA", "$GNGGA")):
                    continue

                message = pynmea2.parse(line)

                if message.latitude and message.longitude:
                    return {
                        "latitude": round(message.latitude, 6),
                        "longitude": round(message.longitude, 6),
                        "gps_valid": True
                    }

        except Exception:
            pass

        return {
            "latitude": None,
            "longitude": None,
            "gps_valid": False
        }
