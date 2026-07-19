from pathlib import Path

from flask import Flask

from config import DevelopmentConfig, config_by_name
from app.extensions import csrf, db, login_manager, mail
from app.models import Complaint, ComplaintImage, Notification, PasswordResetToken, User
from app.routes.api import api_bp
from app.routes.auth import auth_bp
from app.routes.citizen import citizen_bp
from app.routes.main import main_bp


def create_app(config_object=None):
    project_root = Path(__file__).resolve().parent.parent
    app = Flask(
        __name__,
        instance_relative_config=False,
        template_folder=str(project_root / "templates"),
        static_folder=str(project_root / "static"),
    )

    if config_object is None:
        environment = "development"
        app.config.from_object(config_by_name.get(environment, DevelopmentConfig))
    elif isinstance(config_object, str):
        app.config.from_object(config_by_name[config_object])
    else:
        app.config.from_object(config_object)

    _prepare_directories(app)
    _register_extensions(app)
    _register_blueprints(app)
    _register_shell_context(app)

    return app


def _prepare_directories(app):
    for folder_key in ("UPLOAD_FOLDER", "REPORT_FOLDER", "LOG_DIR"):
        Path(app.config[folder_key]).mkdir(parents=True, exist_ok=True)


def _register_extensions(app):
    db.init_app(app)
    login_manager.init_app(app)
    mail.init_app(app)
    csrf.init_app(app)


def _register_blueprints(app):
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(citizen_bp)
    app.register_blueprint(api_bp, url_prefix="/api")


def _register_shell_context(app):
    @app.shell_context_processor
    def shell_context():
        return {
            "db": db,
            "User": User,
            "Complaint": Complaint,
            "ComplaintImage": ComplaintImage,
            "Notification": Notification,
            "PasswordResetToken": PasswordResetToken,
        }
