import csv
import io
import time
import threading

import cv2

from functools import wraps
from flask import (
    Flask,
    render_template,
    Response,
    request,
    jsonify,
    send_file
)

from config import (
    BASE_DIR,
    DASHBOARD_USERNAME,
    DASHBOARD_PASSWORD
)


def create_app(system):

    app = Flask(
        __name__,
        template_folder=str(BASE_DIR / "web" / "templates"),
        static_folder=str(BASE_DIR / "web" / "static")
    )

    enrollment_lock = threading.Lock()

    def authenticate():

        auth = request.authorization

        return (
            auth is not None
            and auth.username == DASHBOARD_USERNAME
            and auth.password == DASHBOARD_PASSWORD
        )

    def login_required(function):

        @wraps(function)
        def wrapper(*args, **kwargs):

            if not authenticate():

                return Response(
                    "Authentication required",
                    401,
                    {
                        "WWW-Authenticate":
                        'Basic realm="Smart Attendance Dashboard"'
                    }
                )

            return function(*args, **kwargs)

        return wrapper

    @app.route("/")
    @login_required
    def dashboard():

        return render_template("dashboard.html")

    def generate_frames():

        while system.running:

            frame = system.get_frame()

            if frame is None:
                time.sleep(0.1)
                continue

            success, buffer = cv2.imencode(
                ".jpg",
                frame,
                [cv2.IMWRITE_JPEG_QUALITY, 80]
            )

            if not success:
                continue

            yield (
                b"--frame\r\n"
                b"Content-Type: image/jpeg\r\n\r\n"
                + buffer.tobytes()
                + b"\r\n"
            )

            time.sleep(0.04)

    @app.route("/video_feed")
    @login_required
    def video_feed():

        return Response(
            generate_frames(),
            mimetype="multipart/x-mixed-replace; boundary=frame"
        )

    @app.route("/api/status")
    @login_required
    def api_status():

        stats = system.database.get_statistics()

        return jsonify({
            "status": system.status,
            "camera": system.camera.camera is not None,
            "model_loaded": system.recognizer.loaded,
            "today_attendance": stats["today"],
            "registered_attendance": stats[
                "registered_attendance"
            ]
        })

    @app.route("/api/records")
    @login_required
    def api_records():

        return jsonify(
            system.database.get_today_records()
        )

    @app.route("/api/register", methods=["POST"])
    @login_required
    def api_register():

        data = request.get_json(silent=True) or {}

        name = str(data.get("name", "")).strip()

        if not name or len(name) > 60:
            return jsonify({
                "success": False,
                "message": "Enter a valid name."
            }), 400

        if not enrollment_lock.acquire(blocking=False):

            return jsonify({
                "success": False,
                "message": "Another registration is in progress."
            }), 409

        try:

            success, message = system.enroll_person(name)

            return jsonify({
                "success": success,
                "message": message
            }), 200 if success else 400

        finally:

            enrollment_lock.release()

    @app.route("/api/export")
    @login_required
    def api_export():

        records = system.database.get_all_records()

        output = io.StringIO()

        writer = csv.writer(output)

        writer.writerow([
            "ID",
            "Name",
            "Date",
            "Time"
        ])

        for record in records:

            writer.writerow([
                record["id"],
                record["person_name"],
                record["attendance_date"],
                record["attendance_time"]
            ])

        csv_data = io.BytesIO(
            output.getvalue().encode("utf-8-sig")
        )

        csv_data.seek(0)

        return send_file(
            csv_data,
            mimetype="text/csv",
            as_attachment=True,
            download_name="attendance_report.csv"
        )

    @app.route("/api/health")
    @login_required
    def api_health():

        return jsonify({
            "success": True,
            "application": "AI Smart Attendance System"
        })

    return app