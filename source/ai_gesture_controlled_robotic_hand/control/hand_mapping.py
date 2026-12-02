
import config


class HandMapping:

    def __init__(self):

        self.open_angles = config.OPEN_ANGLES
        self.closed_angles = config.CLOSED_ANGLES

    def calculate_angles(self, finger_states):

        servo_angles = {}

        for finger, is_open in finger_states.items():

            if is_open:

                angle = self.open_angles[finger]

            else:

                angle = self.closed_angles[finger]

            servo_angles[finger] = angle

        return servo_angles

    def get_gesture_angles(self, gesture):

        if gesture == "OPEN PALM":

            return self.open_angles.copy()

        if gesture == "FIST":

            return self.closed_angles.copy()

        return None

    def get_default_position(self):

        return self.closed_angles.copy()
