
from config import MAX_ALLOWED_DEFECTS


class QualityControl:

    def __init__(self, max_allowed_defects=None):

        self.max_allowed_defects = (
            MAX_ALLOWED_DEFECTS
            if max_allowed_defects is None
            else max_allowed_defects
        )

    def evaluate(self, detections):

        defect_count = len(detections)

        if defect_count <= self.max_allowed_defects:

            status = "PASS"

        else:

            status = "FAIL"

        defect_types = {}

        for detection in detections:

            name = detection.get(
                "class_name",
                "Unknown Defect"
            )

            defect_types[name] = (
                defect_types.get(name, 0) + 1
            )

        return {

            "status": status,

            "defect_count": defect_count,

            "defect_types": defect_types,

            "max_allowed_defects": self.max_allowed_defects

        }
