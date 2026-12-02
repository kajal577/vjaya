
import os
from pathlib import Path
from dotenv import load_dotenv

PROJECT_DIR = Path(__file__).resolve().parents[1]

load_dotenv(PROJECT_DIR / ".env")

CAMERA_TYPE = os.getenv("CAMERA_TYPE", "picamera2").lower()

USB_CAMERA_INDEX = int(os.getenv("USB_CAMERA_INDEX", "0"))

FRAME_WIDTH = int(os.getenv("FRAME_WIDTH", "1280"))
FRAME_HEIGHT = int(os.getenv("FRAME_HEIGHT", "720"))

MODEL_PATH = os.getenv("MODEL_PATH", "yolov8n.pt")

CONFIDENCE = float(os.getenv("CONFIDENCE", "0.45"))

INFERENCE_SIZE = int(os.getenv("INFERENCE_SIZE", "640"))

DETECTION_COOLDOWN_SECONDS = int(
    os.getenv("DETECTION_COOLDOWN_SECONDS", "60")
)

FRAME_INTERVAL_SECONDS = float(
    os.getenv("FRAME_INTERVAL_SECONDS", "1.0")
)

SAVE_DIR = PROJECT_DIR / os.getenv(
    "SAVE_DIR", "wildlife_captures"
)

LOG_FILE = PROJECT_DIR / os.getenv(
    "LOG_FILE", "wildlife_detections.csv"
)

GPS_ENABLED = os.getenv(
    "GPS_ENABLED", "false"
).lower() == "true"

GPS_PORT = os.getenv(
    "GPS_PORT", "/dev/ttyUSB0"
)

GPS_BAUD = int(os.getenv("GPS_BAUD", "9600"))

TELEGRAM_ENABLED = os.getenv(
    "TELEGRAM_ENABLED", "false"
).lower() == "true"

TELEGRAM_BOT_TOKEN = os.getenv(
    "TELEGRAM_BOT_TOKEN", ""
)

TELEGRAM_CHAT_ID = os.getenv(
    "TELEGRAM_CHAT_ID", ""
)

ANIMAL_CLASSES = {
    "bird",
    "cat",
    "dog",
    "horse",
    "sheep",
    "cow",
    "elephant",
    "bear",
    "zebra",
    "giraffe"
}
