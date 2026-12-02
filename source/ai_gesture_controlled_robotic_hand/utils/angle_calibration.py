
import config


class AngleCalibration:

    def __init__(self):

        self.servo_limits = config.SERVO_LIMITS

    def calibrate_angle(self, finger, angle):

        if finger not in self.servo_limits:

            raise ValueError(
                f"Unknown finger: {finger}"
            )

        minimum, maximum = self.servo_limits[finger]

        angle = max(minimum, min(maximum, float(angle)))

        return angle

    def calibrate_all(self, angles):

        calibrated = {}

        for finger, angle in angles.items():

            calibrated[finger] = self.calibrate_angle(
                finger,
                angle
            )

        return calibrated

    def get_limits(self, finger):

        return self.servo_limits.get(finger)
