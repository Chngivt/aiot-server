import os
import random
from datetime import datetime, timedelta
from app import create_app
from app.extensions import db
from app.modules.auth.models import Role, User
from app.modules.device.models import DeviceType, Device, DeviceLog
from app.modules.sensor.models import SensorType, Sensor, SensorData

app = create_app(os.getenv('FLASK_ENV', 'dev'))

with app.app_context():
    db.create_all()
    print("Đã tạo cấu trúc Database!")

    # 1. Seed Roles & Users
    admin_role = Role.query.filter_by(name='admin').first()
    if not admin_role:
        admin_role = Role(name='admin')
        db.session.add(admin_role)
        db.session.commit()

    if not User.query.filter_by(username='admin').first():
        admin_user = User(username='admin', role_id=admin_role.id)
        admin_user.set_password('admin123')
        db.session.add(admin_user)
        db.session.commit()
        
    # 2. Seed Device Types
    d_types = ['ESP32', 'STM32', 'Raspberry Pi']
    for t in d_types:
        if not DeviceType.query.filter_by(name=t).first():
            db.session.add(DeviceType(name=t))
    db.session.commit()

    # 3. Seed Sensor Types (Sprint 5)
    s_types = [
        {'name': 'Temperature', 'unit': '°C'},
        {'name': 'Humidity', 'unit': '%'},
        {'name': 'Light', 'unit': 'lux'}
    ]
    for st in s_types:
        if not SensorType.query.filter_by(name=st['name']).first():
            db.session.add(SensorType(name=st['name'], unit=st['unit']))
            print(f"Đã thêm loại cảm biến: {st['name']}")
    db.session.commit()

    # 4. Tạo Dummy Device & Sensor & Data để test Chart
    esp_type = DeviceType.query.filter_by(name='ESP32').first()
    temp_type = SensorType.query.filter_by(name='Temperature').first()
    
    if esp_type and temp_type:
        device = Device.query.filter_by(mqtt_topic='home/test_esp').first()
        if not device:
            device = Device(name='Test ESP32', mqtt_topic='home/test_esp', type_id=esp_type.id)
            db.session.add(device)
            db.session.commit()

        sensor = Sensor.query.filter_by(name='Demo DHT11 Temp').first()
        if not sensor:
            sensor = Sensor(name='Demo DHT11 Temp', device_id=device.id, type_id=temp_type.id)
            db.session.add(sensor)
            db.session.commit()
            
            # Sinh 20 dòng dữ liệu giả lập cho biểu đồ
            now = datetime.utcnow()
            for i in range(20):
                val = round(random.uniform(25.0, 32.0), 1)
                time_point = now - timedelta(minutes=(20-i))
                db.session.add(SensorData(sensor_id=sensor.id, value=val, timestamp=time_point))
            db.session.commit()
            print("Đã tạo Dữ liệu giả lập cho biểu đồ Chart!")
