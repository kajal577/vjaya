
import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

APP_NAME = "AI Industrial Defect Detection"

# Camera settings
CAMERA_SOURCE = os.getenv("CAMERA_SOURCE", "picamera")
CAMERA_WIDTH = int(os.getenv("CAMERA_WIDTH", "1280"))
CAMERA_HEIGHT = int(os.getenv("CAMERA_HEIGHT", "720"))
CAMERA_FPS = int(os.getenv("CAMERA_FPS", "30"))

# Detection settings
DETECTION_MODE = os.getenv("DETECTION_MODE", "auto")

MODEL_PATH = Path(
    os.getenv(
        "MODEL_PATH",
        str(BASE_DIR / "models" / "defect_detection.hef")
    )
)

CONFIDENCE_THRESHOLD = float(
    os.getenv("CONFIDENCE_THRESHOLD", "0.50")
)

# Inspection settings
INSPECTION_INTERVAL = float(
    os.getenv("INSPECTION_INTERVAL", "1.0")
)

# OpenCV fallback settings
MIN_DEFECT_AREA = int(
    os.getenv("MIN_DEFECT_AREA", "100")
)

MAX_DEFECT_AREA = int(
    os.getenv("MAX_DEFECT_AREA", "50000")
)

# Quality control
MAX_ALLOWED_DEFECTS = int(
    os.getenv("MAX_ALLOWED_DEFECTS", "0")
)

# Application settings
DISPLAY_WINDOW = (
    os.getenv("DISPLAY_WINDOW", "true").lower() == "true"
)

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# Directories
CAPTURED_IMAGES_DIR = BASE_DIR / "captured_images"
RESULTS_DIR = BASE_DIR / "results"

DATABASE_PATH = RESULTS_DIR / "inspections.db"

DEFECT_IMAGES_DIR = CAPTURED_IMAGES_DIR / "defective"
NORMAL_IMAGES_DIR = CAPTURED_IMAGES_DIR / "normal"

REPORTS_DIR = RESULTS_DIR / "reports"


def ensure_directories():

    directories = [
        CAPTURED_IMAGES_DIR,
        RESULTS_DIR,
        DEFECT_IMAGES_DIR,
        NORMAL_IMAGES_DIR,
        REPORTS_DIR
    ]

    for directory in directories:
        directory.mkdir(
            parents=True,
            exist_ok=True
        )
