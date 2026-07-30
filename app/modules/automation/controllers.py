from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.modules.automation.services import AutomationService
from app.modules.sensor.models import Sensor
from app.modules.device.models import Device

automation_bp = Blueprint('automation', __name__, url_prefix='/automation')

@automation_bp.route('/')
def index():
    rules = AutomationService.get_all_rules()
    sensors = Sensor.query.all()
    devices = Device.query.all()
    return render_template('automation/index.html', rules=rules, sensors=sensors, devices=devices)
    
@automation_bp.route('/create', methods=['POST'])
def create():
    success, msg = AutomationService.create_rule(request.form)
    flash(msg, 'success' if success else 'danger')
    return redirect(url_for('automation.index'))
    
@automation_bp.route('/toggle/<int:id>', methods=['POST'])
def toggle(id):
    success, msg = AutomationService.toggle_rule(id)
    flash(msg, 'success' if success else 'danger')
    return redirect(url_for('automation.index'))

@automation_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    success, msg = AutomationService.delete_rule(id)
    flash(msg, 'success' if success else 'danger')
    return redirect(url_for('automation.index'))
