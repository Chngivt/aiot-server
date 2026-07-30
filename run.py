import os
import sys
from app import create_app

env = os.getenv('FLASK_ENV', 'dev')

try:
    app = create_app(env)
except Exception as e:
    print(f"Failed to create application instance. Error: {e}")
    sys.exit(1)

if __name__ == '__main__':
    try:
        app.logger.info("Starting AIoT Server development environment...")
        app.run(host='0.0.0.0', port=5000, use_reloader=True)
    except KeyboardInterrupt:
        app.logger.info("Server is shutting down gracefully...")
    except Exception as e:
        app.logger.error(f"Server crashed: {str(e)}")
        sys.exit(1)
