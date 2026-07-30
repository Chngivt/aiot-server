import logging
from typing import Tuple, Dict, Any
from flask_jwt_extended import create_access_token
from app.modules.auth.repositories import UserRepository
from app.modules.auth.models import TokenBlocklist
from app.extensions import db

class AuthService:
    @staticmethod
    def login(username: str, password: str) -> Tuple[bool, str, Dict[str, Any]]:
        try:
            user = UserRepository.get_by_username(username)
            if not user or not user.check_password(password):
                return False, "Sai tài khoản hoặc mật khẩu", {}
            
            if not user.is_active:
                return False, "Tài khoản đang bị khóa", {}

            # Tạo JWT, đính kèm Role vào token
            access_token = create_access_token(
                identity=str(user.id),
                additional_claims={"role": user.role.name}
            )
            return True, "Đăng nhập thành công", {"access_token": access_token}
        except Exception as e:
            logging.error(f"Lỗi hệ thống khi login: {e}")
            return False, "Lỗi hệ thống", {}

    @staticmethod
    def logout(jti: str) -> bool:
        try:
            db.session.add(TokenBlocklist(jti=jti))
            db.session.commit()
            return True
        except Exception as e:
            logging.error(f"Lỗi hệ thống khi logout: {e}")
            db.session.rollback()
            return False