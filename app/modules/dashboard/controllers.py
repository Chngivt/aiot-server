from flask import Blueprint, render_template
from flask_jwt_extended import jwt_required

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
# @jwt_required() # Tạm thời comment để test giao diện nhanh, sẽ mở lại khi tích hợp UI login
def index():
    stats = {
        "total_devices": 12,
        "active_devices": 8,
        "total_sensors": 25,
        "alerts": 2
    }
    return render_template('dashboard/index.html', stats=stats)
