
import cv2
import logging

logger = logging.getLogger(__name__)


class HumanDetector:

    def __init__(self):

        self.detector = cv2.HOGDescriptor()

        self.detector.setSVMDetector(
            cv2.HOGDescriptor_getDefaultPeopleDetector()
        )

        self.confidence_threshold = 0.5

    def detect(self, frame):

        if frame is None:
            return []

        try:

            boxes, weights = self.detector.detectMultiScale(
                frame,
                winStride=(8, 8),
                padding=(8, 8),
                scale=1.05
            )

            detections = []

            for box, weight in zip(boxes, weights):

                confidence = float(weight)

                if confidence < self.confidence_threshold:
                    continue

                x, y, width, height = map(int, box)

                detection = {
                    "label": "person",
                    "confidence": confidence,
                    "bbox": [x, y, width, height],
                    "center": [
                        x + width // 2,
                        y + height // 2
                    ]
                }

                detections.append(detection)

                cv2.rectangle(
                    frame,
                    (x, y),
                    (x + width, y + height),
                    (0, 255, 0),
                    2
                )

                cv2.putText(
                    frame,
                    f"Person {confidence:.2f}",
                    (x, max(20, y - 10)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )

            return detections

        except cv2.error:

            logger.exception("Human detection failed.")
            return []
