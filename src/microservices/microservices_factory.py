from flask import Flask
from handlers.error_handler import error_handler_blueprint
from utils.logger_factory import LoggerFactory
from views import views_blueprint

from .routes import routes_blueprint

logger = LoggerFactory.get_logger()


class MicroServiceFactory:
    @staticmethod
    def get_application(routine):
        app = Flask(__name__)
        app.register_blueprint(error_handler_blueprint)
        app.register_blueprint(routes_blueprint)
        if 'web-app' in routine:
            app.register_blueprint(views_blueprint)
        return app
