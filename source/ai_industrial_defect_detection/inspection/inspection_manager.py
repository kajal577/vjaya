
import logging
from datetime import datetime

from camera.image_capture import ImageCapture
from inspection.quality_control import QualityControl


class InspectionManager:

    def __init__(
        self,
        detector,
        database,
        report_generator
    ):

        self.detector = detector
        self.database = database
        self.report_generator = report_generator

        self.image_capture = ImageCapture()

        self.quality_control = QualityControl()

        self.latest_frame = None

    def inspect(self, frame):

        try:

            timestamp = datetime.now().isoformat(
                timespec="seconds"
            )

            detections = self.detector.detect(frame)

            quality_result = self.quality_control.evaluate(
                detections
            )

            annotated_frame = self.detector.draw_detections(
                frame,
                detections
            )

            status = quality_result["status"]

            if status == "FAIL":

                image_path = (
                    self.image_capture.save_defective_image(
                        annotated_frame
                    )
                )

            else:

                image_path = (
                    self.image_capture.save_normal_image(
                        annotated_frame
                    )
                )

            inspection_data = {

                "timestamp": timestamp,

                "status": status,

                "defect_count": quality_result["defect_count"],

                "defect_types": quality_result["defect_types"],

                "detections": detections,

                "image_path": image_path,

                "detection_mode": self.detector.active_mode

            }

            inspection_id = self.database.save_inspection(
                inspection_data
            )

            inspection_data["inspection_id"] = inspection_id

            self.latest_frame = annotated_frame

            logging.info(
                "Inspection completed: %s",
                inspection_data
            )

            return inspection_data

        except Exception:

            logging.exception("Inspection failed.")

            return None

    def get_latest_frame(self):

        return self.latest_frame

    def get_statistics(self):

        return self.database.get_statistics()
