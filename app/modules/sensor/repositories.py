from typing import Optional, List
from sqlalchemy import or_
from app.extensions import db
from app.modules.sensor.models import Sensor, SensorType, SensorData
from app.modules.device.models import Device

class SensorRepository:
    @staticmethod
    def get_all_paginated(page: int, per_page: int, search: str = ""):
        query = Sensor.query
        if search:
            query = query.filter(Sensor.name.ilike(f"%{search}%"))
        return query.order_by(Sensor.created_at.desc()).paginate(page=page, per_page=per_page, error_out=False)

    @staticmethod
    def create(sensor: Sensor) -> Sensor:
        db.session.add(sensor)
        db.session.commit()
        return sensor

    @staticmethod
    def update(sensor: Sensor) -> Sensor:
        db.session.commit()
        return sensor

    @staticmethod
    def delete(sensor: Sensor) -> None:
        db.session.delete(sensor)
        db.session.commit()
        
    @staticmethod
    def get_by_id(sensor_id: int) -> Optional[Sensor]:
        return db.session.get(Sensor, sensor_id)

    @staticmethod
    def get_sensor_data(sensor_id: int, limit: int = 20) -> List[SensorData]:
        return SensorData.query.filter_by(sensor_id=sensor_id).order_by(SensorData.timestamp.desc()).limit(limit).all()

class SensorTypeRepository:
    @staticmethod
    def get_all():
        return SensorType.query.all()
