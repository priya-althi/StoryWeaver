from flask import Flask
from backend.app.config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Future: Register Blueprints here, e.g.:
    # from backend.app.routes.auth_routes import auth_bp
    # app.register_blueprint(auth_bp)

    return app
