import json
import logging
from app.extensions import mqtt, db
from app.modules.device.models import Device
from app.modules.sensor.models import Sensor, SensorData

@mqtt.on_connect()
def handle_connect(client, userdata, flags, rc):
    if rc == 0:
        logging.info("Kết nối MQTT Broker thành công!")
        # Subscribe wildcard '#' để lắng nghe mọi topic, phục vụ Auto Reconnect & Topic Manager
        mqtt.subscribe('#')
        logging.info("Đã Subscribe global topic '#'")
    else:
        logging.error(f"Lỗi kết nối MQTT Broker, mã lỗi: {rc}")

@mqtt.on_message()
def handle_message(client, userdata, message):
    topic = message.topic
    payload = message.payload.decode('utf-8')
    logging.info(f"MQTT Nhận - Topic: {topic} | Payload: {payload}")
    
    # Cần gọi app_context() vì callback chạy trên thread nền của MQTT
    with mqtt.app.app_context():
        try:
            # Tra cứu Topic Manager: Tìm thiết bị có topic tương ứng
            device = Device.query.filter_by(mqtt_topic=topic).first()
            if device:
                # Cập nhật trạng thái thành 'online'
                if device.status != 'online':
                    device.status = 'online'
                    db.session.commit()
                    
                # Xử lý dữ liệu JSON (VD: {"Temp": 25.5, "Hum": 60})
                data = json.loads(payload)
                for key, value in data.items():
                    # Tìm sensor của thiết bị này dựa trên tên key (LIKE '%Temp%')
                    sensor = Sensor.query.filter(
                        Sensor.device_id == device.id,
                        Sensor.name.ilike(f"%{key}%")
                    ).first()
                    
                    if sensor:
                        new_data = SensorData(sensor_id=sensor.id, value=float(value))
                        db.session.add(new_data)
                
                db.session.commit()
                logging.info(f"Đã lưu dữ liệu cảm biến cho thiết bị: {device.name}")
        except json.JSONDecodeError:
            pass # Bỏ qua nếu payload không phải là JSON (thường là lệnh string đơn giản)
        except Exception as e:
            logging.error(f"Lỗi xử lý message MQTT: {e}")
            db.session.rollback()
