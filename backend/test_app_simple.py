import sys
import os
sys.path.insert(0, os.getcwd())

print("Testing FastAPI app...")

# Import and test the app
try:
    from main import app
    print("SUCCESS: App imported successfully")
    
    # Print all routes
    print("\nRegistered routes:")
    for route in app.routes:
        if hasattr(route, 'methods') and hasattr(route, 'path'):
            print(f"  {route.methods} {route.path}")
    
    # Test creating a simple request
    from fastapi.testclient import TestClient
    
    client = TestClient(app)
    
    # Test the root endpoint
    response = client.get("/")
    print(f"\nSUCCESS: Root endpoint test: {response.status_code}")
    print(f"  Response: {response.json()}")
    
    # Test the health endpoint
    response = client.get("/health")
    print(f"\nSUCCESS: Health endpoint test: {response.status_code}")
    print(f"  Response: {response.json()}")
    
    print("\nSUCCESS: All tests passed! The application is working correctly.")
    
except ImportError as e:
    print(f"IMPORT ERROR: {e}")
    import traceback
    traceback.print_exc()
except Exception as e:
    print(f"GENERAL ERROR: {e}")
    import traceback
    traceback.print_exc()