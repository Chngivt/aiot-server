from typing import Optional
from sqlalchemy import or_
from app.extensions import db
from app.modules.device.models import Device, DeviceType

class DeviceRepository:
    @staticmethod
    def get_all_paginated(page: int, per_page: int, search: str = ""):
        query = Device.query
        if search:
            query = query.filter(or_(
                Device.name.ilike(f"%{search}%"),
                Device.mqtt_topic.ilike(f"%{search}%")
            ))
        return query.order_by(Device.created_at.desc()).paginate(page=page, per_page=per_page, error_out=False)

    @staticmethod
    def create(device: Device) -> Device:
        db.session.add(device)
        db.session.commit()
        return device

    @staticmethod
    def update(device: Device) -> Device:
        db.session.commit()
        return device

    @staticmethod
    def delete(device: Device) -> None:
        db.session.delete(device)
        db.session.commit()
        
    @staticmethod
    def get_by_id(device_id: int) -> Optional[Device]:
        return db.session.get(Device, device_id)

class DeviceTypeRepository:
    @staticmethod
    def get_all():
        return DeviceType.query.all()
