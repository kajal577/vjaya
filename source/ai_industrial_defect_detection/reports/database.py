
import sqlite3
import json
import threading

from config import DATABASE_PATH, ensure_directories


class InspectionDatabase:

    def __init__(self):

        ensure_directories()

        self.connection = sqlite3.connect(
            str(DATABASE_PATH),
            check_same_thread=False
        )

        self.connection.row_factory = sqlite3.Row

        self.lock = threading.Lock()

        self.create_tables()

    def create_tables(self):

        query = """

        CREATE TABLE IF NOT EXISTS inspections (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            timestamp TEXT NOT NULL,

            status TEXT NOT NULL,

            defect_count INTEGER NOT NULL,

            defect_types TEXT,

            detections TEXT,

            image_path TEXT,

            detection_mode TEXT

        )

        """

        with self.lock:

            self.connection.execute(query)

            self.connection.commit()

    def save_inspection(self, data):

        query = """

        INSERT INTO inspections (

            timestamp,
            status,
            defect_count,
            defect_types,
            detections,
            image_path,
            detection_mode

        )

        VALUES (?, ?, ?, ?, ?, ?, ?)

        """

        values = (

            data["timestamp"],

            data["status"],

            data["defect_count"],

            json.dumps(data["defect_types"]),

            json.dumps(data["detections"]),

            data["image_path"],

            data["detection_mode"]

        )

        with self.lock:

            cursor = self.connection.execute(
                query,
                values
            )

            self.connection.commit()

            return cursor.lastrowid

    def get_all_inspections(self):

        with self.lock:

            cursor = self.connection.execute(
                "SELECT * FROM inspections ORDER BY id DESC"
            )

            rows = cursor.fetchall()

        results = []

        for row in rows:

            item = dict(row)

            item["defect_types"] = json.loads(
                item["defect_types"] or "{}"
            )

            item["detections"] = json.loads(
                item["detections"] or "[]"
            )

            results.append(item)

        return results

    def get_statistics(self):

        query = """

        SELECT

            COUNT(*) AS total,

            SUM(CASE WHEN status = 'PASS' THEN 1 ELSE 0 END) AS passed,

            SUM(CASE WHEN status = 'FAIL' THEN 1 ELSE 0 END) AS failed,

            SUM(defect_count) AS total_defects

        FROM inspections

        """

        with self.lock:

            row = self.connection.execute(
                query
            ).fetchone()

        return {

            "total_inspections": row["total"] or 0,

            "passed": row["passed"] or 0,

            "failed": row["failed"] or 0,

            "total_defects": row["total_defects"] or 0

        }

    def close(self):

        with self.lock:
            self.connection.close()
