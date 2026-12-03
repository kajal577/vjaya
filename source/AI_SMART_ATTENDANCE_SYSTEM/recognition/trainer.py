import json
import re
import time
import logging
import cv2

from pathlib import Path

from config import (
    DATASET_DIR,
    MODEL_PATH,
    LABELS_PATH,
    FACE_SAMPLES
)

logger = logging.getLogger(__name__)


class FaceTrainer:

    def __init__(self):

        if not hasattr(cv2, "face"):
            raise RuntimeError(
                "OpenCV contrib face module is required."
            )

    @staticmethod
    def safe_name(name):

        cleaned = re.sub(
            r"[^a-zA-Z0-9_-]",
            "_",
            name.strip()
        )

        if not cleaned:
            raise ValueError("Invalid name.")

        return cleaned[:60]

    def register_person(
        self,
        name,
        camera,
        detector,
        recognizer
    ):

        safe = self.safe_name(name)

        person_dir = DATASET_DIR / safe

        if person_dir.exists():
            return False, "This person is already registered."

        person_dir.mkdir(
            parents=True,
            exist_ok=False
        )

        saved = 0

        started = time.monotonic()

        logger.info("Starting enrollment for %s", safe)

        try:

            while saved < FACE_SAMPLES:

                if time.monotonic() - started > 180:
                    raise TimeoutError(
                        "Face registration timed out."
                    )

                frame = camera.read()

                if frame is None:
                    time.sleep(0.1)
                    continue

                gray = detector.prepare_frame(frame)

                faces = detector.detect(gray)

                if len(faces) == 1:

                    face = detector.crop_face(
                        gray,
                        faces[0]
                    )

                    image_path = (
                        person_dir / f"{saved + 1:03d}.jpg"
                    )

                    if not cv2.imwrite(
                        str(image_path),
                        face
                    ):
                        raise RuntimeError(
                            "Could not save face sample."
                        )

                    saved += 1

                    logger.info(
                        "Captured sample %s/%s",
                        saved,
                        FACE_SAMPLES
                    )

                time.sleep(0.15)

            success = self.train(recognizer)

            if not success:
                raise RuntimeError("Model training failed.")

            return True, (
                f"{name} registered successfully "
                f"with {saved} samples."
            )

        except Exception as error:

            logger.exception("Registration failed.")

            import shutil

            shutil.rmtree(
                person_dir,
                ignore_errors=True
            )

            return False, str(error)

    def train(self, recognizer=None):

        images = []
        labels = []

        label_names = {}

        person_folders = sorted(
            path for path in DATASET_DIR.iterdir()
            if path.is_dir()
        )

        if not person_folders:
            return False

        for label, person_dir in enumerate(person_folders):

            label_names[str(label)] = person_dir.name

            for image_path in sorted(
                person_dir.glob("*.jpg")
            ):

                image = cv2.imread(
                    str(image_path),
                    cv2.IMREAD_GRAYSCALE
                )

                if image is None:
                    continue

                image = cv2.resize(
                    image,
                    (200, 200)
                )

                images.append(image)

                labels.append(label)

        if not images:
            return False

        model = cv2.face.LBPHFaceRecognizer_create()

        model.train(
            images,
            __import__("numpy").array(labels)
        )

        model.write(str(MODEL_PATH))

        with open(
            LABELS_PATH,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                label_names,
                file,
                indent=4
            )

        if recognizer:
            recognizer.reload()

        logger.info(
            "Model trained with %s face samples.",
            len(images)
        )

        return True