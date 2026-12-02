
import random

from config import HARDWARE_MODE, W1_SENSOR_ID


class TemperatureSensor:

    def __init__(self):
        self.sensor = None

        if HARDWARE_MODE == "real":
            from w1thermsensor import W1ThermSensor

            if W1_SENSOR_ID:
                self.sensor = W1ThermSensor(
                    sensor_id=W1_SENSOR_ID
                )
            else:
                self.sensor = W1ThermSensor()

    def read(self):
        if HARDWARE_MODE == "mock":
            return round(random.uniform(24.0, 30.0), 2)

        temperature = self.sensor.get_temperature()

        return round(float(temperature), 2)
