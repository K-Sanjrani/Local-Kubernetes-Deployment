# Test script to verify the registration and login process
import requests
import json

# Test the backend API
BACKEND_URL = "http://localhost:8000"
print("Testing registration and login process...")

# Test registration
print("\n1. Testing registration:")
try:
    # Using a temporary email for testing
    registration_data = {
        "email": "testuser@example.com",
        "password": "password123",
        "first_name": "Test",
        "last_name": "User"
    }
    response = requests.post(f"{BACKEND_URL}/auth/register", json=registration_data)
    print(f"   Registration response: {response.status_code}")
    if response.status_code == 200:
        print("   Registration successful")
        user_data = response.json()
        print(f"   User ID: {user_data.get('id', 'N/A')}")
        print(f"   Email: {user_data.get('email', 'N/A')}")
    else:
        print(f"   Registration failed: {response.text}")
except Exception as e:
    print(f"   Registration error: {e}")

# Test login
print("\n2. Testing login:")
try:
    login_data = {
        "email": "testuser@example.com",
        "password": "password123"
    }
    response = requests.post(f"{BACKEND_URL}/auth/login", json=login_data)
    print(f"   Login response: {response.status_code}")
    if response.status_code == 200:
        print("   Login successful")
        token_data = response.json()
        print(f"   Token type: {token_data.get('token_type', 'N/A')}")
        print(f"   Access token received (length: {len(token_data.get('access_token', ''))})")
    else:
        print(f"   Login failed: {response.text}")
except Exception as e:
    print(f"   Login error: {e}")

print("\n3. Verification:")
print("   If both registration and login were successful, the authentication system is working properly.")
print("   You should now be able to register and log in through the frontend at http://localhost:5173")