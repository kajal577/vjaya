
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

# Application
APP_NAME = "AI Autonomous Security Patrol Robot"
APP_VERSION = "1.0.0"

# Camera
CAMERA_INDEX = int(os.getenv("CAMERA_INDEX", "0"))
CAMERA_WIDTH = int(os.getenv("CAMERA_WIDTH", "1280"))
CAMERA_HEIGHT = int(os.getenv("CAMERA_HEIGHT", "720"))

# Detection
DETECTION_CONFIDENCE = float(
    os.getenv("DETECTION_CONFIDENCE", "0.5")
)

# LiDAR
LIDAR_MIN_DISTANCE = float(
    os.getenv("LIDAR_MIN_DISTANCE", "0.35")
)

LIDAR_MAX_DISTANCE = float(
    os.getenv("LIDAR_MAX_DISTANCE", "8.0")
)

# Robot
LINEAR_SPEED = float(os.getenv("LINEAR_SPEED", "0.15"))
ANGULAR_SPEED = float(os.getenv("ANGULAR_SPEED", "0.35"))

# Safety
OBSTACLE_STOP_DISTANCE = float(
    os.getenv("OBSTACLE_STOP_DISTANCE", "0.45")
)

# Patrol waypoints (x, y, yaw), in map coordinates
PATROL_WAYPOINTS = [
    (0.0, 0.0, 0.0),
    (2.0, 0.0, 1.57),
    (2.0, 2.0, 3.14),
    (0.0, 2.0, -1.57),
]

# Restricted zones in map coordinates:
# Each zone: (minimum_x, minimum_y, maximum_x, maximum_y)
RESTRICTED_ZONES = [
    (3.0, 3.0, 5.0, 5.0),
]

# Storage
STORAGE_DIR = BASE_DIR / "storage"

CAPTURE_DIR = STORAGE_DIR / "captured_images"
EVENT_DIR = STORAGE_DIR / "security_events"
PATROL_LOG_DIR = STORAGE_DIR / "patrol_logs"

for directory in (CAPTURE_DIR, EVENT_DIR, PATROL_LOG_DIR):
    directory.mkdir(parents=True, exist_ok=True)

# Dashboard
DASHBOARD_HOST = os.getenv("DASHBOARD_HOST", "127.0.0.1")
DASHBOARD_PORT = int(os.getenv("DASHBOARD_PORT", "8080"))

# ROS 2
ROS2_ENABLED = os.getenv("ROS2_ENABLED", "true").lower() == "true"
ROS2_CMD_VEL_TOPIC = os.getenv("ROS2_CMD_VEL_TOPIC", "/cmd_vel")
ROS2_SCAN_TOPIC = os.getenv("ROS2_SCAN_TOPIC", "/scan")
ROS2_ODOM_TOPIC = os.getenv("ROS2_ODOM_TOPIC", "/odom")

# Alerts
ALERT_SOUND_ENABLED = False
