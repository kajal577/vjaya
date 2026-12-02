
import cv2
import logging
import threading

import config

logger = logging.getLogger(__name__)


class Camera:

    def __init__(self):

        self.camera = None
        self.frame = None
        self.running = False
        self.thread = None

        self.lock = threading.Lock()

    def start(self):

        self.camera = cv2.VideoCapture(
            config.CAMERA_INDEX
        )

        self.camera.set(
            cv2.CAP_PROP_FRAME_WIDTH,
            config.CAMERA_WIDTH
        )

        self.camera.set(
            cv2.CAP_PROP_FRAME_HEIGHT,
            config.CAMERA_HEIGHT
        )

        if not self.camera.isOpened():

            raise RuntimeError(
                "Unable to open camera."
            )

        self.running = True

        self.thread = threading.Thread(
            target=self._capture_loop,
            daemon=True
        )

        self.thread.start()

        logger.info("Camera started.")

    def _capture_loop(self):

        while self.running:

            success, frame = self.camera.read()

            if success:

                with self.lock:
                    self.frame = frame

    def get_frame(self):

        with self.lock:

            if self.frame is None:
                return None

            return self.frame.copy()

    def stop(self):

        self.running = False

        if self.thread:
            self.thread.join(timeout=2)

        if self.camera:
            self.camera.release()

        logger.info("Camera stopped.")
