
import threading
import logging

logger = logging.getLogger(__name__)


class SensorBridge:

    def __init__(self, lidar_monitor, robot_controller):

        self.lidar_monitor = lidar_monitor
        self.robot_controller = robot_controller

        self.node = None
        self.executor = None
        self.thread = None

        self.running = False
        self.ros_initialized = False

    def start(self):

        try:

            import rclpy

            from rclpy.executors import SingleThreadedExecutor

            from sensor_msgs.msg import LaserScan
            from nav_msgs.msg import Odometry

            if not rclpy.ok():

                rclpy.init()
                self.ros_initialized = True

            self.node = rclpy.create_node(
                "security_patrol_bridge"
            )

            self.robot_controller.attach_node(self.node)

            self.node.create_subscription(
                LaserScan,
                "/scan",
                self._scan_callback,
                10
            )

            self.node.create_subscription(
                Odometry,
                "/odom",
                self._odom_callback,
                10
            )

            self.executor = SingleThreadedExecutor()

            self.executor.add_node(self.node)

            self.running = True

            self.thread = threading.Thread(
                target=self._spin,
                daemon=True
            )

            self.thread.start()

            logger.info("ROS 2 sensor bridge started.")

        except ImportError:

            logger.exception(
                "ROS 2 is not installed or sourced."
            )

            raise

    def _scan_callback(self, message):

        self.lidar_monitor.update_scan(
            message.ranges,
            message.angle_min,
            message.angle_increment
        )

    def _odom_callback(self, message):

        # Odometry can be used for map-position integration.
        self.robot_controller.node.get_logger().debug(
            "Odometry received."
        )

    def _spin(self):

        while self.running:

            self.executor.spin_once(
                timeout_sec=0.1
            )

    def stop(self):

        self.running = False

        if self.thread:
            self.thread.join(timeout=2)

        if self.executor:
            self.executor.shutdown()

        if self.node:
            self.node.destroy_node()

        try:

            import rclpy

            if self.ros_initialized and rclpy.ok():
                rclpy.shutdown()

        except ImportError:
            pass

        logger.info("ROS 2 sensor bridge stopped.")
