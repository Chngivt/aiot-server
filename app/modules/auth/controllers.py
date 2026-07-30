from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from app.modules.auth.services import AuthService

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data or not data.get('username') or not data.get('password'):
        return jsonify({"msg": "Vui lòng cung cấp username và password"}), 400

    success, message, result = AuthService.login(data['username'], data['password'])
    if success:
        return jsonify({"msg": message, "data": result}), 200
    return jsonify({"msg": message}), 401

@auth_bp.route('/logout', methods=['POST'])
@jwt_required()
def logout():
    jti = get_jwt()["jti"]
    success = AuthService.logout(jti)
    if success:
        return jsonify({"msg": "Đăng xuất thành công"}), 200
    return jsonify({"msg": "Lỗi khi đăng xuất"}), 500

@auth_bp.route('/profile', methods=['GET'])
@jwt_required()
def profile():
    """Lấy thông tin user hiện tại (Dùng để test token)"""
    current_user_id = get_jwt_identity()
    claims = get_jwt()
    return jsonify({
        "user_id": current_user_id,
        "role": claims.get('role')
    }), 200