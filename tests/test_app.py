from app import create_app


class TestConfig:
    TESTING = True
    SECRET_KEY = "test-key"
    MAX_CONTENT_LENGTH = 50 * 1024 * 1024


def test_app_creation():
    app = create_app(TestConfig)

    assert app is not None
    assert app.config["TESTING"]


def test_home_page():
    app = create_app(TestConfig)
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200


def test_health_endpoint():
    app = create_app(TestConfig)
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "success"


def test_not_found():
    app = create_app(TestConfig)
    client = app.test_client()

    response = client.get("/unknown")

    assert response.status_code == 404