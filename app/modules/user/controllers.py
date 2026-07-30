from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.modules.user.services import UserService

user_bp = Blueprint('user', __name__, url_prefix='/users')

@user_bp.route('/')
def index():
    users = UserService.get_all_users()
    roles = UserService.get_all_roles()
    return render_template('user/index.html', users=users, roles=roles)

@user_bp.route('/update_role/<int:id>', methods=['POST'])
def update_role(id):
    role_id = request.form.get('role_id')
    success, msg = UserService.update_user_role(id, int(role_id))
    flash(msg, 'success' if success else 'danger')
    return redirect(url_for('user.index'))

@user_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    success, msg = UserService.delete_user(id)
    flash(msg, 'success' if success else 'danger')
    return redirect(url_for('user.index'))
