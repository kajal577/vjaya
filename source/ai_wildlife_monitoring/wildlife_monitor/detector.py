
from ultralytics import YOLO
from . import config


class WildlifeDetector:

    def __init__(self):

        print(f"[AI] Loading model: {config.MODEL_PATH}")

        self.model = YOLO(config.MODEL_PATH)

    def detect(self, frame):

        results = self.model.predict(
            source=frame,
            imgsz=config.INFERENCE_SIZE,
            conf=config.CONFIDENCE,
            verbose=False
        )

        result = results[0]

        detections = []

        if result.boxes is None:
            return detections, frame

        annotated = result.plot()

        for box in result.boxes:

            class_id = int(box.cls[0].item())

            name = self.model.names[class_id]

            if name not in config.ANIMAL_CLASSES:
                continue

            confidence = float(
                box.conf[0].item()
            )

            x1, y1, x2, y2 = [
                int(v) for v in box.xyxy[0].tolist()
            ]

            detections.append({
                "species": name,
                "confidence": confidence,
                "box": (x1, y1, x2, y2)
            })

        return detections, annotated
