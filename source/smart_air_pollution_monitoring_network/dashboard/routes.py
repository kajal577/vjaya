
from flask import render_template, jsonify, request


def register_routes(app, network):

    @app.route("/")
    def dashboard():

        return render_template("dashboard.html")

    @app.route("/api/latest")
    def latest_reading():

        return jsonify(network.get_latest_data())

    @app.route("/api/history")
    def history():

        try:
            limit = int(request.args.get("limit", 100))
            limit = max(1, min(limit, 500))
        except ValueError:
            limit = 100

        records = network.database.get_latest(limit)

        return jsonify(records)

    @app.route("/api/statistics")
    def statistics():

        return jsonify(
            network.database.get_statistics()
        )

    @app.route("/api/health")
    def health():

        return jsonify({
            "status": "running" if network.running else "stopped",
            "application": "Smart Air Pollution Monitoring Network"
        })
