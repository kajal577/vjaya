
import logging
import time

logger = logging.getLogger(__name__)


class PatrolManager:

    def __init__(
        self,
        route_planner,
        obstacle_avoidance,
        robot_controller
    ):

        self.route_planner = route_planner
        self.obstacle_avoidance = obstacle_avoidance
        self.robot_controller = robot_controller

        self.enabled = False
        self.goal_active = False
        self.last_goal_time = 0

        self.goal_timeout = 120

    def start(self):

        self.enabled = True
        self.route_planner.reset()

        logger.info("Patrol started.")

    def stop(self):

        self.enabled = False
        self.goal_active = False

        self.robot_controller.stop()

        logger.info("Patrol stopped.")

    def update(self):

        if not self.enabled:
            self.start()

        if self.obstacle_avoidance.is_blocked():

            self.robot_controller.stop()
            return

        if not self.robot_controller.is_ready():
            return

        if self.goal_active:

            if self.robot_controller.goal_succeeded():

                logger.info("Patrol waypoint reached.")

                self.goal_active = False
                self.route_planner.get_next_waypoint()

            elif self.robot_controller.goal_failed():

                logger.warning("Navigation goal failed.")

                self.goal_active = False
                self.robot_controller.stop()

            elif time.monotonic() - self.last_goal_time > self.goal_timeout:

                logger.error("Navigation goal timed out.")

                self.goal_active = False
                self.robot_controller.cancel_goal()

                return

            else:
                return

        waypoint = self.route_planner.get_current_waypoint()

        if waypoint is None:
            return

        if self.robot_controller.navigate_to(waypoint):

            self.goal_active = True
            self.last_goal_time = time.monotonic()

            logger.info("Navigating to waypoint: %s", waypoint)
