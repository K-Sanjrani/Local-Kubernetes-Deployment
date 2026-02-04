import sys
import os
sys.path.insert(0, os.getcwd())

print("Starting Todo Management System...")

# Import the app
try:
    from main import app
    print("✓ Main app imported successfully")
except Exception as e:
    print(f"✗ Error importing main app: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Check routes
print("\nAvailable routes:")
for route in app.routes:
    if hasattr(route, 'methods') and hasattr(route, 'path'):
        print(f"  {route.methods} {route.path}")

# Try to start the server
try:
    import uvicorn
    print("\n✓ Uvicorn imported successfully")
    print("Starting server on port 8012...")
    uvicorn.run(app, host="127.0.0.1", port=8012, log_level="info")
except Exception as e:
    print(f"✗ Error starting server: {e}")
    import traceback
    traceback.print_exc()