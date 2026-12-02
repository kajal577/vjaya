
import logging

import config

logger = logging.getLogger(__name__)


class RobotController:

    def __init__(self):

        self.node = None
        self.publisher = None
        self.goal_client = None

        self.current_goal_handle = None

        self.ready = False
        self.last_goal_status = None

    def attach_node(self, node):

        try:

            from geometry_msgs.msg import Twist
            from nav2_msgs.action import NavigateToPose
            from rclpy.action import ActionClient

            self.node = node

            self.publisher = node.create_publisher(
                Twist,
                config.ROS2_CMD_VEL_TOPIC,
                10
            )

            self.goal_client = ActionClient(
                node,
                NavigateToPose,
                "navigate_to_pose"
            )

            self.ready = True

            logger.info("ROS 2 robot controller connected.")

        except ImportError:

            logger.exception(
                "Required ROS 2 message packages are missing."
            )

            self.ready = False

    def is_ready(self):

        return self.ready

    def send_velocity(self, linear=0.0, angular=0.0):

        if not self.ready or self.publisher is None:
            return False

        from geometry_msgs.msg import Twist

        message = Twist()

        message.linear.x = float(linear)
        message.angular.z = float(angular)

        self.publisher.publish(message)

        return True

    def stop(self):

        if self.ready:
            self.send_velocity(0.0, 0.0)

    def navigate_to(self, waypoint):

        if not self.ready or self.goal_client is None:
            return False

        if not self.goal_client.server_is_ready():

            logger.warning(
                "Nav2 NavigateToPose action server is unavailable."
            )

            return False

        from nav2_msgs.action import NavigateToPose
        from geometry_msgs.msg import PoseStamped
        from tf_transformations import quaternion_from_euler

        x, y, yaw = waypoint

        goal = NavigateToPose.Goal()

        pose = PoseStamped()

        pose.header.frame_id = "map"
        pose.header.stamp = self.node.get_clock().now().to_msg()

        pose.pose.position.x = float(x)
        pose.pose.position.y = float(y)

        quaternion = quaternion_from_euler(
            0.0,
            0.0,
            float(yaw)
        )

        pose.pose.orientation.x = quaternion[0]
        pose.pose.orientation.y = quaternion[1]
        pose.pose.orientation.z = quaternion[2]
        pose.pose.orientation.w = quaternion[3]

        goal.pose = pose

        future = self.goal_client.send_goal_async(goal)

        future.add_done_callback(
            self._goal_response_callback
        )

        self.last_goal_status = "PENDING"

        return True

    def _goal_response_callback(self, future):

        try:

            goal_handle = future.result()

            if not goal_handle.accepted:

                self.last_goal_status = "FAILED"
                logger.warning("Navigation goal rejected.")
                return

            self.current_goal_handle = goal_handle

            result_future = goal_handle.get_result_async()

            result_future.add_done_callback(
                self._goal_result_callback
            )

        except Exception:

            self.last_goal_status = "FAILED"
            logger.exception("Goal response error.")

    def _goal_result_callback(self, future):

        try:

            result = future.result()

            if result.status == 4:
                self.last_goal_status = "SUCCEEDED"
            else:
                self.last_goal_status = "FAILED"

        except Exception:

            self.last_goal_status = "FAILED"
            logger.exception("Navigation result error.")

    def goal_succeeded(self):

        return self.last_goal_status == "SUCCEEDED"

    def goal_failed(self):

        return self.last_goal_status == "FAILED"

    def cancel_goal(self):

        if self.current_goal_handle:

            future = self.current_goal_handle.cancel_goal_async()

            self.current_goal_handle = None
            self.last_goal_status = "CANCELLED"

            return future

        return None
