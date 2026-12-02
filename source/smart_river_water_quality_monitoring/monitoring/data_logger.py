
from datetime import datetime
from pathlib import Path
import csv

from config import REPORT_DIR


class DataLogger:

    def __init__(self, database):
        self.database = database

    def save(self, readings):
        self.database.insert_reading(readings)

    def export_csv(self):
        filename = (
            "water_quality_"
            + datetime.now().strftime("%Y%m%d_%H%M%S")
            + ".csv"
        )

        filepath = REPORT_DIR / filename

        rows = self.database.get_history(limit=10000)

        fields = [
            "id",
            "timestamp",
            "ph",
            "turbidity",
            "temperature",
            "latitude",
            "longitude",
            "gps_valid",
            "alerts"
        ]

        with open(filepath, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

        return filepath
