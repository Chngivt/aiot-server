from flask import Blueprint, render_template, request, jsonify
from app.modules.device.models import Device
from app.modules.sensor.models import Sensor
from app.modules.device.services import DeviceService

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
def index():
    stats = {
        "total_devices": Device.query.count(),
        "active_devices": Device.query.filter_by(status='online').count(),
        "total_sensors": Sensor.query.count(),
        "alerts": 0
    }
    devices = Device.query.all()
    logs = DeviceService.get_recent_logs(limit=6)
    return render_template('dashboard/index.html', stats=stats, devices=devices, logs=logs)

@dashboard_bp.route('/api/control', methods=['POST'])
def control():
    data = request.get_json()
    device_id = data.get('device_id')
    action = data.get('action')
    success, msg = DeviceService.control_device(device_id, action)
    return jsonify({"success": success, "message": msg})
