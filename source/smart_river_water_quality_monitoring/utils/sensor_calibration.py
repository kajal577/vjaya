
class SensorCalibration:

    @staticmethod
    def calibrate_ph(voltage, known_ph):
        """
        Calculate pH calibration information
        using a known calibration solution.
        """
        return {
            "voltage": round(float(voltage), 4),
            "known_ph": float(known_ph)
        }

    @staticmethod
    def calculate_linear_slope(point1, point2):
        """
        Calculate linear calibration slope.

        point format:
        (voltage, known_value)
        """
        voltage1, value1 = point1
        voltage2, value2 = point2

        if voltage2 == voltage1:
            raise ValueError(
                "Calibration voltages must be different"
            )

        return (value2 - value1) / (voltage2 - voltage1)

    @staticmethod
    def convert_linear(voltage, slope, offset):
        return round(
            slope * voltage + offset,
            2
        )

    @staticmethod
    def validate_ph(ph):
        return 0 <= ph <= 14

    @staticmethod
    def validate_temperature(temperature):
        return -55 <= temperature <= 125

    @staticmethod
    def validate_turbidity(ntu):
        return ntu >= 0
