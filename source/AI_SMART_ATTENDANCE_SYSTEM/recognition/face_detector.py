import cv2


class FaceDetector:

    def __init__(self):

        cascade_path = (
            cv2.data.haarcascades
            + "haarcascade_frontalface_default.xml"
        )

        self.classifier = cv2.CascadeClassifier(
            cascade_path
        )

        if self.classifier.empty():
            raise RuntimeError(
                "Could not load Haar Cascade classifier."
            )

    def prepare_frame(self, frame):

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        gray = cv2.equalizeHist(gray)

        return gray

    def detect(self, gray):

        faces = self.classifier.detectMultiScale(
            gray,
            scaleFactor=1.2,
            minNeighbors=5,
            minSize=(60, 60)
        )

        return faces

    def crop_face(self, gray, coordinates):

        x, y, w, h = coordinates

        face = gray[y:y + h, x:x + w]

        face = cv2.resize(
            face,
            (200, 200)
        )

        return face