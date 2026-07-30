from app.extensions import db

class AutomationRule(db.Model):
    __tablename__ = 'automation_rules'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    sensor_id = db.Column(db.Integer, db.ForeignKey('sensors.id'), nullable=False)
    condition = db.Column(db.String(10), nullable=False) # '>', '<', '==', '>=', '<='
    threshold = db.Column(db.Float, nullable=False)
    action_device_id = db.Column(db.Integer, db.ForeignKey('devices.id'), nullable=False)
    action_state = db.Column(db.String(10), nullable=False) # 'ON', 'OFF'
    is_active = db.Column(db.Boolean, default=True)

    sensor = db.relationship('Sensor', backref='rules')
    device = db.relationship('Device', backref='automation_rules')
