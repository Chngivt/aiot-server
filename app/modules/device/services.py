import logging
import json
from typing import Dict, Any, Tuple
from app.extensions import db
from app.modules.device.models import Device, DeviceLog
from app.modules.device.repositories import DeviceRepository, DeviceTypeRepository
from app.modules.mqtt.services import MqttService

class DeviceService:
    @staticmethod
    def get_devices(page: int = 1, per_page: int = 10, search: str = "") -> Any:
        return DeviceRepository.get_all_paginated(page, per_page, search)
        
    @staticmethod
    def get_device_types():
        return DeviceTypeRepository.get_all()
        
    @staticmethod
    def create_device(data: Dict[str, Any]) -> Tuple[bool, str]:
        try:
            new_device = Device(
                name=data.get('name'),
                mqtt_topic=data.get('mqtt_topic'),
                type_id=data.get('type_id'),
                status='offline'
            )
            DeviceRepository.create(new_device)
            return True, "Thêm thiết bị thành công."
        except Exception as e:
            logging.error(f"Lỗi thêm thiết bị: {e}")
            return False, "Không thể thêm thiết bị. Kiểm tra lại MQTT Topic (có thể bị trùng)."
            
    @staticmethod
    def update_device(device_id: int, data: Dict[str, Any]) -> Tuple[bool, str]:
        device = DeviceRepository.get_by_id(device_id)
        if not device: return False, "Không tìm thấy thiết bị."
        try:
            device.name = data.get('name', device.name)
            device.mqtt_topic = data.get('mqtt_topic', device.mqtt_topic)
            device.type_id = data.get('type_id', device.type_id)
            DeviceRepository.update(device)
            return True, "Cập nhật thành công."
        except Exception as e:
            logging.error(f"Lỗi cập nhật thiết bị: {e}")
            return False, "Lỗi cập nhật. MQTT Topic có thể bị trùng."

    @staticmethod
    def delete_device(device_id: int) -> Tuple[bool, str]:
        device = DeviceRepository.get_by_id(device_id)
        if not device: return False, "Không tìm thấy thiết bị."
        try:
            DeviceRepository.delete(device)
            return True, "Xóa thiết bị thành công."
        except Exception as e:
            logging.error(f"Lỗi xóa thiết bị: {e}")
            return False, "Lỗi hệ thống khi xóa."
            
    @staticmethod
    def control_device(device_id: int, action: str) -> Tuple[bool, str]:
        device = DeviceRepository.get_by_id(device_id)
        if not device: return False, "Không tìm thấy thiết bị."
        
        # Publish lệnh MQTT vào sub-topic /control
        topic = f"{device.mqtt_topic}/control"
        payload = json.dumps({"device": "led", "state": action.upper()})
        success = MqttService.publish(topic, payload)
        
        if success:
            # Lưu lịch sử (Dashboard điều khiển -> Lưu Database)
            log = DeviceLog(device_id=device.id, action=f"Turn {action.upper()} LED", status="Success")
            db.session.add(log)
            db.session.commit()
            return True, f"Đã gửi lệnh {action.upper()} tới {device.name}"
        return False, "Lỗi khi gửi lệnh qua MQTT"
        
    @staticmethod
    def get_recent_logs(limit: int = 5):
        return DeviceLog.query.order_by(DeviceLog.created_at.desc()).limit(limit).all()
