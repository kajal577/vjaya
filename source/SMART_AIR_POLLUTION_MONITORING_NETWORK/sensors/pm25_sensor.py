
import logging
import serial
from config import PM25_PORT, PM25_BAUDRATE

logger = logging.getLogger(__name__)


class PM25Sensor:

    def __init__(self):
        self.ser = None

    def connect(self):

        try:
            self.ser = serial.Serial(
                PM25_PORT,
                PM25_BAUDRATE,
                timeout=2
            )

            logger.info("PMS5003 connected.")

        except serial.SerialException as error:
            logger.error("PMS5003 connection failed: %s", error)
            self.ser = None

    def read_data(self):

        if not self.ser or not self.ser.is_open:
            return {
                "pm1": None,
                "pm25": None,
                "pm10": None
            }

        try:
            while True:

                header = self.ser.read(1)

                if header != b"\x42":
                    continue

                second = self.ser.read(1)

                if second != b"\x4d":
                    continue

                remaining = self.ser.read(30)

                if len(remaining) != 30:
                    return {
                        "pm1": None,
                        "pm25": None,
                        "pm10": None
                    }

                frame = b"\x42\x4d" + remaining

                frame_length = int.from_bytes(frame[2:4], "big")

                if frame_length != 28:
                    continue

                checksum = sum(frame[:30])
                received_checksum = int.from_bytes(frame[30:32], "big")

                if checksum != received_checksum:
                    continue

                return {
                    "pm1": int.from_bytes(frame[10:12], "big"),
                    "pm25": int.from_bytes(frame[12:14], "big"),
                    "pm10": int.from_bytes(frame[14:16], "big")
                }

        except (serial.SerialException, OSError) as error:
            logger.error("PMS5003 reading error: %s", error)

        return {
            "pm1": None,
            "pm25": None,
            "pm10": None
        }

    def close(self):

        if self.ser and self.ser.is_open:
            self.ser.close()
            logger.info("PMS5003 disconnected.")
