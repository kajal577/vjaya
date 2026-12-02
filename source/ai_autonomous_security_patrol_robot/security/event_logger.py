
import json
import logging
from datetime import datetime
from pathlib import Path

import config

logger = logging.getLogger(__name__)


class EventLogger:

    def __init__(self):

        self.event_file = (
            config.EVENT_DIR / "security_events.json"
        )

        self.patrol_file = (
            config.PATROL_LOG_DIR / "patrol_history.json"
        )

    def _write(self, file_path, event):

        file_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        try:

            if file_path.exists():

                with open(file_path, "r", encoding="utf-8") as file:
                    data = json.load(file)

            else:
                data = []

            data.append(event)

            with open(file_path, "w", encoding="utf-8") as file:

                json.dump(
                    data,
                    file,
                    indent=4
                )

        except (OSError, json.JSONDecodeError):

            logger.exception("Unable to save event.")

    def log_event(self, event_type, description, details=None):

        event = {
            "timestamp": datetime.now().isoformat(),
            "type": event_type,
            "description": description,
            "details": details or {}
        }

        self._write(self.event_file, event)

        logger.info(
            "Security event: %s",
            description
        )

        return event

    def log_patrol(self, description, details=None):

        event = {
            "timestamp": datetime.now().isoformat(),
            "description": description,
            "details": details or {}
        }

        self._write(self.patrol_file, event)

        return event

    def get_events(self):

        if not self.event_file.exists():
            return []

        try:

            with open(self.event_file, "r", encoding="utf-8") as file:
                return json.load(file)

        except (OSError, json.JSONDecodeError):

            return []
