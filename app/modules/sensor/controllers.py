from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from app.modules.sensor.services import SensorService
from app.modules.sensor.repositories import SensorRepository

sensor_bp = Blueprint('sensor', __name__, url_prefix='/sensors')

@sensor_bp.route('/')
def index():
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '', type=str)
    pagination = SensorService.get_sensors(page=page, per_page=5, search=search)
    sensor_types, devices = SensorService.get_form_dependencies()
    return render_template('sensor/index.html', pagination=pagination, search=search, sensor_types=sensor_types, devices=devices)

@sensor_bp.route('/create', methods=['POST'])
def create():
    success, msg = SensorService.create_sensor(request.form)
    flash(msg, 'success' if success else 'danger')
    return redirect(url_for('sensor.index'))

@sensor_bp.route('/update/<int:id>', methods=['POST'])
def update(id):
    success, msg = SensorService.update_sensor(id, request.form)
    flash(msg, 'success' if success else 'danger')
    return redirect(url_for('sensor.index'))

@sensor_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    success, msg = SensorService.delete_sensor(id)
    flash(msg, 'success' if success else 'danger')
    return redirect(url_for('sensor.index'))

@sensor_bp.route('/<int:id>/chart')
def chart(id):
    sensor = SensorRepository.get_by_id(id)
    if not sensor:
        flash("Không tìm thấy cảm biến.", "danger")
        return redirect(url_for('sensor.index'))
    return render_template('sensor/chart.html', sensor=sensor)

@sensor_bp.route('/api/data/<int:id>', methods=['GET'])
def api_get_data(id):
    '''API nội bộ trả về JSON data cho Chart.js'''
    data = SensorService.get_chart_data(id)
    return jsonify(data)
