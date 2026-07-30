import logging
import sys
from typing import Optional
from flask import Flask
from config import config_by_name

def setup_logging(app: Flask) -> None:
    """
    Thiết lập hệ thống logging chuẩn doanh nghiệp.
    
    Args:
        app (Flask): Ứng dụng Flask hiện tại.
    """
    try:
        log_level = app.config.get('LOG_LEVEL', logging.INFO)
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        
        # Log ra Console
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)
        
        app.logger.setLevel(log_level)
        app.logger.addHandler(console_handler)
        app.logger.info("Logging subsystem initialized successfully.")
    except Exception as e:
        print(f"Error initializing logging: {e}")
        sys.exit(1)

def create_app(config_name: str = 'dev') -> Flask:
    """
    Hàm Application Factory để khởi tạo ứng dụng Flask.
    
    Args:
        config_name (str): Tên cấu hình ('dev' hoặc 'prod').
        
    Returns:
        Flask: Ứng dụng Flask đã được khởi tạo.
    """
    app = Flask(__name__)
    
    try:
        # Load cấu hình
        app.config.from_object(config_by_name[config_name])
        
        # Thiết lập Logging
        setup_logging(app)
        
        app.logger.info(f"App created dynamically with {config_name} configuration.")
        
        # Sẽ khởi tạo DB, Migrate, MQTT, SocketIO ở các Sprint tiếp theo
        
        @app.route('/health')
        def health_check() -> dict:
            return {"status": "healthy", "service": "AIoT Server"}, 200

        return app
    except KeyError:
        logging.error(f"Configuration profile '{config_name}' not found.")
        sys.exit(1)
    except Exception as e:
        logging.error(f"Critical error during app creation: {str(e)}")
        sys.exit(1)
