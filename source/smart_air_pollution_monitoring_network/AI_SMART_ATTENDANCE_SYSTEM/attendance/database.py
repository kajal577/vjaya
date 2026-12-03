import sqlite3
import threading

from datetime import datetime

from config import DATABASE_PATH


class AttendanceDatabase:

    def __init__(self):

        self.database_path = str(DATABASE_PATH)

        self.lock = threading.Lock()

    def connect(self):

        connection = sqlite3.connect(
            self.database_path,
            timeout=10
        )

        connection.row_factory = sqlite3.Row

        return connection

    def initialize(self):

        with self.connect() as connection:

            connection.execute("""
                CREATE TABLE IF NOT EXISTS attendance (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    person_name TEXT NOT NULL,
                    attendance_date TEXT NOT NULL,
                    attendance_time TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    UNIQUE(person_name, attendance_date)
                )
            """)

            connection.execute("""
                CREATE INDEX IF NOT EXISTS idx_attendance_date
                ON attendance(attendance_date)
            """)

            connection.commit()

    def mark_attendance(self, person_name):

        now = datetime.now()

        date_value = now.strftime("%Y-%m-%d")

        time_value = now.strftime("%H:%M:%S")

        with self.lock:

            with self.connect() as connection:

                cursor = connection.execute("""
                    INSERT OR IGNORE INTO attendance (
                        person_name,
                        attendance_date,
                        attendance_time,
                        created_at
                    )
                    VALUES (?, ?, ?, ?)
                """, (
                    person_name,
                    date_value,
                    time_value,
                    now.isoformat(timespec="seconds")
                ))

                connection.commit()

                return cursor.rowcount > 0

    def get_today_records(self):

        today = datetime.now().strftime("%Y-%m-%d")

        with self.connect() as connection:

            records = connection.execute("""
                SELECT *
                FROM attendance
                WHERE attendance_date = ?
                ORDER BY attendance_time DESC
            """, (today,)).fetchall()

            return [dict(record) for record in records]

    def get_all_records(self):

        with self.connect() as connection:

            records = connection.execute("""
                SELECT *
                FROM attendance
                ORDER BY attendance_date DESC,
                         attendance_time DESC
            """).fetchall()

            return [dict(record) for record in records]

    def get_statistics(self):

        today = datetime.now().strftime("%Y-%m-%d")

        with self.connect() as connection:

            total = connection.execute("""
                SELECT COUNT(*) FROM attendance
                WHERE attendance_date = ?
            """, (today,)).fetchone()[0]

            people = connection.execute("""
                SELECT COUNT(DISTINCT person_name)
                FROM attendance
            """).fetchone()[0]

            return {
                "today": total,
                "registered_attendance": people
            }