import json
import logging
from datetime import datetime
from app.extensions import mqtt, db, socketio
from app.modules.device.models import Device
from app.modules.sensor.models import Sensor, SensorData

@mqtt.on_connect()
def handle_connect(client, userdata, flags, rc):
    if rc == 0:
        logging.info("Kết nối MQTT Broker thành công!")
        mqtt.subscribe('#')
    else:
        logging.error(f"Lỗi kết nối MQTT Broker, mã lỗi: {rc}")

@mqtt.on_message()
def handle_message(client, userdata, message):
    topic = message.topic
    payload = message.payload.decode('utf-8')
    logging.info(f"MQTT Nhận - Topic: {topic} | Payload: {payload}")
    
    with mqtt.app.app_context():
        try:
            device = Device.query.filter_by(mqtt_topic=topic).first()
            if device:
                if device.status != 'online':
                    device.status = 'online'
                    db.session.commit()
                    
                data = json.loads(payload)
                
                # Gói dữ liệu để đẩy lên Web Realtime qua WebSockets
                realtime_payload = {
                    "device_name": device.name,
                    "timestamp": datetime.utcnow().strftime('%H:%M:%S')
                }
                
                for key, value in data.items():
                    sensor = Sensor.query.filter(
                        Sensor.device_id == device.id,
                        Sensor.name.ilike(f"%{key}%")
                    ).first()
                    
                    if sensor:
                        new_data = SensorData(sensor_id=sensor.id, value=float(value))
                        db.session.add(new_data)
                        realtime_payload[key] = float(value)
                
                db.session.commit()
                
                # Bắn sự kiện 'dht11_data' tới tất cả client đang mở trang Web
                socketio.emit('dht11_data', realtime_payload)
                
        except Exception as e:
            pass
