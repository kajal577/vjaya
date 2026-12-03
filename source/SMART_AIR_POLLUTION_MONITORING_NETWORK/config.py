
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

# Application settings
APP_NAME = "Smart Air Pollution Monitoring Network"
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", "5000"))

# Sensor serial configurations
PM25_PORT = os.getenv("PM25_PORT", "/dev/serial0")
PM25_BAUDRATE = int(os.getenv("PM25_BAUDRATE", "9600"))

CO2_PORT = os.getenv("CO2_PORT", "/dev/ttyUSB0")
CO2_BAUDRATE = int(os.getenv("CO2_BAUDRATE", "9600"))

GPS_PORT = os.getenv("GPS_PORT", "/dev/ttyACM0")
GPS_BAUDRATE = int(os.getenv("GPS_BAUDRATE", "9600"))

# Sensor reading interval
SENSOR_INTERVAL = int(os.getenv("SENSOR_INTERVAL", "10"))

# Database
DATABASE_DIR = BASE_DIR / "storage" / "pollution_data"
DATABASE_PATH = DATABASE_DIR / "pollution.db"

# Reports
REPORT_DIR = BASE_DIR / "storage" / "reports"

# GPS fallback location (no location fix available)
DEFAULT_LATITUDE = float(os.getenv("DEFAULT_LATITUDE", "0"))
DEFAULT_LONGITUDE = float(os.getenv("DEFAULT_LONGITUDE", "0"))

# Alert thresholds
PM25_WARNING = float(os.getenv("PM25_WARNING", "35.0"))
PM25_DANGER = float(os.getenv("PM25_DANGER", "55.0"))

CO2_WARNING = int(os.getenv("CO2_WARNING", "1000"))
CO2_DANGER = int(os.getenv("CO2_DANGER", "2000"))

# Create required directories
DATABASE_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)
