from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.modules.device.services import DeviceService
# from flask_jwt_extended import jwt_required

device_bp = Blueprint('device', __name__, url_prefix='/devices')

@device_bp.route('/')
# @jwt_required()
def index():
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '', type=str)
    pagination = DeviceService.get_devices(page=page, per_page=5, search=search)
    device_types = DeviceService.get_device_types()
    return render_template('device/index.html', pagination=pagination, search=search, device_types=device_types)

@device_bp.route('/create', methods=['POST'])
# @jwt_required()
def create():
    success, msg = DeviceService.create_device(request.form)
    flash(msg, 'success' if success else 'danger')
    return redirect(url_for('device.index'))

@device_bp.route('/update/<int:id>', methods=['POST'])
# @jwt_required()
def update(id):
    success, msg = DeviceService.update_device(id, request.form)
    flash(msg, 'success' if success else 'danger')
    return redirect(url_for('device.index'))

@device_bp.route('/delete/<int:id>', methods=['POST'])
# @jwt_required()
def delete(id):
    success, msg = DeviceService.delete_device(id)
    flash(msg, 'success' if success else 'danger')
    return redirect(url_for('device.index'))
