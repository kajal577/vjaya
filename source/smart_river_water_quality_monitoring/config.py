
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

# Application
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", "5000"))
DEBUG = os.getenv("DEBUG", "False").lower() == "true"

# Hardware mode: mock or real
HARDWARE_MODE = os.getenv("HARDWARE_MODE", "mock").lower()

# Monitoring
SAMPLE_INTERVAL = int(os.getenv("SAMPLE_INTERVAL", "5"))

# ADS1115
ADS_ADDRESS = int(os.getenv("ADS_ADDRESS", "0x48"), 16)
PH_CHANNEL = int(os.getenv("PH_CHANNEL", "0"))
TURBIDITY_CHANNEL = int(os.getenv("TURBIDITY_CHANNEL", "1"))
ADS_GAIN = int(os.getenv("ADS_GAIN", "1"))

# pH calibration
PH_VOLTAGE_7 = float(os.getenv("PH_VOLTAGE_7", "2.50"))
PH_VOLTAGE_4 = float(os.getenv("PH_VOLTAGE_4", "3.00"))
PH_VOLTAGE_10 = float(os.getenv("PH_VOLTAGE_10", "2.00"))

# Turbidity calibration
TURBIDITY_SLOPE = float(os.getenv("TURBIDITY_SLOPE", "1000"))
TURBIDITY_OFFSET = float(os.getenv("TURBIDITY_OFFSET", "0"))
TURBIDITY_REFERENCE_VOLTAGE = float(
    os.getenv("TURBIDITY_REFERENCE_VOLTAGE", "4.2")
)

# Temperature
W1_SENSOR_ID = os.getenv("W1_SENSOR_ID", "")

# GPS
GPS_PORT = os.getenv("GPS_PORT", "/dev/serial0")
GPS_BAUDRATE = int(os.getenv("GPS_BAUDRATE", "9600"))

# Pollution alert thresholds
PH_MIN = float(os.getenv("PH_MIN", "6.5"))
PH_MAX = float(os.getenv("PH_MAX", "8.5"))
TURBIDITY_MAX = float(os.getenv("TURBIDITY_MAX", "5.0"))
TEMPERATURE_MAX = float(os.getenv("TEMPERATURE_MAX", "35.0"))

# Database and storage
STORAGE_DIR = BASE_DIR / "storage"
REPORT_DIR = STORAGE_DIR / "reports"
LOG_DIR = STORAGE_DIR / "logs"
DATABASE_PATH = STORAGE_DIR / "water_quality.db"

for directory in (STORAGE_DIR, REPORT_DIR, LOG_DIR):
    directory.mkdir(parents=True, exist_ok=True)
