
import cv2

from config import (
    CAMERA_WIDTH,
    CAMERA_HEIGHT,
    CAMERA_INDEX,
    CAMERA_SOURCE
)


class CameraModule:

    def __init__(self):

        self.camera = None
        self.picamera = None

        self.initialized = False

    # ======================================
    # INITIALIZE CAMERA
    # ======================================

    def initialize(self):

        try:

            if CAMERA_SOURCE == "picamera2":

                from picamera2 import Picamera2

                self.picamera = Picamera2()

                camera_config = (
                    self.picamera.create_video_configuration(
                        main={
                            "size": (
                                CAMERA_WIDTH,
                                CAMERA_HEIGHT
                            ),
                            "format": "RGB888"
                        }
                    )
                )

                self.picamera.configure(camera_config)

                self.picamera.start()

                self.initialized = True

                print("[CAMERA] Picamera2 initialized")

                return True

            else:

                self.camera = cv2.VideoCapture(
                    CAMERA_INDEX
                )

                self.camera.set(
                    cv2.CAP_PROP_FRAME_WIDTH,
                    CAMERA_WIDTH
                )

                self.camera.set(
                    cv2.CAP_PROP_FRAME_HEIGHT,
                    CAMERA_HEIGHT
                )

                if not self.camera.isOpened():

                    raise RuntimeError(
                        "Unable to open USB camera"
                    )

                self.initialized = True

                print("[CAMERA] USB camera initialized")

                return True

        except Exception as error:

            print("[CAMERA ERROR]", error)

            self.initialized = False

            return False

    # ======================================
    # CAPTURE FRAME
    # ======================================

    def get_frame(self):

        if not self.initialized:
            return None

        try:

            if self.picamera:

                frame = self.picamera.capture_array()

                frame = cv2.cvtColor(
                    frame,
                    cv2.COLOR_RGB2BGR
                )

                return frame

            if self.camera:

                success, frame = self.camera.read()

                if success:
                    return frame

            return None

        except Exception as error:

            print("[CAMERA ERROR]", error)

            return None

    # ======================================
    # RELEASE CAMERA
    # ======================================

    def release(self):

        try:

            if self.picamera:

                self.picamera.stop()
                self.picamera.close()

                self.picamera = None

            if self.camera:

                self.camera.release()

                self.camera = None

            self.initialized = False

            print("[CAMERA] Released")

        except Exception as error:

            print("[CAMERA ERROR]", error)
