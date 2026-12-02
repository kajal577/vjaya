
import logging
import cv2

from config import (
    DETECTION_MODE,
    MODEL_PATH,
    CONFIDENCE_THRESHOLD,
    MIN_DEFECT_AREA,
    MAX_DEFECT_AREA
)

from detection.image_processing import ImageProcessor
from detection.defect_classifier import DefectClassifier
from detection.hailo_inference import HailoInference


class DefectDetector:

    def __init__(self, mode="auto"):

        self.requested_mode = (
            DETECTION_MODE if mode == "auto" else mode
        )

        self.active_mode = None

        self.processor = ImageProcessor()

        self.classifier = DefectClassifier()

        self.hailo = None

        if self.requested_mode in ("auto", "hailo"):

            try:

                self.hailo = HailoInference(MODEL_PATH)

                self.hailo.start()

                self.active_mode = "hailo"

            except Exception as error:

                self.hailo = None

                if self.requested_mode == "hailo":

                    raise RuntimeError(
                        f"Hailo initialization failed: {error}"
                    ) from error

                logging.warning(
                    "Hailo unavailable. Using OpenCV screening: %s",
                    error
                )

                self.active_mode = "opencv"

        else:

            self.active_mode = "opencv"

        logging.info(
            "Active detector: %s",
            self.active_mode
        )

    def detect(self, image):

        if self.active_mode == "hailo":

            return self.detect_with_hailo(image)

        return self.detect_with_opencv(image)

    def detect_with_opencv(self, image):

        processed = self.processor.prepare_for_detection(
            image
        )

        gray = cv2.cvtColor(
            processed,
            cv2.COLOR_BGR2GRAY
        )

        # Basic visual anomaly screening.
        # This is NOT a trained defect classifier.
        median = cv2.medianBlur(gray, 5)

        difference = cv2.absdiff(
            gray,
            median
        )

        _, threshold = cv2.threshold(
            difference,
            20,
            255,
            cv2.THRESH_BINARY
        )

        kernel = cv2.getStructuringElement(
            cv2.MORPH_RECT,
            (3, 3)
        )

        threshold = cv2.morphologyEx(
            threshold,
            cv2.MORPH_OPEN,
            kernel
        )

        contours, _ = cv2.findContours(
            threshold,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        detections = []

        for contour in contours:

            area = cv2.contourArea(contour)

            if area < MIN_DEFECT_AREA:
                continue

            if area > MAX_DEFECT_AREA:
                continue

            x, y, width, height = cv2.boundingRect(
                contour
            )

            detections.append({

                "label": "defect",

                "confidence": 0.0,

                "bbox": [
                    int(x),
                    int(y),
                    int(x + width),
                    int(y + height)
                ],

                "area": float(area),

                "method": "opencv_screening"

            })

        return self.classifier.classify_detections(
            detections
        )

    def detect_with_hailo(self, image):

        model_input = self.processor.prepare_for_model(
            image
        )

        outputs = self.hailo.infer(
            model_input
        )

        # A generic HEF output cannot be interpreted
        # without knowing the model architecture.
        # Expected format after model-specific decoding:
        # label, confidence, bbox [x1,y1,x2,y2].

        detections = self.decode_model_output(
            outputs,
            image.shape
        )

        detections = [
            item for item in detections
            if item["confidence"] >= CONFIDENCE_THRESHOLD
        ]

        return self.classifier.classify_detections(
            detections
        )

    def decode_model_output(self, outputs, image_shape):

        raise NotImplementedError(
            "The Hailo model-specific output decoder must be "
            "implemented after selecting the HEF model. "
            "Do not interpret arbitrary HEF tensors as detections."
        )

    def draw_detections(self, image, detections):

        output = image.copy()

        for detection in detections:

            x1, y1, x2, y2 = detection["bbox"]

            label = detection.get(
                "class_name",
                "Unknown Defect"
            )

            confidence = detection.get(
                "confidence",
                0.0
            )

            color = (0, 0, 255)

            cv2.rectangle(
                output,
                (x1, y1),
                (x2, y2),
                color,
                2
            )

            text = f"{label} {confidence:.2f}"

            cv2.putText(
                output,
                text,
                (x1, max(y1 - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                color,
                2
            )

        return output

    def close(self):

        if self.hailo is not None:

            self.hailo.stop()
            self.hailo = None
