import os


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "development-key")
    MAX_CONTENT_LENGTH = 50 * 1024 * 1024
    JSON_SORT_KEYS = False