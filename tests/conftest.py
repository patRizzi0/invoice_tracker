import sys
import os
from pathlib import Path

# Aggiungi src al path
sys.path.insert(0, str(Path(__file__).parent.parent))

os.environ["DATABASE_URL"] = "sqlite:///:memory:"

import pytest
from src.app import create_app
from src.database import base, engine
from src import models  # noqa: F401

@pytest.fixture
def app():
    """Create app for testing."""
    app = create_app()

    with app.app_context():
        base.metadata.drop_all(bind=engine)
        base.metadata.create_all(bind=engine)
        yield app
        base.metadata.drop_all(bind=engine)

@pytest.fixture
def client(app):
    """Test client."""
    return app.test_client()
