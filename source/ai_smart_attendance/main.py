import logging
import threading
import time
import signal
import sys

from config import (
    HOST,
    PORT,
    CAMERA_WIDTH,
    CAMERA_HEIGHT,
    RECOGNITION_INTERVAL,
    DASHBOARD_PASSWORD
)

from camera.camera_module import CameraModule
from recognition.face_detector import FaceDetector
from recognition.face_recognizer import FaceRecognizer
from recognition.trainer import FaceTrainer

from attendance.database import AttendanceDatabase
from attendance.attendance_manager import AttendanceManager

from web.app import create_app


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

logger = logging.getLogger(__name__)


class SmartAttendanceSystem:

    def __init__(self):

        if not DASHBOARD_PASSWORD or DASHBOARD_PASSWORD == "change_this_password":
            raise RuntimeError(
                "Set a strong DASHBOARD_PASSWORD in your .env file."
            )

        self.camera = CameraModule(
            width=CAMERA_WIDTH,
            height=CAMERA_HEIGHT
        )

        self.detector = FaceDetector()

        self.recognizer = FaceRecognizer()

        self.trainer = FaceTrainer()

        self.database = AttendanceDatabase()

        self.attendance_manager = AttendanceManager(
            self.database
        )

        self.running = False

        self.frame_lock = threading.Lock()

        self.latest_frame = None

        self.latest_faces = []

        self.status = "Starting"

        self.camera_thread = None

    def initialize(self):

        self.database.initialize()

        if not self.recognizer.load_model():
            logger.warning(
                "No trained model found. Register users first."
            )

        self.camera.start()

        self.running = True

        self.status = "Camera running"

        self.camera_thread = threading.Thread(
            target=self.camera_loop,
            daemon=True
        )

        self.camera_thread.start()

        logger.info("Camera initialized successfully.")

    def camera_loop(self):

        last_recognition = 0

        while self.running:

            try:

                frame = self.camera.read()

                if frame is None:
                    time.sleep(0.05)
                    continue

                faces = []

                current_time = time.monotonic()

                if current_time - last_recognition >= RECOGNITION_INTERVAL:

                    gray = self.detector.prepare_frame(frame)

                    detected_faces = self.detector.detect(gray)

                    for x, y, w, h in detected_faces:

                        face = gray[y:y + h, x:x + w]

                        if face.size == 0:
                            continue

                        name, confidence = self.recognizer.predict(face)

                        recognized = (
                            name is not None
                            and confidence <= self.recognizer.threshold
                        )

                        if recognized:

                            self.attendance_manager.mark_attendance(
                                name
                            )

                        faces.append({
                            "box": (x, y, w, h),
                            "name": name if recognized else "Unknown",
                            "confidence": round(confidence, 2)
                        })

                    last_recognition = current_time

                with self.frame_lock:

                    self.latest_frame = frame.copy()

                    self.latest_faces = faces

            except Exception as error:

                logger.exception(
                    "Camera processing error: %s", error
                )

                self.status = "Camera processing error"

                time.sleep(1)

    def get_frame(self):

        with self.frame_lock:

            if self.latest_frame is None:
                return None

            frame = self.latest_frame.copy()

            faces = list(self.latest_faces)

        import cv2

        for face in faces:

            x, y, w, h = face["box"]

            name = face["name"]

            color = (
                (0, 200, 0)
                if name != "Unknown"
                else (0, 0, 255)
            )

            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                color,
                2
            )

            cv2.putText(
                frame,
                name,
                (x, max(20, y - 10)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                color,
                2
            )

        return frame

    def enroll_person(self, name):

        if not name or not name.strip():
            return False, "Name is required."

        return self.trainer.register_person(
            name.strip(),
            self.camera,
            self.detector,
            self.recognizer
        )

    def stop(self):

        self.running = False

        self.status = "Stopped"

        if self.camera_thread:
            self.camera_thread.join(timeout=3)

        self.camera.stop()

        logger.info("Attendance system stopped.")


def main():

    system = SmartAttendanceSystem()

    try:

        system.initialize()

        app = create_app(system)

        logger.info(
            "Dashboard running at http://localhost:%s",
            PORT
        )

        app.run(
            host=HOST,
            port=PORT,
            debug=False,
            threaded=True,
            use_reloader=False
        )

    except KeyboardInterrupt:

        logger.info("Shutdown requested.")

    finally:

        system.stop()


if __name__ == "__main__":
    main()