
import os

# ==========================================
# PROJECT CONFIGURATION
# ==========================================

PROJECT_NAME = "AI Gesture-Controlled Robotic Hand"

# ==========================================
# CAMERA CONFIGURATION
# ==========================================

CAMERA_BACKEND = os.getenv("CAMERA_BACKEND", "picamera2").lower()

CAMERA_INDEX = int(os.getenv("CAMERA_INDEX", "0"))

CAMERA_WIDTH = 640
CAMERA_HEIGHT = 480
CAMERA_FPS = 30

# ==========================================
# MEDIAPIPE CONFIGURATION
# ==========================================

MAX_HANDS = 1
DETECTION_CONFIDENCE = 0.65
TRACKING_CONFIDENCE = 0.65

DRAW_LANDMARKS = True

# ==========================================
# PCA9685 CONFIGURATION
# ==========================================

I2C_ADDRESS = 0x40

PWM_FREQUENCY = 50

# ==========================================
# SERVO CONFIGURATION
# ==========================================

SERVO_CHANNELS = {
    "thumb": 0,
    "index": 1,
    "middle": 2,
    "ring": 3,
    "pinky": 4
}

# Servo angle limits.
# Adjust these values according to your hand mechanism.

SERVO_LIMITS = {
    "thumb": (10, 160),
    "index": (10, 160),
    "middle": (10, 160),
    "ring": (10, 160),
    "pinky": (10, 160)
}

# Servo positions for open and closed fingers.

OPEN_ANGLES = {
    "thumb": 150,
    "index": 150,
    "middle": 150,
    "ring": 150,
    "pinky": 150
}

CLOSED_ANGLES = {
    "thumb": 20,
    "index": 20,
    "middle": 20,
    "ring": 20,
    "pinky": 20
}

# ==========================================
# SERVO MOVEMENT
# ==========================================

SERVO_SPEED_DELAY = 0.015

SERVO_SMOOTHING = 0.35

# ==========================================
# VISION CONFIGURATION
# ==========================================

MIRROR_CAMERA = True

SHOW_CAMERA_WINDOW = True

# ==========================================
# GESTURE CONFIGURATION
# ==========================================

GESTURE_STABILITY_FRAMES = 3

# ==========================================
# APPLICATION CONFIGURATION
# ==========================================

WINDOW_TITLE = "VJaYa Robotics - AI Robotic Hand"

EXIT_KEY = "q"
