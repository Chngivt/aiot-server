import os
import random
from datetime import datetime, timedelta
from app import create_app
from app.extensions import db
from app.modules.auth.models import Role, User
from app.modules.device.models import DeviceType, Device, DeviceLog
from app.modules.sensor.models import SensorType, Sensor, SensorData
from app.modules.automation.models import AutomationRule

app = create_app(os.getenv('FLASK_ENV', 'dev'))

with app.app_context():
    db.create_all()
    print("Cấu trúc Database đã sẵn sàng!")
