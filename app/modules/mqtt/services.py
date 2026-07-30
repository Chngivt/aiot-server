import logging
from app.extensions import mqtt

class MqttService:
    @staticmethod
    def publish(topic: str, payload: str, qos: int = 0) -> bool:
        try:
            mqtt.publish(topic, payload, qos=qos)
            logging.info(f"Đã gửi lệnh MQTT -> Topic: {topic} | Payload: {payload}")
            return True
        except Exception as e:
            logging.error(f"Lỗi khi gửi lệnh MQTT: {e}")
            return False
