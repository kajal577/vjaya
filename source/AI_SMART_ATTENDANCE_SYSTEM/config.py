import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

PROJECT_NAME = "AI Smart Attendance System"

CAMERA_INDEX = int(os.getenv("CAMERA_INDEX", "0"))
CAMERA_WIDTH = int(os.getenv("CAMERA_WIDTH", "640"))
CAMERA_HEIGHT = int(os.getenv("CAMERA_HEIGHT", "480"))

FACE_SAMPLES = int(os.getenv("FACE_SAMPLES", "30"))

# Lower LBPH distance means a better match.
# Adjust this threshold after testing with your camera.
FACE_CONFIDENCE_THRESHOLD = float(
    os.getenv("FACE_CONFIDENCE_THRESHOLD", "65")
)

ATTENDANCE_COOLDOWN = int(
    os.getenv("ATTENDANCE_COOLDOWN", "60")
)

RECOGNITION_INTERVAL = 0.5

HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", "5000"))

DASHBOARD_USERNAME = os.getenv(
    "DASHBOARD_USERNAME", "admin"
)

DASHBOARD_PASSWORD = os.getenv(
    "DASHBOARD_PASSWORD", ""
)

CAMERA_DIR = BASE_DIR / "camera"
RECOGNITION_DIR = BASE_DIR / "recognition"
ATTENDANCE_DIR = BASE_DIR / "attendance"

DATASET_DIR = BASE_DIR / "dataset" / "faces"
MODEL_DIR = BASE_DIR / "models"
STORAGE_DIR = BASE_DIR / "storage"
REPORT_DIR = BASE_DIR / "reports"

MODEL_PATH = MODEL_DIR / "lbph_model.yml"
LABELS_PATH = MODEL_DIR / "labels.json"

DATABASE_PATH = STORAGE_DIR / "attendance.db"

for directory in [
    DATASET_DIR,
    MODEL_DIR,
    STORAGE_DIR,
    REPORT_DIR
]:
    directory.mkdir(parents=True, exist_ok=True)