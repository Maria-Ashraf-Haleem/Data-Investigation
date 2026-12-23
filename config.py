
import os


BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "development-key")
    MAX_CONTENT_LENGTH = 50 * 1024 * 1024
    JSON_SORT_KEYS = False

    UPLOAD_FOLDER = os.path.join(BASE_DIR, "data", "uploads")
    PROCESSED_FOLDER = os.path.join(BASE_DIR, "data", "processed")
    EXPORT_FOLDER = os.path.join(BASE_DIR, "data", "exports")

    ALLOWED_EXTENSIONS = {"csv", "xlsx"}
