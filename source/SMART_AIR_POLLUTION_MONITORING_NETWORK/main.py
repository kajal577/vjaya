
import logging
import signal
import threading
import time

from config import SENSOR_INTERVAL
from sensors.pm25_sensor import PM25Sensor
from sensors.co2_sensor import CO2Sensor
from sensors.gps_module import GPSModule
from monitoring.air_quality import AirQualityMonitor
from monitoring.pollution_alerts import PollutionAlertManager
from database.database_manager import DatabaseManager
from dashboard.app import create_app

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

logger = logging.getLogger(__name__)

class AirPollutionNetwork:

    def __init__(self):
        self.running = False

        self.pm25 = PM25Sensor()
        self.co2 = CO2Sensor()
        self.gps = GPSModule()

        self.monitor = AirQualityMonitor()
        self.alerts = PollutionAlertManager()
        self.database = DatabaseManager()

        self.latest_data = {
            "pm25": None,
            "pm10": None,
            "co2": None,
            "latitude": None,
            "longitude": None,
            "quality": "Waiting for readings",
            "alerts": []
        }

        self.lock = threading.Lock()

    def initialize(self):
        logger.info("Initializing air pollution monitoring network...")

        self.database.initialize()

        self.pm25.connect()
        self.co2.connect()
        self.gps.connect()

        self.running = True

        logger.info("Initialization completed.")

    def collect_data(self):

        while self.running:

            try:
                pm_data = self.pm25.read_data()
                co2_value = self.co2.read_data()
                gps_data = self.gps.read_data()

                pm25_value = pm_data.get("pm25")
                pm10_value = pm_data.get("pm10")

                result = self.monitor.analyze(
                    pm25=pm25_value,
                    co2=co2_value
                )

                latitude = gps_data.get("latitude")
                longitude = gps_data.get("longitude")

                alerts = self.alerts.check(
                    pm25=pm25_value,
                    co2=co2_value
                )

                record = {
                    "pm25": pm25_value,
                    "pm10": pm10_value,
                    "co2": co2_value,
                    "latitude": latitude,
                    "longitude": longitude,
                    "quality": result["quality"],
                    "aqi": result["aqi"],
                    "alerts": alerts
                }

                self.database.save_reading(record)

                with self.lock:
                    self.latest_data = record

                logger.info(
                    "PM2.5: %s | PM10: %s | CO2: %s | Quality: %s",
                    pm25_value,
                    pm10_value,
                    co2_value,
                    result["quality"]
                )

            except Exception:
                logger.exception("Sensor collection error")

            time.sleep(SENSOR_INTERVAL)

    def get_latest_data(self):

        with self.lock:
            return self.latest_data.copy()

    def shutdown(self, signum=None, frame=None):

        logger.info("Shutting down monitoring network...")

        self.running = False

        self.pm25.close()
        self.co2.close()
        self.gps.close()

    def run(self):

        self.initialize()

        collection_thread = threading.Thread(
            target=self.collect_data,
            daemon=True
        )

        collection_thread.start()

        app = create_app(self)

        try:
            app.run(
                host="0.0.0.0",
                port=5000,
                debug=False,
                use_reloader=False
            )
        finally:
            self.shutdown()
            collection_thread.join(timeout=3)


if __name__ == "__main__":

    network = AirPollutionNetwork()

    signal.signal(signal.SIGINT, network.shutdown)
    signal.signal(signal.SIGTERM, network.shutdown)

    network.run()
