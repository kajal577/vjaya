
import cv2
import mediapipe as mp
import config


class HandTracker:

    def __init__(self):

        self.mp_hands = mp.solutions.hands
        self.mp_draw = mp.solutions.drawing_utils

        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=config.MAX_HANDS,
            min_detection_confidence=config.DETECTION_CONFIDENCE,
            min_tracking_confidence=config.TRACKING_CONFIDENCE
        )

        self.landmarks = None
        self.handedness = None

    def process_frame(self, frame):

        rgb_frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        results = self.hands.process(rgb_frame)

        self.landmarks = None
        self.handedness = None

        if results.multi_hand_landmarks:

            hand_landmarks = results.multi_hand_landmarks[0]

            self.landmarks = hand_landmarks

            if results.multi_handedness:

                self.handedness = (
                    results.multi_handedness[0]
                    .classification[0].label
                )

            if config.DRAW_LANDMARKS:

                self.mp_draw.draw_landmarks(
                    frame,
                    hand_landmarks,
                    self.mp_hands.HAND_CONNECTIONS
                )

        return frame, self.landmarks

    def get_landmark(self, index):

        if self.landmarks is None:
            return None

        if index < 0 or index >= 21:
            return None

        return self.landmarks.landmark[index]

    def close(self):

        self.hands.close()

        print("[VISION] Hand tracker closed.")
