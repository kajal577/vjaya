
from pathlib import Path
from flask import Flask

from dashboard.routes import dashboard_bp


BASE_DIR = Path(__file__).resolve().parent.parent


def create_app():
    app = Flask(
        __name__,
        template_folder=str(BASE_DIR / "dashboard" / "templates"),
        static_folder=str(BASE_DIR / "static")
    )

    app.config["JSON_SORT_KEYS"] = False

    app.register_blueprint(dashboard_bp)

    return app
