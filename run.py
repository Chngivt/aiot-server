import os
import sys
from app import create_app
from app.extensions import socketio

env = os.getenv('FLASK_ENV', 'dev')

try:
    app = create_app(env)
except Exception as e:
    print(f"Failed to create application instance. Error: {e}")
    sys.exit(1)

if __name__ == '__main__':
    try:
        app.logger.info("Starting AIoT Server with SocketIO...")
        # Sử dụng socketio.run thay vì app.run
        socketio.run(app, host='0.0.0.0', port=5000, use_reloader=False)
    except KeyboardInterrupt:
        app.logger.info("Server is shutting down gracefully...")
    except Exception as e:
        app.logger.error(f"Server crashed: {str(e)}")
        sys.exit(1)
