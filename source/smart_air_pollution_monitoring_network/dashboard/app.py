
from flask import Flask

def create_app(network):

    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static"
    )

    from dashboard.routes import register_routes

    register_routes(app, network)

    return app
