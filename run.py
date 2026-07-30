import os
import sys
from app import create_app

# Đọc cấu hình môi trường từ biến môi trường, mặc định là 'dev'
env = os.getenv('FLASK_ENV', 'dev')

try:
    # Khởi tạo app
    app = create_app(env)
except Exception as e:
    print(f"Failed to create application instance. Error: {e}")
    sys.exit(1)

if __name__ == '__main__':
    try:
        app.logger.info("Starting AIoT Server development environment...")
        # Sử dụng reloader và debugger trong môi trường dev
        app.run(host='0.0.0.0', port=5000, use_reloader=True)
    except KeyboardInterrupt:
        app.logger.info("Server is shutting down gracefully...")
    except Exception as e:
        app.logger.error(f"Server crashed: {str(e)}")
        sys.exit(1)
