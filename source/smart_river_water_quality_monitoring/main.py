
import time
import logging
import threading

from config import (
    HOST,
    PORT,
    DEBUG,
    SAMPLE_INTERVAL,
    HARDWARE_MODE,
    LOG_DIR
)

from sensors.ph_sensor import PHSensor
from sensors.turbidity_sensor import TurbiditySensor
from sensors.temperature_sensor import TemperatureSensor
from sensors.gps_module import GPSModule

from monitoring.water_quality import WaterQualityMonitor
from monitoring.pollution_detection import PollutionDetector
from monitoring.data_logger import DataLogger

from database.database_manager import DatabaseManager
from dashboard.app import create_app


def setup_logging():
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=str(LOG_DIR / "system.log"),
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    logging.getLogger().addHandler(logging.StreamHandler())


def sensor_worker():
    ph_sensor = PHSensor()
    turbidity_sensor = TurbiditySensor()
    temperature_sensor = TemperatureSensor()
    gps_module = GPSModule()

    monitor = WaterQualityMonitor()
    detector = PollutionDetector()
    database = DatabaseManager()
    logger = DataLogger(database)

    logging.info("Water quality monitoring started")

    while True:
        try:
            ph = ph_sensor.read()
            turbidity = turbidity_sensor.read()
            temperature = temperature_sensor.read()
            gps = gps_module.read()

            readings = monitor.process_readings(
                ph=ph,
                turbidity=turbidity,
                temperature=temperature,
                gps=gps
            )

            alerts = detector.detect(readings)
            readings["alerts"] = alerts

            logger.save(readings)

            logging.info(
                "pH=%s | Turbidity=%s NTU | Temperature=%s C | Alerts=%s",
                readings["ph"],
                readings["turbidity"],
                readings["temperature"],
                len(alerts)
            )

        except Exception:
            logging.exception("Sensor monitoring error")

        time.sleep(SAMPLE_INTERVAL)


def main():
    setup_logging()

    logging.info("SMART RIVER WATER QUALITY MONITORING")
    logging.info("Hardware mode: %s", HARDWARE_MODE)

    app = create_app()

    worker = threading.Thread(
        target=sensor_worker,
        daemon=True
    )
    worker.start()

    logging.info("Dashboard: http://%s:%s", HOST, PORT)

    app.run(
        host=HOST,
        port=PORT,
        debug=DEBUG,
        use_reloader=False,
        threaded=True
    )


if __name__ == "__main__":
    main()
