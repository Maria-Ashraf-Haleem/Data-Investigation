
import pandas as pd
import pytest

from app import create_app
from config import Config
from app.services.data_loader import save_dataset


@pytest.fixture
def client(tmp_path):
    class TestConfig(Config):
        TESTING = True
        SECRET_KEY = "test-key"
        UPLOAD_FOLDER = str(tmp_path / "uploads")
        PROCESSED_FOLDER = str(tmp_path / "processed")
        EXPORT_FOLDER = str(tmp_path / "exports")

    app = create_app(TestConfig)

    upload_id = "test-dataset"

    df = pd.DataFrame({
        "Name": ["Ahmed", "Sara", "Omar"],
        "Age": [22, 25, 30],
        "Salary": [5000, 7000, 9000]
    })

    dataset_path = (
        tmp_path / "processed" / f"{upload_id}.pkl"
    )

    save_dataset(df, str(dataset_path))

    test_client = app.test_client()

    with test_client.session_transaction() as session:
        session["upload_id"] = upload_id
        session["dataset_name"] = "sample.csv"

    return test_client


def test_dashboard(client):
    response = client.get("/dashboard")

    assert response.status_code == 200
    assert b"Dashboard" in response.data


def test_data_explorer(client):
    response = client.get("/explorer")

    assert response.status_code == 200
    assert b"First 10 Rows" in response.data
    assert b"Last 10 Rows" in response.data
    assert b"Column Information" in response.data


def test_csv_export(client):
    response = client.get("/export/csv")

    assert response.status_code == 200
    assert response.mimetype == "text/csv"
    assert b"Ahmed" in response.data


def test_excel_export(client):
    response = client.get("/export/excel")

    assert response.status_code == 200
    assert response.mimetype == (
        "application/vnd.openxmlformats-officedocument."
        "spreadsheetml.sheet"
    )


def test_pdf_export(client):
    response = client.get("/export/pdf")

    assert response.status_code == 200
    assert response.mimetype == "application/pdf"
    assert response.data.startswith(b"%PDF")


def test_chart_export(client, tmp_path):
    chart_path = (
        tmp_path / "exports" / "test-dataset_latest_chart.html"
    )

    chart_path.parent.mkdir(parents=True, exist_ok=True)
    chart_path.write_text(
        "<html><body>Test Chart</body></html>",
        encoding="utf-8"
    )

    response = client.get("/export/chart")

    assert response.status_code == 200
    assert response.mimetype == "text/html"
    assert b"Test Chart" in response.data


def test_missing_dataset_export(client):
    with client.session_transaction() as session:
        session.pop("upload_id", None)

    response = client.get("/export/csv")

    assert response.status_code == 302
