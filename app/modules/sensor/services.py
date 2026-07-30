import logging
from typing import Dict, Any, Tuple
from app.modules.sensor.models import Sensor, SensorData
from app.modules.sensor.repositories import SensorRepository, SensorTypeRepository
from app.modules.device.repositories import DeviceRepository

class SensorService:
    @staticmethod
    def get_sensors(page: int = 1, per_page: int = 10, search: str = "") -> Any:
        return SensorRepository.get_all_paginated(page, per_page, search)
        
    @staticmethod
    def get_form_dependencies():
        # Lấy danh sách loại cảm biến và thiết bị để hiển thị trên Form
        from app.modules.device.models import Device
        types = SensorTypeRepository.get_all()
        devices = Device.query.all()
        return types, devices
        
    @staticmethod
    def create_sensor(data: Dict[str, Any]) -> Tuple[bool, str]:
        try:
            new_sensor = Sensor(
                name=data.get('name'),
                device_id=data.get('device_id'),
                type_id=data.get('type_id')
            )
            SensorRepository.create(new_sensor)
            return True, "Thêm cảm biến thành công."
        except Exception as e:
            logging.error(f"Lỗi thêm cảm biến: {e}")
            return False, "Lỗi hệ thống khi thêm cảm biến."
            
    @staticmethod
    def update_sensor(sensor_id: int, data: Dict[str, Any]) -> Tuple[bool, str]:
        sensor = SensorRepository.get_by_id(sensor_id)
        if not sensor: return False, "Không tìm thấy cảm biến."
        try:
            sensor.name = data.get('name', sensor.name)
            sensor.device_id = data.get('device_id', sensor.device_id)
            sensor.type_id = data.get('type_id', sensor.type_id)
            SensorRepository.update(sensor)
            return True, "Cập nhật cảm biến thành công."
        except Exception as e:
            logging.error(f"Lỗi cập nhật cảm biến: {e}")
            return False, "Lỗi hệ thống khi cập nhật."

    @staticmethod
    def delete_sensor(sensor_id: int) -> Tuple[bool, str]:
        sensor = SensorRepository.get_by_id(sensor_id)
        if not sensor: return False, "Không tìm thấy cảm biến."
        try:
            SensorRepository.delete(sensor)
            return True, "Xóa cảm biến thành công."
        except Exception as e:
            logging.error(f"Lỗi xóa cảm biến: {e}")
            return False, "Lỗi hệ thống khi xóa."

    @staticmethod
    def get_chart_data(sensor_id: int) -> Dict[str, Any]:
        records = SensorRepository.get_sensor_data(sensor_id, limit=30)
        # Sắp xếp lại theo thời gian tăng dần để vẽ biểu đồ
        records.reverse() 
        return {
            "labels": [r.timestamp.strftime('%H:%M:%S') for r in records],
            "values": [r.value for r in records]
        }
