
import cv2
import time

from camera.camera_module import CameraModule


class VideoStream:

    def __init__(self):

        self.camera = CameraModule()

        self.running = False

    # ======================================
    # START STREAM
    # ======================================

    def start(self):

        if self.running:
            return True

        success = self.camera.initialize()

        self.running = success

        return success

    # ======================================
    # GET VIDEO FRAME
    # ======================================

    def get_frame(self):

        if not self.running:
            return None

        return self.camera.get_frame()

    # ======================================
    # GENERATE MJPEG STREAM
    # ======================================

    def generate_frames(self):

        while self.running:

            frame = self.get_frame()

            if frame is None:

                time.sleep(0.1)

                continue

            success, buffer = cv2.imencode(
                ".jpg",
                frame,
                [cv2.IMWRITE_JPEG_QUALITY, 80]
            )

            if not success:
                continue

            yield (
                b"--frame\r\n"
                b"Content-Type: image/jpeg\r\n\r\n"
                + buffer.tobytes()
                + b"\r\n"
            )

    # ======================================
    # STOP STREAM
    # ======================================

    def stop(self):

        self.running = False

        self.camera.release()
