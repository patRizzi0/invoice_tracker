from flask import Flask
import os

from src.config import config
from src.database import db


def create_app():
    app = Flask(__name__)

    # Carica config in base all'ambiente
    env = os.getenv("FLASK_ENV", "development")
    app.config.from_object(config[env])

    # Inizializza SQLAlchemy
    db.init_app(app)

    return app
