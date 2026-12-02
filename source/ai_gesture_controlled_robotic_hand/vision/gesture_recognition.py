
class GestureRecognizer:

    def __init__(self):

        self.finger_states = {
            "thumb": False,
            "index": False,
            "middle": False,
            "ring": False,
            "pinky": False
        }

        self.current_gesture = "NO HAND"

    def recognize(self, landmarks, handedness=None):

        if landmarks is None:

            self.current_gesture = "NO HAND"

            self.finger_states = {
                name: False
                for name in self.finger_states
            }

            return self.current_gesture, self.finger_states.copy()

        points = landmarks.landmark

        # ----------------------------------
        # THUMB DETECTION
        # ----------------------------------

        thumb_tip = points[4]
        thumb_ip = points[3]

        if handedness == "Left":

            thumb_open = thumb_tip.x < thumb_ip.x

        else:

            thumb_open = thumb_tip.x > thumb_ip.x

        # ----------------------------------
        # OTHER FINGER DETECTION
        # ----------------------------------

        finger_data = {
            "index": (8, 6),
            "middle": (12, 10),
            "ring": (16, 14),
            "pinky": (20, 18)
        }

        self.finger_states["thumb"] = thumb_open

        for finger, (tip, pip) in finger_data.items():

            tip_point = points[tip]
            pip_point = points[pip]

            self.finger_states[finger] = (
                tip_point.y < pip_point.y
            )

        return (
            self.identify_gesture(),
            self.finger_states.copy()
        )

    def identify_gesture(self):

        states = self.finger_states

        thumb = states["thumb"]
        index = states["index"]
        middle = states["middle"]
        ring = states["ring"]
        pinky = states["pinky"]

        # All fingers open

        if all(states.values()):

            gesture = "OPEN PALM"

        # All fingers closed

        elif not any(states.values()):

            gesture = "FIST"

        # Thumbs up

        elif (
            thumb and
            not index and
            not middle and
            not ring and
            not pinky
        ):

            gesture = "THUMBS UP"

        # Victory sign

        elif (
            index and
            middle and
            not ring and
            not pinky
        ):

            gesture = "VICTORY"

        # Pointing gesture

        elif (
            index and
            not middle and
            not ring and
            not pinky
        ):

            gesture = "POINTING"

        # Little finger gesture

        elif (
            pinky and
            not index and
            not middle and
            not ring
        ):

            gesture = "PINKY"

        # Individual finger combinations

        else:

            gesture = "CUSTOM GESTURE"

        self.current_gesture = gesture

        return gesture

    def get_finger_states(self):

        return self.finger_states.copy()
