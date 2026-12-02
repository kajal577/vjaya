
import cv2
import config


class CameraHandler:

    def __init__(self):

        self.camera = None
        self.picamera = None
        self.backend = config.CAMERA_BACKEND

        self.running = False

    def initialize(self):

        print("[CAMERA] Initializing camera...")

        try:

            if self.backend == "picamera2":

                from picamera2 import Picamera2

                self.picamera = Picamera2()

                camera_config = self.picamera.create_video_configuration(
                    main={
                        "size": (
                            config.CAMERA_WIDTH,
                            config.CAMERA_HEIGHT
                        ),
                        "format": "RGB888"
                    }
                )

                self.picamera.configure(camera_config)
                self.picamera.start()

                self.backend = "picamera2"

            else:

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

                self.camera.set(
                    cv2.CAP_PROP_FPS,
                    config.CAMERA_FPS
                )

                if not self.camera.isOpened():
                    raise RuntimeError(
                        "Unable to open USB camera"
                    )

                self.backend = "opencv"

            self.running = True

            print("[CAMERA] Camera initialized successfully.")

            return True

        except Exception as error:

            print("[CAMERA ERROR]", error)

            self.release()

            return False

    def get_frame(self):

        if not self.running:
            return None

        try:

            if self.backend == "picamera2":

                frame = self.picamera.capture_array()

                # Convert RGB to BGR for OpenCV display.
                frame = cv2.cvtColor(
                    frame,
                    cv2.COLOR_RGB2BGR
                )

                return frame

            success, frame = self.camera.read()

            if not success:
                return None

            return frame

        except Exception as error:

            print("[CAMERA ERROR]", error)

            return None

    def release(self):

        self.running = False

        if self.camera is not None:

            self.camera.release()
            self.camera = None

        if self.picamera is not None:

            try:
                self.picamera.stop()
                self.picamera.close()

            except Exception:
                pass

            self.picamera = None

        print("[CAMERA] Camera released.")
