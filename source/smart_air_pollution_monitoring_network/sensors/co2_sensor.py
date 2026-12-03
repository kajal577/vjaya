
import logging
import serial

from config import CO2_PORT, CO2_BAUDRATE

logger = logging.getLogger(__name__)


class CO2Sensor:

    def __init__(self):
        self.ser = None

    def connect(self):

        try:
            self.ser = serial.Serial(
                CO2_PORT,
                CO2_BAUDRATE,
                timeout=2
            )

            logger.info("MH-Z19B connected.")

        except serial.SerialException as error:
            logger.error("CO2 connection failed: %s", error)
            self.ser = None

    def read_data(self):

        if not self.ser or not self.ser.is_open:
            return None

        try:
            command = bytearray([
                0xFF, 0x01, 0x86,
                0x00, 0x00, 0x00,
                0x00, 0x00, 0x79
            ])

            self.ser.reset_input_buffer()
            self.ser.write(command)

            response = self.ser.read(9)

            if len(response) != 9:
                return None

            if response[0] != 0xFF or response[1] != 0x86:
                return None

            checksum = (0xFF - (
                sum(response[1:8]) % 256
            ) + 1) & 0xFF

            if checksum != response[8]:
                logger.warning("Invalid CO2 checksum.")
                return None

            co2 = response[2] * 256 + response[3]

            return co2

        except (serial.SerialException, OSError) as error:
            logger.error("CO2 reading error: %s", error)
            return None

    def close(self):

        if self.ser and self.ser.is_open:
            self.ser.close()
            logger.info("MH-Z19B disconnected.")
