
import sqlite3
import json

from config import DATABASE_PATH


class DatabaseManager:

    def __init__(self):
        self.database_path = str(DATABASE_PATH)
        self.create_tables()

    def get_connection(self):
        connection = sqlite3.connect(
            self.database_path,
            timeout=10
        )
        connection.row_factory = sqlite3.Row
        return connection

    def create_tables(self):
        with self.get_connection() as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS readings (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    ph REAL,
                    turbidity REAL,
                    temperature REAL,
                    latitude REAL,
                    longitude REAL,
                    gps_valid INTEGER,
                    alerts TEXT
                )
            """)

            connection.execute("""
                CREATE INDEX IF NOT EXISTS
                idx_readings_timestamp
                ON readings(timestamp)
            """)

    def insert_reading(self, data):
        with self.get_connection() as connection:
            connection.execute("""
                INSERT INTO readings (
                    timestamp,
                    ph,
                    turbidity,
                    temperature,
                    latitude,
                    longitude,
                    gps_valid,
                    alerts
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                data.get("timestamp"),
                data.get("ph"),
                data.get("turbidity"),
                data.get("temperature"),
                data.get("latitude"),
                data.get("longitude"),
                int(bool(data.get("gps_valid"))),
                json.dumps(data.get("alerts", []))
            ))

    def get_latest(self):
        with self.get_connection() as connection:
            row = connection.execute("""
                SELECT * FROM readings
                ORDER BY id DESC LIMIT 1
            """).fetchone()

            if row is None:
                return None

            return self._format_row(row)

    def get_history(self, limit=100):
        with self.get_connection() as connection:
            rows = connection.execute("""
                SELECT * FROM readings
                ORDER BY id DESC
                LIMIT ?
            """, (limit,)).fetchall()

            return [
                self._format_row(row)
                for row in rows
            ]

    def _format_row(self, row):
        data = dict(row)

        try:
            data["alerts"] = json.loads(data["alerts"] or "[]")
        except (TypeError, json.JSONDecodeError):
            data["alerts"] = []

        data["gps_valid"] = bool(data["gps_valid"])

        return data
