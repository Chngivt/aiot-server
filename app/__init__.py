import logging
import sys
from flask import Flask
from config import config_by_name
from app.extensions import db, migrate, jwt, mqtt, socketio

def setup_logging(app: Flask) -> None:
    try:
        log_level = app.config.get('LOG_LEVEL', logging.INFO)
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)
        app.logger.setLevel(log_level)
        app.logger.addHandler(console_handler)
    except Exception as e:
        print(f"Error logging: {e}")

def create_app(config_name: str = 'dev') -> Flask:
    app = Flask(__name__)
    try:
        app.config.from_object(config_by_name[config_name])
        setup_logging(app)
        
        db.init_app(app)
        migrate.init_app(app, db)
        jwt.init_app(app)
        mqtt.init_app(app)
        socketio.init_app(app)

        from app.modules.mqtt import handlers

        from app.modules.auth.controllers import auth_bp
        app.register_blueprint(auth_bp)
        from app.modules.dashboard.controllers import dashboard_bp
        app.register_blueprint(dashboard_bp)
        from app.modules.device.controllers import device_bp
        app.register_blueprint(device_bp)
        from app.modules.sensor.controllers import sensor_bp
        app.register_blueprint(sensor_bp)
        from app.modules.automation.controllers import automation_bp
        app.register_blueprint(automation_bp)
        from app.modules.user.controllers import user_bp
        app.register_blueprint(user_bp)

        @app.route('/health')
        def health_check() -> dict:
            return {"status": "healthy"}, 200

        return app
    except Exception as e:
        logging.error(f"Critical error: {str(e)}")
        sys.exit(1)
