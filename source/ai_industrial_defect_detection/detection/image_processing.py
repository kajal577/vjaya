
import cv2
import numpy as np


class ImageProcessor:

    def __init__(self, target_size=(640, 640)):

        self.target_size = target_size

    def resize_image(self, image):

        width, height = self.target_size

        return cv2.resize(
            image,
            (width, height),
            interpolation=cv2.INTER_AREA
        )

    def normalize_image(self, image):

        return image.astype(np.float32) / 255.0

    def enhance_image(self, image):

        lab = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2LAB
        )

        l_channel, a_channel, b_channel = cv2.split(lab)

        clahe = cv2.createCLAHE(
            clipLimit=2.0,
            tileGridSize=(8, 8)
        )

        enhanced = clahe.apply(l_channel)

        merged = cv2.merge(
            [enhanced, a_channel, b_channel]
        )

        return cv2.cvtColor(
            merged,
            cv2.COLOR_LAB2BGR
        )

    def remove_noise(self, image):

        return cv2.GaussianBlur(
            image,
            (5, 5),
            0
        )

    def prepare_for_detection(self, image):

        enhanced = self.enhance_image(image)

        denoised = self.remove_noise(enhanced)

        return denoised

    def prepare_for_model(self, image):

        resized = self.resize_image(image)

        rgb = cv2.cvtColor(
            resized,
            cv2.COLOR_BGR2RGB
        )

        return rgb.astype(np.uint8)

    def detect_edges(self, image):

        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY
        )

        return cv2.Canny(
            gray,
            50,
            150
        )
