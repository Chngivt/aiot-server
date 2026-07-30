import os
from app import create_app
from app.extensions import db
from app.modules.auth.models import Role, User

app = create_app(os.getenv('FLASK_ENV', 'dev'))

with app.app_context():
    # Tạo tất cả các bảng
    db.create_all()
    print("Đã tạo cấu trúc Database!")

    # Seed Role
    admin_role = Role.query.filter_by(name='admin').first()
    if not admin_role:
        admin_role = Role(name='admin')
        user_role = Role(name='user')
        db.session.add_all([admin_role, user_role])
        db.session.commit()
        print("Đã tạo Role: admin, user")

    # Seed User Admin
    if not User.query.filter_by(username='admin').first():
        admin_user = User(username='admin', role_id=admin_role.id)
        admin_user.set_password('admin123')
        db.session.add(admin_user)
        db.session.commit()
        print("Đã tạo tài khoản Admin - Username: admin / Password: admin123")