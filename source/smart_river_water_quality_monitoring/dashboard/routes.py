
from flask import (
    Blueprint,
    jsonify,
    render_template,
    send_file
)

from database.database_manager import DatabaseManager
from monitoring.data_logger import DataLogger


dashboard_bp = Blueprint("dashboard", __name__)

database = DatabaseManager()
data_logger = DataLogger(database)


@dashboard_bp.route("/")
def index():
    return render_template("index.html")


@dashboard_bp.route("/api/latest")
def latest():
    reading = database.get_latest()

    if reading is None:
        return jsonify({
            "status": "waiting",
            "message": "Waiting for sensor readings"
        })

    return jsonify({
        "status": "success",
        "data": reading
    })


@dashboard_bp.route("/api/history")
def history():
    readings = database.get_history(limit=50)

    return jsonify({
        "status": "success",
        "data": list(reversed(readings))
    })


@dashboard_bp.route("/api/status")
def status():
    reading = database.get_latest()

    return jsonify({
        "status": "online" if reading else "waiting",
        "sensor_data_available": reading is not None,
        "gps_available": (
            reading["gps_valid"] if reading else False
        )
    })


@dashboard_bp.route("/api/export")
def export():
    filepath = data_logger.export_csv()

    return send_file(
        filepath,
        as_attachment=True,
        download_name=filepath.name,
        mimetype="text/csv"
    )
