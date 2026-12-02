
class RoutePlanner:

    def __init__(self, waypoints):

        self.waypoints = list(waypoints)
        self.current_index = 0

    def get_current_waypoint(self):

        if not self.waypoints:
            return None

        return self.waypoints[self.current_index]

    def get_next_waypoint(self):

        if not self.waypoints:
            return None

        self.current_index = (
            self.current_index + 1
        ) % len(self.waypoints)

        return self.get_current_waypoint()

    def reset(self):

        self.current_index = 0

    def get_all_waypoints(self):

        return self.waypoints

    def get_progress(self):

        if not self.waypoints:
            return 0

        return self.current_index / len(self.waypoints) * 100
