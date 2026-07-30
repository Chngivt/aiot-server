import time
import json
import random
import paho.mqtt.client as mqtt

# Thay đổi các thông số này nếu cần
BROKER = "localhost"
PORT = 1883
TOPIC = "home/test_esp" # Khớp với topic của Test ESP32 trong file seed.py

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Đã kết nối thành công tới MQTT Broker!")
    else:
        print(f"Lỗi kết nối MQTT, mã lỗi: {rc}")

client = mqtt.Client("ESP32_Mock_Device")
client.on_connect = on_connect

try:
    client.connect(BROKER, PORT, 60)
    client.loop_start()
    
    print(f"Bắt đầu chạy ESP32 Mock - Publish vào topic: {TOPIC}")
    print("Nhấn Ctrl+C để dừng...")
    
    while True:
        # Sinh dữ liệu ngẫu nhiên
        temp = round(random.uniform(25.0, 35.0), 1)
        hum = round(random.uniform(50.0, 80.0), 1)
        
        # 'Temp' sẽ khớp với cảm biến 'Demo DHT11 Temp' có sẵn trong DB
        payload = json.dumps({
            "Temp": temp,
            "Hum": hum
        })
        
        client.publish(TOPIC, payload)
        print(f"Đã gửi -> {TOPIC}: {payload}")
        
        # Dừng 5 giây giữa các lần gửi
        time.sleep(5)
        
except KeyboardInterrupt:
    print("\nĐã dừng ESP32 Mock.")
    client.loop_stop()
    client.disconnect()
except Exception as e:
    print(f"Lỗi không thể kết nối tới Broker: {e}")
    print("Vui lòng đảm bảo phần mềm Mosquitto hoặc EMQX đang chạy ở localhost:1883!")
