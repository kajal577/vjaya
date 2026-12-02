
import random

from config import (
    HARDWARE_MODE,
    ADS_ADDRESS,
    PH_CHANNEL,
    ADS_GAIN,
    PH_VOLTAGE_7,
    PH_VOLTAGE_4,
    PH_VOLTAGE_10
)


class PHSensor:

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
                getattr(ADS, f"P{PH_CHANNEL}")
            )

    def read_voltage(self):
        if HARDWARE_MODE == "mock":
            return round(random.uniform(2.3, 2.7), 3)

        return self.channel.voltage

    def voltage_to_ph(self, voltage):
        # Two-point calibration around pH 7.
        if voltage >= PH_VOLTAGE_7:
            difference = PH_VOLTAGE_7 - PH_VOLTAGE_4
            if difference == 0:
                raise ValueError("Invalid pH calibration")

            slope = 3.0 / difference
            return 7.0 + (voltage - PH_VOLTAGE_7) * slope

        difference = PH_VOLTAGE_7 - PH_VOLTAGE_10
        if difference == 0:
            raise ValueError("Invalid pH calibration")

        slope = 3.0 / difference
        return 7.0 - (PH_VOLTAGE_7 - voltage) * slope

    def read(self):
        voltage = self.read_voltage()
        ph = self.voltage_to_ph(voltage)

        return round(max(0.0, min(14.0, ph)), 2)
