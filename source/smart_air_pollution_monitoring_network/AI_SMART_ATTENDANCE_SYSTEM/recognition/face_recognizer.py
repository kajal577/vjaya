import json
import logging
import cv2

from config import (
    MODEL_PATH,
    LABELS_PATH,
    FACE_CONFIDENCE_THRESHOLD
)

logger = logging.getLogger(__name__)


class FaceRecognizer:

    def __init__(self):

        if not hasattr(cv2, "face"):
            raise RuntimeError(
                "OpenCV face module is missing. "
                "Install an OpenCV contrib build."
            )

        self.model = cv2.face.LBPHFaceRecognizer_create()

        self.labels = {}

        self.threshold = FACE_CONFIDENCE_THRESHOLD

        self.loaded = False

    def load_model(self):

        if not MODEL_PATH.exists() or not LABELS_PATH.exists():
            return False

        try:

            self.model.read(str(MODEL_PATH))

            with open(
                LABELS_PATH,
                "r",
                encoding="utf-8"
            ) as file:

                self.labels = json.load(file)

            self.loaded = True

            logger.info("Face recognition model loaded.")

            return True

        except Exception:

            logger.exception("Model loading failed.")

            self.loaded = False

            return False

    def predict(self, face):

        if not self.loaded:
            return None, 999.0

        face = cv2.resize(
            face,
            (200, 200)
        )

        label, confidence = self.model.predict(face)

        name = self.labels.get(str(label))

        return name, float(confidence)

    def set_model(self, model, labels):

        self.model = model

        self.labels = labels

        self.loaded = True

    def reload(self):

        self.loaded = False

        return self.load_model()