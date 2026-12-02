
import cv2
from . import config


class WildlifeCamera:

    def __init__(self):
        self.camera = None
        self.picamera = None

    def start(self):

        if config.CAMERA_TYPE == "picamera2":

            try:
                from picamera2 import Picamera2

                self.picamera = Picamera2()

                camera_config = self.picamera.create_video_configuration(
                    main={
                        "size": (
                            config.FRAME_WIDTH,
                            config.FRAME_HEIGHT
                        ),
                        "format": "RGB888"
                    }
                )

                self.picamera.configure(camera_config)
                self.picamera.start()

                print("[CAMERA] Raspberry Pi Camera started.")

                return

            except Exception as exc:

                raise RuntimeError(
                    "Could not start Picamera2. Check camera installation."
                ) from exc

        self.camera = cv2.VideoCapture(
            config.USB_CAMERA_INDEX
        )

        self.camera.set(
            cv2.CAP_PROP_FRAME_WIDTH,
            config.FRAME_WIDTH
        )

        self.camera.set(
            cv2.CAP_PROP_FRAME_HEIGHT,
            config.FRAME_HEIGHT
        )

        if not self.camera.isOpened():
            raise RuntimeError("Could not open USB camera.")

    def read(self):

        if self.picamera is not None:

            frame = self.picamera.capture_array()

            return cv2.cvtColor(
                frame,
                cv2.COLOR_RGB2BGR
            )

        if self.camera is None:
            raise RuntimeError("Camera has not been started.")

        success, frame = self.camera.read()

        if not success:
            return None

        return frame

    def stop(self):

        if self.picamera is not None:

            self.picamera.stop()
            self.picamera = None

        if self.camera is not None:

            self.camera.release()
            self.camera = None
