
import csv
import json

from datetime import datetime, date

from config import REPORTS_DIR, ensure_directories


class ReportGenerator:

    def __init__(self, database):

        self.database = database

        ensure_directories()

    def generate_json_report(self):

        inspections = self.database.get_all_inspections()

        statistics = self.database.get_statistics()

        report = {

            "generated_at": datetime.now().isoformat(),

            "statistics": statistics,

            "inspections": inspections

        }

        filename = datetime.now().strftime(
            "inspection_report_%Y%m%d_%H%M%S.json"
        )

        path = REPORTS_DIR / filename

        with open(path, "w", encoding="utf-8") as file:

            json.dump(
                report,
                file,
                indent=4
            )

        return str(path)

    def generate_csv_report(self):

        inspections = self.database.get_all_inspections()

        filename = datetime.now().strftime(
            "inspection_report_%Y%m%d_%H%M%S.csv"
        )

        path = REPORTS_DIR / filename

        fields = [

            "id",
            "timestamp",
            "status",
            "defect_count",
            "defect_types",
            "image_path",
            "detection_mode"

        ]

        with open(
            path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=fields
            )

            writer.writeheader()

            for inspection in inspections:

                row = inspection.copy()

                row["defect_types"] = json.dumps(
                    row["defect_types"]
                )

                row.pop("detections", None)

                writer.writerow({
                    field: row.get(field, "")
                    for field in fields
                })

        return str(path)

    def generate_daily_report(self):

        today = date.today().isoformat()

        inspections = self.database.get_all_inspections()

        daily_inspections = [

            item for item in inspections

            if item["timestamp"].startswith(today)

        ]

        statistics = {

            "total_inspections": len(daily_inspections),

            "passed": sum(
                item["status"] == "PASS"
                for item in daily_inspections
            ),

            "failed": sum(
                item["status"] == "FAIL"
                for item in daily_inspections
            ),

            "total_defects": sum(
                item["defect_count"]
                for item in daily_inspections
            )

        }

        report = {

            "date": today,

            "generated_at": datetime.now().isoformat(),

            "statistics": statistics,

            "inspections": daily_inspections

        }

        filename = datetime.now().strftime(
            "daily_report_%Y%m%d_%H%M%S.json"
        )

        path = REPORTS_DIR / filename

        with open(path, "w", encoding="utf-8") as file:

            json.dump(
                report,
                file,
                indent=4
            )

        return str(path)
