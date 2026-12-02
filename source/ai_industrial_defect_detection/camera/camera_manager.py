
import logging
import cv2

from config import (
    CAMERA_WIDTH,
    CAMERA_HEIGHT,
    CAMERA_FPS
)


class CameraManager:

    def __init__(self, source="picamera"):

        self.source = source
        self.camera = None
        self.camera_type = None
        self.running = False

    def start(self):

        if self.source.lower() == "picamera":

            try:
                from picamera2 import Picamera2

                self.camera = Picamera2()

                camera_config = self.camera.create_video_configuration(
                    main={
                        "size": (
                            CAMERA_WIDTH,
                            CAMERA_HEIGHT
                        ),
                        "format": "RGB888"
                    }
                )

                self.camera.configure(camera_config)

                self.camera.start()

                self.camera_type = "picamera"

                logging.info("Raspberry Pi Camera initialized.")

            except Exception as error:

                self.camera = None

                raise RuntimeError(
                    f"Could not initialize Raspberry Pi Camera: {error}"
                ) from error

        else:

            try:

                index = int(self.source)

                self.camera = cv2.VideoCapture(index)

                self.camera.set(
                    cv2.CAP_PROP_FRAME_WIDTH,
                    CAMERA_WIDTH
                )

                self.camera.set(
                    cv2.CAP_PROP_FRAME_HEIGHT,
                    CAMERA_HEIGHT
                )

                self.camera.set(
                    cv2.CAP_PROP_FPS,
                    CAMERA_FPS
                )

                if not self.camera.isOpened():
                    raise RuntimeError("Unable to open USB camera.")

                self.camera_type = "opencv"

                logging.info("USB camera initialized.")

            except ValueError as error:

                raise ValueError(
                    "Camera source must be 'picamera' or a numeric index."
                ) from error

        self.running = True

    def read(self):

        if not self.running:
            return None

        if self.camera_type == "picamera":

            try:

                frame = self.camera.capture_array()

                if frame is None:
                    return None

                # Picamera2 RGB888 frames are converted to BGR
                frame = cv2.cvtColor(
                    frame,
                    cv2.COLOR_RGB2BGR
                )

                return frame

            except Exception:
                logging.exception("Picamera capture failed.")
                return None

        elif self.camera_type == "opencv":

            success, frame = self.camera.read()

            if success:
                return frame

        return None

    def save_frame(self, frame, path=None):

        from datetime import datetime
        from config import CAPTURED_IMAGES_DIR

        if path is None:

            filename = datetime.now().strftime(
                "capture_%Y%m%d_%H%M%S_%f.jpg"
            )

            path = CAPTURED_IMAGES_DIR / filename

        path = str(path)

        success = cv2.imwrite(path, frame)

        if not success:
            raise RuntimeError("Unable to save captured image.")

        return path

    def stop(self):

        if self.camera is not None:

            try:

                if self.camera_type == "picamera":
                    self.camera.stop()
                    self.camera.close()

                elif self.camera_type == "opencv":
                    self.camera.release()

            except Exception:
                logging.exception("Camera shutdown error.")

        self.camera = None
        self.running = False

        logging.info("Camera stopped.")
