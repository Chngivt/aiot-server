import os
import logging
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Class cấu hình cơ sở cho toàn bộ ứng dụng."""
    SECRET_KEY: str = os.getenv("SECRET_KEY", "default-enterprise-secret-key")
    
    # Cấu hình JWT
    JWT_SECRET_KEY: str = os.getenv("JWT_SECRET_KEY", "jwt-super-secret-key-aiot")
    JWT_ACCESS_TOKEN_EXPIRES: int = 86400  # Token hết hạn sau 1 ngày (giây)
    
    SQLALCHEMY_DATABASE_URI: str = os.getenv(
        "DATABASE_URL", 
        "postgresql://postgres:postgres@localhost:5432/aiot_db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS: bool = False
    
    MQTT_BROKER_URL: str = os.getenv("MQTT_BROKER_URL", "localhost")
    MQTT_BROKER_PORT: int = int(os.getenv("MQTT_BROKER_PORT", 1883))
    MQTT_USERNAME: str = os.getenv("MQTT_USERNAME", "")
    MQTT_PASSWORD: str = os.getenv("MQTT_PASSWORD", "")
    MQTT_KEEPALIVE: int = 60
    MQTT_TLS_ENABLED: bool = False

class DevelopmentConfig(Config):
    DEBUG = True
    LOG_LEVEL = logging.DEBUG

class ProductionConfig(Config):
    DEBUG = False
    LOG_LEVEL = logging.INFO

config_by_name = dict(dev=DevelopmentConfig, prod=ProductionConfig)