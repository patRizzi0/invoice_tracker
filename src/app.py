from app.controllers.auth_controller import auth_bp
from flask import Flask
import os

from src.config import config


def create_app():
    app = Flask(__name__)

    # Carica config in base all'ambiente
    env = os.getenv("FLASK_ENV", "development")
    app.config.from_object(config[env])

    # Registra blueprint
    app.register_blueprint(auth_bp)

    return app
