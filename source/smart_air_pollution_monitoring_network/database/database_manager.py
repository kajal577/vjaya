
import sqlite3
import logging
from datetime import datetime, timezone

from config import DATABASE_PATH

logger = logging.getLogger(__name__)


class DatabaseManager:

    def __init__(self):
        self.db_path = DATABASE_PATH

    def initialize(self):

        with sqlite3.connect(self.db_path) as connection:

            connection.execute("""
                CREATE TABLE IF NOT EXISTS pollution_readings (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    pm25 REAL,
                    pm10 REAL,
                    co2 INTEGER,
                    latitude REAL,
                    longitude REAL,
                    aqi INTEGER,
                    quality TEXT
                )
            """)

            connection.execute("""
                CREATE INDEX IF NOT EXISTS idx_reading_timestamp
                ON pollution_readings(timestamp)
            """)

        logger.info("Pollution database initialized.")

    def save_reading(self, data):

        timestamp = datetime.now(
            timezone.utc
        ).isoformat()

        with sqlite3.connect(self.db_path) as connection:

            connection.execute("""
                INSERT INTO pollution_readings (
                    timestamp,
                    pm25,
                    pm10,
                    co2,
                    latitude,
                    longitude,
                    aqi,
                    quality
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                timestamp,
                data.get("pm25"),
                data.get("pm10"),
                data.get("co2"),
                data.get("latitude"),
                data.get("longitude"),
                data.get("aqi"),
                data.get("quality")
            ))

    def get_latest(self, limit=100):

        with sqlite3.connect(self.db_path) as connection:

            connection.row_factory = sqlite3.Row

            rows = connection.execute("""
                SELECT *
                FROM pollution_readings
                ORDER BY id DESC
                LIMIT ?
            """, (limit,)).fetchall()

            return [dict(row) for row in rows]

    def get_statistics(self):

        with sqlite3.connect(self.db_path) as connection:

            row = connection.execute("""
                SELECT
                    COUNT(*) AS total_readings,
                    AVG(pm25) AS average_pm25,
                    AVG(co2) AS average_co2,
                    MAX(aqi) AS maximum_aqi
                FROM pollution_readings
            """).fetchone()

            return {
                "total_readings": row[0],
                "average_pm25": round(row[1], 2) if row[1] is not None else None,
                "average_co2": round(row[2], 2) if row[2] is not None else None,
                "maximum_aqi": row[3]
            }
