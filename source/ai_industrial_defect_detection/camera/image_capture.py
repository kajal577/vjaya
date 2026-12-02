
from datetime import datetime

import cv2

from config import (
    CAPTURED_IMAGES_DIR,
    DEFECT_IMAGES_DIR,
    NORMAL_IMAGES_DIR,
    ensure_directories
)


class ImageCapture:

    def __init__(self):

        ensure_directories()

    def capture_image(self, frame):

        filename = datetime.now().strftime(
            "inspection_%Y%m%d_%H%M%S_%f.jpg"
        )

        path = CAPTURED_IMAGES_DIR / filename

        if not cv2.imwrite(str(path), frame):
            raise RuntimeError("Image capture failed.")

        return str(path)

    def save_defective_image(self, frame):

        filename = datetime.now().strftime(
            "defect_%Y%m%d_%H%M%S_%f.jpg"
        )

        path = DEFECT_IMAGES_DIR / filename

        if not cv2.imwrite(str(path), frame):
            raise RuntimeError("Could not save defective image.")

        return str(path)

    def save_normal_image(self, frame):

        filename = datetime.now().strftime(
            "normal_%Y%m%d_%H%M%S_%f.jpg"
        )

        path = NORMAL_IMAGES_DIR / filename

        if not cv2.imwrite(str(path), frame):
            raise RuntimeError("Could not save normal image.")

        return str(path)
