
class DefectClassifier:

    DEFECT_LABELS = {
        "scratch": "Scratch",
        "scratches": "Scratch",
        "crack": "Crack",
        "cracks": "Crack",
        "dent": "Dent",
        "dents": "Dent",
        "hole": "Hole",
        "holes": "Hole",
        "corrosion": "Corrosion",
        "rust": "Corrosion",
        "stain": "Surface Stain",
        "stains": "Surface Stain",
        "deformation": "Deformation",
        "defect": "Unknown Defect"
    }

    def classify(self, label):

        normalized = str(label).lower().strip()

        return self.DEFECT_LABELS.get(
            normalized,
            "Unknown Defect"
        )

    def is_defect(self, label):

        normalized = str(label).lower().strip()

        return normalized in self.DEFECT_LABELS

    def classify_detections(self, detections):

        classified = []

        for detection in detections:

            item = detection.copy()

            item["class_name"] = self.classify(
                item.get("label", "defect")
            )

            classified.append(item)

        return classified
