
import random

from config import (
    HARDWARE_MODE,
    ADS_ADDRESS,
    TURBIDITY_CHANNEL,
    ADS_GAIN,
    TURBIDITY_SLOPE,
    TURBIDITY_OFFSET,
    TURBIDITY_REFERENCE_VOLTAGE
)


class TurbiditySensor:

    def __init__(self):
        self.ads = None
        self.channel = None

        if HARDWARE_MODE == "real":
            import board
            import busio
            import adafruit_ads1x15.ads1115 as ADS
            from adafruit_ads1x15.analog_in import AnalogIn

            i2c = busio.I2C(board.SCL, board.SDA)
            self.ads = ADS.ADS1115(i2c, address=ADS_ADDRESS)
            self.ads.gain = ADS_GAIN

            self.channel = AnalogIn(
                self.ads,
                getattr(ADS, f"P{TURBIDITY_CHANNEL}")
            )

    def read_voltage(self):
        if HARDWARE_MODE == "mock":
            return round(random.uniform(3.5, 4.1), 3)

        return self.channel.voltage

    def voltage_to_ntu(self, voltage):
        # Generic linear calibration placeholder.
        # Replace with calibration obtained using NTU standards.
        ntu = (
            (TURBIDITY_REFERENCE_VOLTAGE - voltage)
            * TURBIDITY_SLOPE
            + TURBIDITY_OFFSET
        )

        return max(0.0, round(ntu, 2))

    def read(self):
        voltage = self.read_voltage()
        return self.voltage_to_ntu(voltage)
