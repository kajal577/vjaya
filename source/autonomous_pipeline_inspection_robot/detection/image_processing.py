
import cv2

import numpy as np


class ImageProcessing:

    # ======================================
    # CONVERT TO GRAYSCALE
    # ======================================

    @staticmethod
    def to_grayscale(image):

        if image is None:
            return None

        return cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY
        )

    # ======================================
    # REMOVE IMAGE NOISE
    # ======================================

    @staticmethod
    def remove_noise(image):

        return cv2.GaussianBlur(
            image,
            (5, 5),
            0
        )

    # ======================================
    # IMPROVE CONTRAST
    # ======================================

    @staticmethod
    def improve_contrast(image):

        clahe = cv2.createCLAHE(
            clipLimit=2.0,
            tileGridSize=(8, 8)
        )

        return clahe.apply(image)

    # ======================================
    # EDGE DETECTION
    # ======================================

    @staticmethod
    def detect_edges(image):

        return cv2.Canny(
            image,
            50,
            150
        )

    # ======================================
    # IMAGE PROCESSING PIPELINE
    # ======================================

    @classmethod
    def process_image(cls, image):

        gray = cls.to_grayscale(image)

        if gray is None:
            return None

        denoised = cls.remove_noise(gray)

        enhanced = cls.improve_contrast(
            denoised
        )

        edges = cls.detect_edges(
            enhanced
        )

        return {
            "grayscale": gray,
            "denoised": denoised,
            "enhanced": enhanced,
            "edges": edges
        }
