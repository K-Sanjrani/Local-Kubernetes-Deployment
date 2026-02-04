import sys
import os
sys.path.insert(0, os.path.join(os.getcwd(), '.'))

from src.main import app
import uvicorn

if __name__ == "__main__":
    print("Starting server on http://127.0.0.1:8001")
    print("Press Ctrl+C to stop the server")
    try:
        uvicorn.run(
            app,
            host="127.0.0.1",
            port=8001,
            reload=False,
            log_level="info"
        )
    except KeyboardInterrupt:
        print("\nServer stopped.")