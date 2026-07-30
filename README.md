# Enterprise AIoT Server

Hệ thống quản lý thiết bị IoT và tự động hóa theo chuẩn doanh nghiệp.
Phát triển bằng Python 3.12, Flask, PostgreSQL và MQTT.

## Yêu cầu
- Python >= 3.12
- PostgreSQL
- MQTT Broker (Mosquitto / EMQX)

## Thiết lập môi trường
1. Tạo môi trường ảo: `python -m venv venv`
2. Kích hoạt môi trường: `source venv/bin/activate` (Linux/Mac) hoặc `venv\Scripts\activate` (Windows)
3. Cài đặt thư viện: `pip install -r requirements.txt`
4. Cấu hình file `.env` (tạo từ `.env.example`)
5. Chạy server: `python run.py`
