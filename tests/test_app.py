from app import create_app
from config import Config


class TestConfig(Config):
    TESTING = True
    SECRET_KEY = "test-key"


def test_app_creation():
    app = create_app(TestConfig)

    assert app is not None
    assert app.config["TESTING"]


def test_home_page():
    client = create_app(TestConfig).test_client()

    response = client.get("/")

    assert response.status_code == 200


def test_health_endpoint():
    client = create_app(TestConfig).test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "success"


def test_not_found():
    client = create_app(TestConfig).test_client()

    response = client.get("/unknown")

    assert response.status_code == 404