
import json
import logging
import threading

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import config

logger = logging.getLogger(__name__)


class MonitoringDashboard:

    def __init__(self, event_logger, camera, lidar):

        self.event_logger = event_logger
        self.camera = camera
        self.lidar = lidar

        self.detections = []
        self.running = False
        self.server = None
        self.thread = None

    def update_detections(self, detections):

        self.detections = detections

    def get_status(self):

        return {
            "application": config.APP_NAME,
            "version": config.APP_VERSION,
            "status": "ONLINE",
            "camera": (
                "CONNECTED"
                if self.camera.get_frame() is not None
                else "DISCONNECTED"
            ),
            "lidar": self.lidar.get_scan_status(),
            "human_detections": len(self.detections),
            "detections": self.detections,
            "security_events": self.event_logger.get_events()[-20:]
        }

    def start(self):

        dashboard = self

        class DashboardHandler(BaseHTTPRequestHandler):

            def send_json(self, data, status=200):

                response = json.dumps(data).encode("utf-8")

                self.send_response(status)

                self.send_header(
                    "Content-Type",
                    "application/json"
                )

                self.send_header(
                    "Content-Length",
                    str(len(response))
                )

                self.send_header(
                    "Cache-Control",
                    "no-store"
                )

                self.end_headers()
                self.wfile.write(response)

            def do_GET(self):

                if self.path == "/":

                    html = """
                    <!DOCTYPE html>
                    <html>
                    <head>
                        <meta charset="UTF-8">
                        <meta name="viewport"
                              content="width=device-width, initial-scale=1">
                        <title>Security Patrol Dashboard</title>
                        <style>
                            body {
                                background: #080d19;
                                color: #ffffff;
                                font-family: Arial, sans-serif;
                                padding: 30px;
                            }
                            h1 { color: #62e6c5; }
                            .card {
                                background: #151e30;
                                padding: 20px;
                                margin: 15px 0;
                                border-radius: 12px;
                            }
                            pre {
                                white-space: pre-wrap;
                                overflow-wrap: anywhere;
                            }
                        </style>
                    </head>
                    <body>
                        <h1>AI Security Patrol Robot</h1>
                        <div class="card">
                            <h2>Robot Monitoring</h2>
                            <pre id="status">Loading...</pre>
                        </div>
                        <script>
                            async function refresh() {
                                try {
                                    const response =
                                        await fetch('/api/status');

                                    const data = await response.json();

                                    document.getElementById('status')
                                        .textContent =
                                        JSON.stringify(data, null, 2);
                                } catch (error) {
                                    document.getElementById('status')
                                        .textContent =
                                        'Dashboard connection error';
                                }
                            }

                            refresh();
                            setInterval(refresh, 2000);
                        </script>
                    </body>
                    </html>
                    """

                    response = html.encode("utf-8")

                    self.send_response(200)

                    self.send_header(
                        "Content-Type",
                        "text/html; charset=utf-8"
                    )

                    self.send_header(
                        "Content-Length",
                        str(len(response))
                    )

                    self.end_headers()
                    self.wfile.write(response)

                elif self.path == "/api/status":

                    self.send_json(
                        dashboard.get_status()
                    )

                else:

                    self.send_json(
                        {"error": "Not found"},
                        404
                    )

            def log_message(self, format, *args):
                return

        self.server = ThreadingHTTPServer(
            (
                config.DASHBOARD_HOST,
                config.DASHBOARD_PORT
            ),
            DashboardHandler
        )

        self.running = True

        self.thread = threading.Thread(
            target=self.server.serve_forever,
            daemon=True
        )

        self.thread.start()

        logger.info(
            "Dashboard running at http://%s:%s",
            config.DASHBOARD_HOST,
            config.DASHBOARD_PORT
        )

    def stop(self):

        self.running = False

        if self.server:

            self.server.shutdown()
            self.server.server_close()

        if self.thread:
            self.thread.join(timeout=2)

        logger.info("Dashboard stopped.")
