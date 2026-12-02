
import cv2
import time
import uuid
import threading

from datetime import datetime

from config import (
    CAPTURE_DIR,
    AUTO_CAPTURE,
    CAPTURE_INTERVAL,
    SAVE_DETECTION_IMAGES
)

from detection.crack_detection import CrackDetection


class InspectionManager:

    def __init__(self, camera):

        self.camera = camera

        self.detector = CrackDetection()

        self.inspection_active = False

        self.inspection_id = None

        self.start_time = None

        self.last_capture_time = 0

        self.total_images = 0

        self.total_detections = 0

        self.history = []

        self.lock = threading.Lock()

    # ======================================
    # START INSPECTION
    # ======================================

    def start_inspection(self):

        with self.lock:

            if self.inspection_active:
                return False

            self.inspection_id = (
                "INS-" + uuid.uuid4().hex[:8].upper()
            )

            self.inspection_active = True

            self.start_time = time.time()

            self.last_capture_time = 0

            self.total_images = 0

            self.total_detections = 0

            self.history = []

        print(
            "[INSPECTION] Started:",
            self.inspection_id
        )

        return True

    # ======================================
    # PROCESS INSPECTION FRAME
    # ======================================

    def process_frame(self):

        if not self.inspection_active:
            return None

        frame = self.camera.get_frame()

        if frame is None:
            return None

        detections = self.detector.detect_cracks(
            frame
        )

        annotated = self.detector.draw_detections(
            frame,
            detections
        )

        current_time = time.time()

        should_capture = (
            AUTO_CAPTURE
            and current_time - self.last_capture_time
            >= CAPTURE_INTERVAL
        )

        if should_capture:

            self.capture_frame(
                frame,
                detections
            )

            self.last_capture_time = current_time

        return {
            "frame": annotated,
            "detections": detections
        }

    # ======================================
    # CAPTURE IMAGE
    # ======================================

    def capture_frame(
        self,
        frame,
        detections=None
    ):

        if frame is None:
            return None

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S_%f"
        )

        filename = (
            f"{self.inspection_id}_{timestamp}.jpg"
        )

        image_path = CAPTURE_DIR / filename

        image_to_save = frame

        if SAVE_DETECTION_IMAGES:

            image_to_save = self.detector.draw_detections(
                frame,
                detections
            )

        success = cv2.imwrite(
            str(image_path),
            image_to_save
        )

        if not success:
            return None

        record = {
            "filename": filename,
            "path": str(image_path),
            "timestamp": datetime.now().isoformat(),
            "detection_count": len(detections or []),
            "detections": detections or []
        }

        with self.lock:

            self.history.append(record)

            self.total_images += 1

            self.total_detections += len(
                detections or []
            )

        print("[INSPECTION] Image saved:", filename)

        return record

    # ======================================
    # STOP INSPECTION
    # ======================================

    def stop_inspection(self):

        with self.lock:

            if not self.inspection_active:
                return None

            self.inspection_active = False

            duration = round(
                time.time() - self.start_time,
                2
            )

            result = {
                "inspection_id": self.inspection_id,
                "start_time": datetime.fromtimestamp(
                    self.start_time
                ).isoformat(),
                "end_time": datetime.now().isoformat(),
                "duration_seconds": duration,
                "total_images": self.total_images,
                "total_detections": self.total_detections,
                "history": list(self.history)
            }

        print("[INSPECTION] Completed")

        return result

    # ======================================
    # GET INSPECTION STATUS
    # ======================================

    def get_status(self):

        with self.lock:

            return {
                "active": self.inspection_active,
                "inspection_id": self.inspection_id,
                "total_images": self.total_images,
                "total_detections": self.total_detections,
                "history": list(self.history)
            }

    # ======================================
    # GET INSPECTION HISTORY
    # ======================================

    def get_history(self):

        with self.lock:

            return list(self.history)
