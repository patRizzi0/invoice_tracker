# tests/test_app.py
def test_app_creation(app):
    assert app is not None
    assert app.config["TESTING"] == False  # viene da .env