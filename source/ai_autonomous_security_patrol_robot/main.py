
import time
import signal
import logging

import config

from perception.camera import Camera
from perception.human_detection import HumanDetector
from perception.lidar import LidarMonitor

from security.event_logger import EventLogger
from security.alert_manager import AlertManager
from security.intrusion_detection import IntrusionDetector

from navigation.route_planner import RoutePlanner
from navigation.obstacle_avoidance import ObstacleAvoidance
from navigation.patrol_manager import PatrolManager

from ros2.robot_controller import RobotController
from ros2.sensor_bridge import SensorBridge

from dashboard.monitoring import MonitoringDashboard


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

logger = logging.getLogger(__name__)

running = True


def stop_application(signum=None, frame=None):
    global running
    running = False
    logger.info("Shutdown requested.")


def main():

    global running

    signal.signal(signal.SIGINT, stop_application)
    signal.signal(signal.SIGTERM, stop_application)

    logger.info("Starting %s", config.APP_NAME)

    camera = Camera()
    detector = HumanDetector()

    lidar = LidarMonitor()

    event_logger = EventLogger()
    alerts = AlertManager(event_logger)

    intrusion = IntrusionDetector(
        config.RESTRICTED_ZONES,
        event_logger,
        alerts
    )

    route_planner = RoutePlanner(
        config.PATROL_WAYPOINTS
    )

    obstacle_avoidance = ObstacleAvoidance(
        config.OBSTACLE_STOP_DISTANCE
    )

    controller = RobotController()

    sensor_bridge = SensorBridge(
        lidar,
        controller
    )

    patrol = PatrolManager(
        route_planner,
        obstacle_avoidance,
        controller
    )

    dashboard = MonitoringDashboard(
        event_logger,
        camera,
        lidar
    )

    camera.start()

    if config.ROS2_ENABLED:
        sensor_bridge.start()

    dashboard.start()

    logger.info("Security patrol system is running.")

    try:

        while running:

            frame = camera.get_frame()

            if frame is not None:

                detections = detector.detect(frame)

                for detection in detections:

                    logger.info(
                        "Human detected: %s",
                        detection
                    )

                    intrusion.process_detection(
                        detection,
                        frame
                    )

                dashboard.update_detections(detections)

            scan = lidar.get_scan()

            obstacle_avoidance.update_scan(scan)

            if not obstacle_avoidance.is_blocked():

                patrol.update()

            else:

                controller.stop()

                logger.warning(
                    "Obstacle detected. Robot stopped."
                )

            time.sleep(0.1)

    except Exception:

        logger.exception("Application error.")

    finally:

        logger.info("Stopping security patrol system.")

        controller.stop()
        patrol.stop()

        camera.stop()
        sensor_bridge.stop()
        dashboard.stop()

        logger.info("System shutdown complete.")


if __name__ == "__main__":
    main()
