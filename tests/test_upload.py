from io import BytesIO

import pandas as pd
import pytest

from app import create_app
from config import Config


@pytest.fixture
def client(tmp_path):
    class TestConfig(Config):
        TESTING = True
        SECRET_KEY = "test-key"
        UPLOAD_FOLDER = str(tmp_path / "uploads")
        PROCESSED_FOLDER = str(tmp_path / "processed")

    app = create_app(TestConfig)

    return app.test_client()


def test_csv_upload(client):
    response = client.post(
        "/upload",
        data={
            "file": (
                BytesIO(b"name,age\nAhmed,22\nSara,25\n"),
                "sample.csv"
            )
        },
        content_type="multipart/form-data"
    )

    assert response.status_code == 302

    profile = client.get("/profile")

    assert profile.status_code == 200
    assert b"Dataset Overview" in profile.data
    assert b"Ahmed" in profile.data


def test_excel_sheet_selection(client):
    excel_file = BytesIO()

    with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:
        pd.DataFrame({"Name": ["Ahmed"]}).to_excel(
            writer, sheet_name="People", index=False
        )

        pd.DataFrame({"Product": ["Laptop"]}).to_excel(
            writer, sheet_name="Products", index=False
        )

    excel_file.seek(0)

    response = client.post(
        "/upload",
        data={
            "file": (excel_file, "sample.xlsx")
        },
        content_type="multipart/form-data"
    )

    assert response.status_code == 200
    assert b"Select Excel Worksheet" in response.data

    response = client.post(
        "/select-sheet",
        data={"sheet_name": "Products"}
    )

    assert response.status_code == 302

    profile = client.get("/profile")

    assert profile.status_code == 200
    assert b"Laptop" in profile.data


def test_invalid_file_type(client):
    response = client.post(
        "/upload",
        data={
            "file": (
                BytesIO(b"test"),
                "sample.pdf"
            )
        },
        content_type="multipart/form-data"
    )

    assert response.status_code == 302

    home = client.get("/")

    assert b"Only CSV and XLSX files are supported." in home.data


def test_missing_file(client):
    response = client.post("/upload", data={})

    assert response.status_code == 302