import os
from app import create_app
from app.extensions import db
from app.modules.auth.models import Role, User
from app.modules.device.models import DeviceType

app = create_app(os.getenv('FLASK_ENV', 'dev'))

with app.app_context():
    db.create_all()
    print("Đã tạo cấu trúc Database!")

    # Seed Role & User
    admin_role = Role.query.filter_by(name='admin').first()
    if not admin_role:
        admin_role = Role(name='admin')
        user_role = Role(name='user')
        db.session.add_all([admin_role, user_role])
        db.session.commit()
        print("Đã tạo Role: admin, user")

    if not User.query.filter_by(username='admin').first():
        admin_user = User(username='admin', role_id=admin_role.id)
        admin_user.set_password('admin123')
        db.session.add(admin_user)
        db.session.commit()
        print("Đã tạo tài khoản Admin!")
        
    # Seed Device Types (Sprint 4)
    types = ['ESP32', 'STM32', 'Raspberry Pi', 'PLC', 'Camera AI']
    for t in types:
        if not DeviceType.query.filter_by(name=t).first():
            db.session.add(DeviceType(name=t, description=f'Thiết bị {t}'))
            print(f"Đã thêm loại thiết bị: {t}")
    db.session.commit()
