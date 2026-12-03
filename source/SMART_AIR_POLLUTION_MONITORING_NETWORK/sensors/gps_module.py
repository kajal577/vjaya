
import logging
import serial
import pynmea2

from config import GPS_PORT, GPS_BAUDRATE

logger = logging.getLogger(__name__)


class GPSModule:

    def __init__(self):
        self.ser = None
        self.last_location = {
            "latitude": None,
            "longitude": None
        }

    def connect(self):

        try:
            self.ser = serial.Serial(
                GPS_PORT,
                GPS_BAUDRATE,
                timeout=2
            )

            logger.info("GPS module connected.")

        except serial.SerialException as error:
            logger.error("GPS connection failed: %s", error)
            self.ser = None

    def read_data(self):

        if not self.ser or not self.ser.is_open:
            return self.last_location.copy()

        try:
            for _ in range(10):

                line = self.ser.readline().decode(
                    "ascii",
                    errors="ignore"
                ).strip()

                if not line.startswith("$"):
                    continue

                try:
                    message = pynmea2.parse(line)

                    if message.sentence_type == "GGA":

                        if int(message.gps_qual or 0) > 0:

                            self.last_location = {
                                "latitude": float(message.latitude),
                                "longitude": float(message.longitude)
                            }

                            return self.last_location.copy()

                    elif message.sentence_type == "RMC":

                        if message.status == "A":

                            self.last_location = {
                                "latitude": float(message.latitude),
                                "longitude": float(message.longitude)
                            }

                            return self.last_location.copy()

                except (pynmea2.ParseError, ValueError):
                    continue

        except (serial.SerialException, OSError) as error:
            logger.error("GPS reading error: %s", error)

        return self.last_location.copy()

    def close(self):

        if self.ser and self.ser.is_open:
            self.ser.close()
            logger.info("GPS disconnected.")
