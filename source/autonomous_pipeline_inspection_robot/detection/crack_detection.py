
import cv2

from config import (
    CRACK_MIN_AREA,
    CRACK_MAX_AREA,
    CANNY_THRESHOLD_1,
    CANNY_THRESHOLD_2,
    DETECTION_CONFIDENCE
)

from detection.image_processing import ImageProcessing


class CrackDetection:

    def __init__(self):

        self.detected_cracks = []

        self.total_detections = 0

    # ======================================
    # DETECT CRACK-LIKE FEATURES
    # ======================================

    def detect_cracks(self, image):

        self.detected_cracks = []

        if image is None:
            return []

        processed = ImageProcessing.process_image(
            image
        )

        if processed is None:
            return []

        enhanced = processed["enhanced"]

        edges = cv2.Canny(
            enhanced,
            CANNY_THRESHOLD_1,
            CANNY_THRESHOLD_2
        )

        kernel = cv2.getStructuringElement(
            cv2.MORPH_RECT,
            (3, 3)
        )

        edges = cv2.morphologyEx(
            edges,
            cv2.MORPH_CLOSE,
            kernel
        )

        contours, _ = cv2.findContours(
            edges,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        for contour in contours:

            area = cv2.contourArea(contour)

            if area < CRACK_MIN_AREA:
                continue

            if area > CRACK_MAX_AREA:
                continue

            x, y, width, height = cv2.boundingRect(
                contour
            )

            perimeter = cv2.arcLength(
                contour,
                True
            )

            if perimeter <= 0:
                continue

            # Approximate shape complexity.
            rectangular_area = width * height

            if rectangular_area == 0:
                continue

            fill_ratio = area / rectangular_area

            aspect_ratio = max(
                width,
                height
            ) / max(
                min(width, height),
                1
            )

            # Candidate ranking, not a calibrated
            # probability of a real crack.
            shape_score = min(
                aspect_ratio / 5.0,
                1.0
            )

            thinness_score = 1.0 - min(
                fill_ratio,
                1.0
            )

            score = (
                0.65 * shape_score
                + 0.35 * thinness_score
            )

            if score < DETECTION_CONFIDENCE:
                continue

            detection = {
                "x": int(x),
                "y": int(y),
                "width": int(width),
                "height": int(height),
                "area": float(area),
                "score": round(float(score), 3),
                "type": "crack_like_feature"
            }

            self.detected_cracks.append(
                detection
            )

        self.total_detections += len(
            self.detected_cracks
        )

        return self.detected_cracks

    # ======================================
    # DRAW DETECTION RESULTS
    # ======================================

    def draw_detections(
        self,
        image,
        detections=None
    ):

        if image is None:
            return None

        if detections is None:
            detections = self.detected_cracks

        output = image.copy()

        for detection in detections:

            x = detection["x"]
            y = detection["y"]

            width = detection["width"]
            height = detection["height"]

            cv2.rectangle(
                output,
                (x, y),
                (x + width, y + height),
                (0, 0, 255),
                2
            )

            cv2.putText(
                output,
                "Possible crack-like feature",
                (x, max(y - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0, 0, 255),
                2
            )

        return output

    # ======================================
    # GET DETECTIONS
    # ======================================

    def get_detections(self):

        return self.detected_cracks

    # ======================================
    # GET DETECTION COUNT
    # ======================================

    def get_detection_count(self):

        return self.total_detections
