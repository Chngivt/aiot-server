import logging
from typing import Dict, Any, Tuple
from app.extensions import db
from app.modules.auth.models import User, Role

class UserService:
    @staticmethod
    def get_all_users():
        return User.query.all()
        
    @staticmethod
    def get_all_roles():
        return Role.query.all()

    @staticmethod
    def update_user_role(user_id: int, role_id: int) -> Tuple[bool, str]:
        user = db.session.get(User, user_id)
        if not user:
            return False, "Không tìm thấy người dùng."
        try:
            user.role_id = role_id
            db.session.commit()
            return True, "Cập nhật quyền người dùng thành công."
        except Exception as e:
            logging.error(f"Lỗi cập nhật quyền: {e}")
            return False, "Lỗi hệ thống khi cập nhật quyền."

    @staticmethod
    def delete_user(user_id: int) -> Tuple[bool, str]:
        user = db.session.get(User, user_id)
        if not user:
            return False, "Không tìm thấy người dùng."
        try:
            db.session.delete(user)
            db.session.commit()
            return True, "Xóa người dùng thành công."
        except Exception as e:
            logging.error(f"Lỗi xóa người dùng: {e}")
            return False, "Không thể xóa người dùng này."
