
import os
from pathlib import Path

# ==========================================
# PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

STORAGE_DIR = BASE_DIR / "storage"

CAPTURE_DIR = STORAGE_DIR / "captured_images"

REPORT_DIR = STORAGE_DIR / "inspection_reports"

CAPTURE_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================
# HARDWARE CONFIGURATION
# ==========================================

HARDWARE_ENABLED = os.getenv(
    "HARDWARE_ENABLED", "true"
).lower() == "true"

GPIO_MODE = "BCM"


# ==========================================
# MOTOR DRIVER - L298N
# ==========================================

# Left motor
LEFT_MOTOR_FORWARD = 17
LEFT_MOTOR_BACKWARD = 27

# Right motor
RIGHT_MOTOR_FORWARD = 22
RIGHT_MOTOR_BACKWARD = 23

# Speed configuration
DEFAULT_SPEED = 0.45

MAX_SPEED = 1.0

MIN_SPEED = 0.0


# ==========================================
# ULTRASONIC SENSOR - HC-SR04
# ==========================================

ULTRASONIC_TRIGGER_PIN = 5
ULTRASONIC_ECHO_PIN = 6

OBSTACLE_DISTANCE_CM = 20.0

SENSOR_MAX_DISTANCE_M = 2.0

SENSOR_SAMPLE_INTERVAL = 0.25


# ==========================================
# CAMERA CONFIGURATION
# ==========================================

CAMERA_WIDTH = 1280
CAMERA_HEIGHT = 720

CAMERA_FPS = 20

CAMERA_INDEX = 0

CAMERA_SOURCE = os.getenv(
    "CAMERA_SOURCE", "picamera2"
).lower()


# ==========================================
# IMAGE DETECTION
# ==========================================

CRACK_MIN_AREA = 20

CRACK_MAX_AREA = 10000

CANNY_THRESHOLD_1 = 50

CANNY_THRESHOLD_2 = 150

DETECTION_CONFIDENCE = 0.35


# ==========================================
# AUTONOMOUS NAVIGATION
# ==========================================

AUTO_SPEED = 0.35

NAVIGATION_INTERVAL = 0.2

MAX_INSPECTION_TIME = 600

STOP_ON_OBSTACLE = True


# ==========================================
# INSPECTION SETTINGS
# ==========================================

AUTO_CAPTURE = True

CAPTURE_INTERVAL = 5

SAVE_DETECTION_IMAGES = True


# ==========================================
# API CONFIGURATION
# ==========================================

API_HOST = "0.0.0.0"

API_PORT = 8000

API_TITLE = "Autonomous Pipeline Inspection Robot"

API_VERSION = "1.0.0"
