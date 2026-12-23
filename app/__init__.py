
import os

from flask import Flask, jsonify

from config import Config
from app.routes.main import main_bp
from app.routes.health import health_bp
from app.routes.upload import upload_bp
from app.routes.cleaning import cleaning_bp
from app.routes.analysis import analysis_bp
from app.routes.visualization import visualization_bp
from app.routes.preprocessing import preprocessing_bp
from app.routes.export import export_bp
from app.routes.bonus import bonus_bp


def create_app(config_class=Config):
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static"
    )

    app.config.from_object(config_class)

    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    os.makedirs(app.config["PROCESSED_FOLDER"], exist_ok=True)
    os.makedirs(app.config["EXPORT_FOLDER"], exist_ok=True)

    app.register_blueprint(main_bp)
    app.register_blueprint(health_bp)
    app.register_blueprint(upload_bp)
    app.register_blueprint(cleaning_bp)
    app.register_blueprint(analysis_bp)
    app.register_blueprint(visualization_bp)
    app.register_blueprint(preprocessing_bp)
    app.register_blueprint(export_bp)
    app.register_blueprint(bonus_bp)

    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            "status": "error",
            "message": "Resource not found"
        }), 404

    @app.errorhandler(413)
    def file_too_large(error):
        return jsonify({
            "status": "error",
            "message": "File exceeds the 50 MB limit"
        }), 413

    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({
            "status": "error",
            "message": "Internal server error"
        }), 500

    return app
