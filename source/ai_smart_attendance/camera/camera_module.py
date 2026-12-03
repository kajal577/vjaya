import logging
import threading
import time

from config import CAMERA_INDEX

logger = logging.getLogger(__name__)


class CameraModule:

    def __init__(self, width=640, height=480):

        self.width = width
        self.height = height

        self.camera = None
        self.picamera = False

        self.lock = threading.Lock()

    def start(self):

        try:
            from picamera2 import Picamera2

            self.camera = Picamera2()

            camera_config = self.camera.create_video_configuration(
                main={
                    "size": (self.width, self.height),
                    "format": "RGB888"
                }
            )

            self.camera.configure(camera_config)
            self.camera.start()

            self.picamera = True

            time.sleep(2)

            logger.info("Raspberry Pi Camera started.")

        except ImportError:
            logger.error(
                "Picamera2 is not installed. Install it using apt."
            )
            raise

        except Exception:
            logger.exception("Could not start Raspberry Pi camera.")
            raise

    def read(self):

        if not self.camera:
            return None

        with self.lock:

            if self.picamera:
                frame = self.camera.capture_array()

                import cv2

                return cv2.cvtColor(
                    frame,
                    cv2.COLOR_RGB2BGR
                )

        return None

    def stop(self):

        if self.camera:

            try:
                self.camera.stop()
                self.camera.close()

            except Exception:
                logger.exception("Camera shutdown error.")

            self.camera = None

            logger.info("Camera stopped.")