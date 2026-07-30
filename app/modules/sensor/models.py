from datetime import datetime
from app.extensions import db

class SensorType(db.Model):
    __tablename__ = 'sensor_types'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    unit = db.Column(db.String(20), nullable=False) # e.g., °C, %, ppm
    sensors = db.relationship('Sensor', backref='sensor_type', lazy=True)

class Sensor(db.Model):
    __tablename__ = 'sensors'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    device_id = db.Column(db.Integer, db.ForeignKey('devices.id'), nullable=False)
    type_id = db.Column(db.Integer, db.ForeignKey('sensor_types.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Quan hệ 1-N với SensorData, tự động xóa data khi xóa sensor
    data_records = db.relationship('SensorData', backref='sensor', lazy='dynamic', cascade="all, delete-orphan")
    
    # Quan hệ với Device
    device = db.relationship('Device', backref=db.backref('sensors', lazy=True))

class SensorData(db.Model):
    __tablename__ = 'sensor_data'
    id = db.Column(db.Integer, primary_key=True)
    sensor_id = db.Column(db.Integer, db.ForeignKey('sensors.id'), nullable=False)
    value = db.Column(db.Float, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, index=True)
