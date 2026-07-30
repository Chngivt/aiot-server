from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from flask_mqtt import Mqtt
from flask_socketio import SocketIO

db = SQLAlchemy()
migrate = Migrate()
jwt = JWTManager()
mqtt = Mqtt()
socketio = SocketIO(cors_allowed_origins="*")

@jwt.token_in_blocklist_loader
def check_if_token_revoked(jwt_header, jwt_payload: dict) -> bool:
    jti = jwt_payload["jti"]
    from app.modules.auth.models import TokenBlocklist
    token = db.session.query(TokenBlocklist.id).filter_by(jti=jti).scalar()
    return token is not None
