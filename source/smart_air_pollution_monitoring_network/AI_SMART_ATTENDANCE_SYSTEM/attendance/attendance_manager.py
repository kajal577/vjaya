import logging
import threading
import time

from config import ATTENDANCE_COOLDOWN

logger = logging.getLogger(__name__)


class AttendanceManager:

    def __init__(self, database):

        self.database = database

        self.last_marked = {}

        self.lock = threading.Lock()

    def mark_attendance(self, person_name):

        current_time = time.monotonic()

        with self.lock:

            last_time = self.last_marked.get(
                person_name,
                0
            )

            if current_time - last_time < ATTENDANCE_COOLDOWN:
                return False

            marked = self.database.mark_attendance(
                person_name
            )

            self.last_marked[person_name] = current_time

            if marked:

                logger.info(
                    "Attendance marked: %s",
                    person_name
                )

            return marked