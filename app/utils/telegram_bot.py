import os
import requests
import logging

def send_telegram_alert(message: str):
    bot_token = os.getenv('TELEGRAM_BOT_TOKEN')
    chat_id = os.getenv('TELEGRAM_CHAT_ID')
    
    if not bot_token or not chat_id:
        logging.warning("Telegram Bot Token hoặc Chat ID chưa được cấu hình trong file .env!")
        return False
        
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "Markdown"
    }
    
    try:
        response = requests.post(url, json=payload, timeout=5)
        if response.status_code == 200:
            logging.info("Đã gửi cảnh báo qua Telegram thành công!")
            return True
        else:
            logging.error(f"Lỗi gửi Telegram: {response.text}")
            return False
    except Exception as e:
        logging.error(f"Ngoại lệ khi gửi Telegram: {e}")
        return False
