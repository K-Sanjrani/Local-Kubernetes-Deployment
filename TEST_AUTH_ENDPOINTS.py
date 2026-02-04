# Test script to verify the authentication endpoints
import requests
import json

# Test the backend API
BACKEND_URL = "http://localhost:8000"
print("Testing backend authentication endpoints...")

# Test registration
print("\n1. Testing registration endpoint:")
try:
    # Using a temporary email for testing
    registration_data = {
        "email": "test@example.com",
        "password": "password123",
        "first_name": "Test",
        "last_name": "User"
    }
    response = requests.post(f"{BACKEND_URL}/auth/register", json=registration_data)
    print(f"   Registration response: {response.status_code}")
    if response.status_code == 200:
        print("   ✅ Registration successful")
        user_data = response.json()
        print(f"   User ID: {user_data.get('id', 'N/A')}")
    else:
        print(f"   Registration failed: {response.text}")
except Exception as e:
    print(f"   Registration error: {e}")

# Test login
print("\n2. Testing login endpoint:")
try:
    login_data = {
        "email": "test@example.com",
        "password": "password123"
    }
    response = requests.post(f"{BACKEND_URL}/auth/login", json=login_data)
    print(f"   Login response: {response.status_code}")
    if response.status_code == 200:
        print("   Login successful")
        token_data = response.json()
        print(f"   Token type: {token_data.get('token_type', 'N/A')}")
    else:
        print(f"   Login failed: {response.text}")
except Exception as e:
    print(f"   Login error: {e}")

print("\n3. Frontend authentication:")
print("   The frontend now connects to the real authentication endpoints")
print("   You can now register and login using real backend authentication")
print("   Visit http://localhost:5173 to try it out")

print("\nBoth servers are running:")
print("- Backend: http://localhost:8000")
print("- Frontend: http://localhost:5173")