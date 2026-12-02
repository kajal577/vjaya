
import cv2
import time

import config

from camera.camera_handler import CameraHandler
from vision.hand_tracking import HandTracker
from vision.gesture_recognition import GestureRecognizer

from control.hand_mapping import HandMapping
from control.servo_controller import ServoController


class GestureControlledRoboticHand:

    def __init__(self):

        self.camera = CameraHandler()

        self.hand_tracker = HandTracker()

        self.gesture_recognizer = GestureRecognizer()

        self.hand_mapping = HandMapping()

        self.servo_controller = ServoController()

        self.running = False

        self.last_gesture = "NO HAND"

        self.pending_gesture = None
        self.stable_frames = 0

    # ======================================
    # INITIALIZE APPLICATION
    # ======================================

    def initialize(self):

        print("\n====================================")
        print(" AI GESTURE CONTROLLED ROBOTIC HAND")
        print(" VJaYa Robotics")
        print("====================================\n")

        if not self.camera.initialize():

            print("[ERROR] Camera initialization failed.")

            return False

        if not self.servo_controller.initialize():

            print("[ERROR] Servo initialization failed.")

            self.camera.release()

            return False

        self.running = True

        print("[SYSTEM] Application initialized.")

        return True

    # ======================================
    # GESTURE STABILITY
    # ======================================

    def get_stable_gesture(self, gesture):

        if gesture == self.pending_gesture:

            self.stable_frames += 1

        else:

            self.pending_gesture = gesture
            self.stable_frames = 1

        if self.stable_frames >= config.GESTURE_STABILITY_FRAMES:

            return gesture

        return None

    # ======================================
    # PROCESS HAND GESTURE
    # ======================================

    def process_gesture(self, landmarks):

        if landmarks is None:

            self.pending_gesture = None
            self.stable_frames = 0

            return "NO HAND"

        gesture, finger_states = (
            self.gesture_recognizer.recognize(
                landmarks,
                self.hand_tracker.handedness
            )
        )

        stable_gesture = self.get_stable_gesture(
            gesture
        )

        if stable_gesture is None:

            return self.last_gesture

        if stable_gesture != self.last_gesture:

            print(
                f"[GESTURE DETECTED] {stable_gesture}"
            )

            servo_angles = (
                self.hand_mapping.calculate_angles(
                    finger_states
                )
            )

            self.servo_controller.move_hand(
                servo_angles
            )

            self.last_gesture = stable_gesture

        return stable_gesture

    # ======================================
    # DISPLAY INFORMATION
    # ======================================

    def display_information(
        self,
        frame,
        gesture,
        finger_states
    ):

        cv2.putText(
            frame,
            "VJaYa Robotics",
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 180),
            2
        )

        cv2.putText(
            frame,
            f"Gesture: {gesture}",
            (20, 75),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 0),
            2
        )

        y_position = 115

        for finger, is_open in finger_states.items():

            status = "OPEN" if is_open else "CLOSED"

            color = (
                (0, 255, 0)
                if is_open
                else (0, 0, 255)
            )

            cv2.putText(
                frame,
                f"{finger.upper()}: {status}",
                (20, y_position),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                color,
                2
            )

            y_position += 30

        cv2.putText(
            frame,
            "Press Q to exit",
            (20, frame.shape[0] - 20),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )

        return frame

    # ======================================
    # MAIN APPLICATION LOOP
    # ======================================

    def run(self):

        if not self.initialize():

            return

        print("\n[SYSTEM] Gesture recognition started.")
        print("[SYSTEM] Show your hand to the camera.")
        print("[SYSTEM] Press Q to exit.\n")

        try:

            while self.running:

                frame = self.camera.get_frame()

                if frame is None:

                    print("[WARNING] Camera frame unavailable.")

                    time.sleep(0.05)

                    continue

                if config.MIRROR_CAMERA:

                    frame = cv2.flip(frame, 1)

                processed_frame, landmarks = (
                    self.hand_tracker.process_frame(frame)
                )

                gesture = self.process_gesture(
                    landmarks
                )

                finger_states = (
                    self.gesture_recognizer.get_finger_states()
                )

                processed_frame = self.display_information(
                    processed_frame,
                    gesture,
                    finger_states
                )

                if config.SHOW_CAMERA_WINDOW:

                    cv2.imshow(
                        config.WINDOW_TITLE,
                        processed_frame
                    )

                    key = cv2.waitKey(1) & 0xFF

                    if key == ord(config.EXIT_KEY):

                        break

        except KeyboardInterrupt:

            print("\n[SYSTEM] Keyboard interruption.")

        except Exception as error:

            print("[SYSTEM ERROR]", error)

        finally:

            self.shutdown()

    # ======================================
    # SHUTDOWN
    # ======================================

    def shutdown(self):

        print("\n[SYSTEM] Shutting down...")

        self.running = False

        self.camera.release()

        self.hand_tracker.close()

        self.servo_controller.release()

        cv2.destroyAllWindows()

        print("[SYSTEM] Application stopped safely.")


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":

    application = GestureControlledRoboticHand()

    application.run()
