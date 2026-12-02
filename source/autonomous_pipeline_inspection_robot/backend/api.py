
import threading
import time

from contextlib import asynccontextmanager

from fastapi import (
    FastAPI,
    HTTPException
)

from fastapi.responses import (
    StreamingResponse,
    FileResponse
)

from pydantic import BaseModel, Field

from camera.video_stream import VideoStream

from motors.motor_control import MotorControl

from sensors.obstacle_detection import ObstacleDetection

from navigation.autonomous_navigation import AutonomousNavigation

from inspection.inspection_manager import InspectionManager

from reports.report_generator import ReportGenerator


# ==========================================
# REQUEST MODELS
# ==========================================

class MotorCommand(BaseModel):

    command: str

    speed: float = Field(
        default=0.45,
        ge=0.0,
        le=1.0
    )


class SpeedRequest(BaseModel):

    speed: float = Field(
        ge=0.0,
        le=1.0
    )


# ==========================================
# ROBOT CONTROLLER
# ==========================================

class RobotController:

    def __init__(self):

        self.camera = VideoStream()

        self.motors = MotorControl()

        self.sensor = ObstacleDetection()

        self.navigation = AutonomousNavigation(
            self.motors,
            self.sensor
        )

        self.inspection = InspectionManager(
            self.camera
        )

        self.reports = ReportGenerator()

        self.inspection_thread = None

        self.inspection_worker_running = False

        self.initialized = False

    # ======================================
    # INITIALIZE ROBOT
    # ======================================

    def initialize(self):

        camera_status = self.camera.start()

        self.initialized = True

        print("[ROBOT] Controller initialized")

        return {
            "camera": camera_status,
            "motor": self.motors.connected,
            "sensor": self.sensor.connected
        }

    # ======================================
    # INSPECTION WORKER
    # ======================================

    def start_inspection_worker(self):

        if self.inspection_worker_running:
            return

        self.inspection_worker_running = True

        self.inspection_thread = threading.Thread(
            target=self._inspection_loop,
            daemon=True
        )

        self.inspection_thread.start()

    def _inspection_loop(self):

        try:

            while self.inspection_worker_running:

                if self.inspection.inspection_active:

                    self.inspection.process_frame()

                time.sleep(0.2)

        except Exception as error:

            print("[INSPECTION WORKER ERROR]", error)

        finally:

            self.inspection_worker_running = False

    # ======================================
    # ROBOT STATUS
    # ======================================

    def get_status(self):

        return {
            "device": "Autonomous Pipeline Inspection Robot",
            "initialized": self.initialized,
            "camera": {
                "connected": self.camera.running
            },
            "motor": self.motors.get_status(),
            "sensor": self.sensor.get_status(),
            "navigation": self.navigation.get_status(),
            "inspection": self.inspection.get_status()
        }

    # ======================================
    # SHUTDOWN
    # ======================================

    def shutdown(self):

        print("[ROBOT] Shutting down...")

        self.navigation.stop()

        self.inspection_worker_running = False

        if (
            self.inspection_thread
            and self.inspection_thread.is_alive()
        ):

            self.inspection_thread.join(timeout=2)

        self.motors.cleanup()

        self.sensor.cleanup()

        self.camera.stop()

        self.initialized = False

        print("[ROBOT] Shutdown complete")


# ==========================================
# APPLICATION LIFESPAN
# ==========================================

@asynccontextmanager
async def lifespan(app: FastAPI):

    controller = RobotController()

    app.state.robot = controller

    try:

        controller.initialize()

        yield

    finally:

        controller.shutdown()


# ==========================================
# FASTAPI APPLICATION
# ==========================================

app = FastAPI(
    title="Autonomous Pipeline Inspection Robot",
    description=(
        "Raspberry Pi 5 pipeline inspection system "
        "with camera streaming, motor control, "
        "obstacle detection and visual defect screening."
    ),
    version="1.0.0",
    lifespan=lifespan
)


# ==========================================
# GET ROBOT CONTROLLER
# ==========================================

def get_robot():

    robot = getattr(
        app.state,
        "robot",
        None
    )

    if robot is None or not robot.initialized:

        raise HTTPException(
            status_code=503,
            detail="Robot is not initialized"
        )

    return robot


# ==========================================
# ROOT ENDPOINT
# ==========================================

@app.get("/")
def root():

    return {
        "device": "Autonomous Pipeline Inspection Robot",
        "status": "online",
        "message": "Pipeline inspection API is running"
    }


# ==========================================
# ROBOT STATUS
# ==========================================

@app.get("/api/status")
def robot_status():

    robot = get_robot()

    return robot.get_status()


# ==========================================
# MANUAL MOTOR CONTROL
# ==========================================

@app.post("/api/motor")
def motor_control(request: MotorCommand):

    robot = get_robot()

    if robot.navigation.running:

        raise HTTPException(
            status_code=409,
            detail="Stop autonomous mode before manual control"
        )

    command = request.command.upper()

    robot.motors.set_speed(
        request.speed
    )

    commands = {
        "FORWARD": robot.motors.forward,
        "BACKWARD": robot.motors.backward,
        "LEFT": robot.motors.left,
        "RIGHT": robot.motors.right,
        "STOP": robot.motors.stop
    }

    if command not in commands:

        raise HTTPException(
            status_code=400,
            detail="Invalid motor command"
        )

    success = commands[command]()

    if command != "STOP" and not success:

        raise HTTPException(
            status_code=503,
            detail="Motor controller is unavailable"
        )

    return {
        "success": success,
        "command": command,
        "speed": robot.motors.speed
    }


# ==========================================
# SET MOTOR SPEED
# ==========================================

@app.post("/api/speed")
def set_speed(request: SpeedRequest):

    robot = get_robot()

    speed = robot.motors.set_speed(
        request.speed
    )

    return {
        "success": True,
        "speed": speed
    }


# ==========================================
# EMERGENCY STOP
# ==========================================

@app.post("/api/emergency-stop")
def emergency_stop():

    robot = get_robot()

    robot.navigation.stop()

    robot.motors.stop()

    return {
        "success": True,
        "message": "Emergency stop command executed"
    }


# ==========================================
# START AUTONOMOUS MODE
# ==========================================

@app.post("/api/navigation/start")
def start_navigation():

    robot = get_robot()

    success = robot.navigation.start()

    if not success:

        raise HTTPException(
            status_code=503,
            detail=(
                robot.navigation.last_error
                or "Unable to start autonomous navigation"
            )
        )

    return {
        "success": True,
        "message": "Autonomous navigation started"
    }


# ==========================================
# PAUSE NAVIGATION
# ==========================================

@app.post("/api/navigation/pause")
def pause_navigation():

    robot = get_robot()

    success = robot.navigation.pause()

    return {
        "success": success,
        "message": "Navigation paused" if success else "Navigation not running"
    }


# ==========================================
# RESUME NAVIGATION
# ==========================================

@app.post("/api/navigation/resume")
def resume_navigation():

    robot = get_robot()

    success = robot.navigation.resume()

    return {
        "success": success,
        "message": "Navigation resumed" if success else "Navigation not running"
    }


# ==========================================
# STOP NAVIGATION
# ==========================================

@app.post("/api/navigation/stop")
def stop_navigation():

    robot = get_robot()

    robot.navigation.stop()

    return {
        "success": True,
        "message": "Navigation stopped"
    }


# ==========================================
# START INSPECTION
# ==========================================

@app.post("/api/inspection/start")
def start_inspection():

    robot = get_robot()

    if not robot.camera.running:

        raise HTTPException(
            status_code=503,
            detail="Camera is unavailable"
        )

    success = robot.inspection.start_inspection()

    if not success:

        raise HTTPException(
            status_code=409,
            detail="Inspection is already active"
        )

    robot.start_inspection_worker()

    return {
        "success": True,
        "inspection_id": robot.inspection.inspection_id,
        "message": "Inspection started"
    }


# ==========================================
# STOP INSPECTION
# ==========================================

@app.post("/api/inspection/stop")
def stop_inspection():

    robot = get_robot()

    result = robot.inspection.stop_inspection()

    if result is None:

        raise HTTPException(
            status_code=409,
            detail="No active inspection"
        )

    return {
        "success": True,
        "inspection": result
    }


# ==========================================
# INSPECTION STATUS
# ==========================================

@app.get("/api/inspection/status")
def inspection_status():

    robot = get_robot()

    return robot.inspection.get_status()


# ==========================================
# INSPECTION HISTORY
# ==========================================

@app.get("/api/inspection/history")
def inspection_history():

    robot = get_robot()

    return {
        "history": robot.inspection.get_history()
    }


# ==========================================
# CAPTURE IMAGE
# ==========================================

@app.post("/api/inspection/capture")
def capture_image():

    robot = get_robot()

    frame = robot.camera.get_frame()

    if frame is None:

        raise HTTPException(
            status_code=503,
            detail="Unable to capture camera frame"
        )

    detections = robot.inspection.detector.detect_cracks(
        frame
    )

    result = robot.inspection.capture_frame(
        frame,
        detections
    )

    if result is None:

        raise HTTPException(
            status_code=500,
            detail="Unable to save inspection image"
        )

    return {
        "success": True,
        "image": result
    }


# ==========================================
# VIDEO STREAM
# ==========================================

@app.get("/api/video")
def video_stream():

    robot = get_robot()

    if not robot.camera.running:

        raise HTTPException(
            status_code=503,
            detail="Camera is unavailable"
        )

    return StreamingResponse(
        robot.camera.generate_frames(),
        media_type=(
            "multipart/x-mixed-replace; "
            "boundary=frame"
        )
    )


# ==========================================
# GENERATE INSPECTION REPORTS
# ==========================================

@app.post("/api/report/generate")
def generate_report():

    robot = get_robot()

    if robot.inspection.inspection_active:

        raise HTTPException(
            status_code=409,
            detail="Stop inspection before generating report"
        )

    result = robot.inspection.stop_inspection()

    # Use the most recently completed inspection
    # if it has already been stopped.
    if result is None:

        raise HTTPException(
            status_code=409,
            detail="No completed inspection available"
        )

    reports = robot.reports.generate_reports(
        result
    )

    return {
        "success": True,
        "reports": reports
    }


# ==========================================
# DOWNLOAD REPORT
# ==========================================

@app.get("/api/report/download/{filename}")
def download_report(filename: str):

    robot = get_robot()

    from pathlib import Path

    report_directory = robot.reports.__class__.__module__

    report_path = (
        __import__("config").REPORT_DIR / filename
    ).resolve()

    allowed_directory = (
        __import__("config").REPORT_DIR.resolve()
    )

    if report_path.parent != allowed_directory:

        raise HTTPException(
            status_code=400,
            detail="Invalid report path"
        )

    if not report_path.is_file():

        raise HTTPException(
            status_code=404,
            detail="Report not found"
        )

    if report_path.suffix.lower() not in (
        ".json",
        ".html"
    ):

        raise HTTPException(
            status_code=400,
            detail="Unsupported report format"
        )

    return FileResponse(
        path=report_path,
        filename=report_path.name
    )
