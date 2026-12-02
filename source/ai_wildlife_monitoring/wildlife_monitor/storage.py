
import csv
from datetime import datetime
import cv2
from . import config


class WildlifeStorage:

    def __init__(self):

        config.SAVE_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        if not config.LOG_FILE.exists():

            with open(
                config.LOG_FILE,
                "w",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.writer(file)

                writer.writerow([
                    "timestamp",
                    "species",
                    "confidence",
                    "latitude",
                    "longitude",
                    "image_path"
                ])

    def save_detection(
        self,
        frame,
        species,
        confidence,
        location
    ):

        timestamp = datetime.now().astimezone()

        filename = (
            timestamp.strftime("%Y%m%d_%H%M%S_%f")
            + f"_{species}.jpg"
        )

        path = config.SAVE_DIR / filename

        success = cv2.imwrite(
            str(path),
            frame
        )

        if not success:

            raise RuntimeError(
                f"Could not save image: {path}"
            )

        lat = location["latitude"] if location else ""
        lon = location["longitude"] if location else ""

        with open(
            config.LOG_FILE,
            "a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                timestamp.isoformat(),
                species,
                f"{confidence:.4f}",
                lat,
                lon,
                str(path)
            ])

        return path
