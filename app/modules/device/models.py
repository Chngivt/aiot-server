from datetime import datetime
from app.extensions import db

class DeviceType(db.Model):
    __tablename__ = 'device_types'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    description = db.Column(db.String(255))
    devices = db.relationship('Device', backref='device_type', lazy=True)

class Device(db.Model):
    __tablename__ = 'devices'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    mqtt_topic = db.Column(db.String(100), unique=True, nullable=False)
    status = db.Column(db.String(20), default='offline') # online, offline, error
    type_id = db.Column(db.Integer, db.ForeignKey('device_types.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
