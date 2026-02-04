from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
import uuid
import time
import jwt

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Simple in-memory storage
users_db = {}

# Secret key for JWT (in production, use a strong secret)
SECRET_KEY = "your-super-secret-key-change-in-production"

# API Documentation HTML
API_DOCS_HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>Todo Chatbot API Documentation</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background-color: #f5f5f5; }
        .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        h1, h2 { color: #333; }
        .endpoint { background: #f9f9f9; padding: 15px; margin: 10px 0; border-radius: 4px; border-left: 4px solid #4CAF50; }
        .method { display: inline-block; padding: 2px 8px; border-radius: 4px; color: white; font-weight: bold; margin-right: 10px; }
        .get { background-color: #2196F3; }
        .post { background-color: #4CAF50; }
        code { background: #eee; padding: 2px 4px; border-radius: 3px; }
        pre { background: #eee; padding: 10px; border-radius: 4px; overflow-x: auto; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Todo Chatbot API Documentation</h1>
        <p>Welcome to the Todo Chatbot API. This API provides authentication endpoints for the Todo Chatbot application.</p>
        
        <h2>Base URL</h2>
        <p><code>http://localhost:8000</code></p>
        
        <h2>Authentication Endpoints</h2>
        
        <div class="endpoint">
            <div>
                <span class="method get">GET</span>
                <strong>/</strong>
            </div>
            <p>Returns a welcome message and API version.</p>
            <h4>Response:</h4>
            <pre>{
  "message": "Welcome to the Todo Chatbot API",
  "version": "1.0.0"
}</pre>
        </div>
        
        <div class="endpoint">
            <div>
                <span class="method get">GET</span>
                <strong>/health</strong>
            </div>
            <p>Health check endpoint to verify the API is running.</p>
            <h4>Response:</h4>
            <pre>{
  "status": "healthy",
  "version": "1.0.0"
}</pre>
        </div>
        
        <div class="endpoint">
            <div>
                <span class="method post">POST</span>
                <strong>/auth/register</strong>
            </div>
            <p>Register a new user account.</p>
            <h4>Request Body:</h4>
            <pre>{
  "email": "user@example.com",
  "password": "securepassword",
  "first_name": "John",
  "last_name": "Doe"
}</pre>
            <h4>Response:</h4>
            <pre>{
  "id": "unique-user-id",
  "email": "user@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "is_active": true,
  "password": "securepassword"
}</pre>
        </div>
        
        <div class="endpoint">
            <div>
                <span class="method post">POST</span>
                <strong>/auth/login</strong>
            </div>
            <p>Login to an existing account.</p>
            <h4>Request Body:</h4>
            <pre>{
  "email": "user@example.com",
  "password": "securepassword"
}</pre>
            <h4>Response:</h4>
            <pre>{
  "access_token": "jwt-token-string",
  "token_type": "bearer"
}</pre>
        </div>
        
        <h2>Example Usage</h2>
        <p>Register a new user:</p>
        <pre>curl -X POST http://localhost:8000/auth/register \\
  -H "Content-Type: application/json" \\
  -d '{"email":"test@example.com","password":"password123","first_name":"Test","last_name":"User"}'</pre>
        
        <p>Login with registered user:</p>
        <pre>curl -X POST http://localhost:8000/auth/login \\
  -H "Content-Type: application/json" \\
  -d '{"email":"test@example.com","password":"password123"}'</pre>
    </div>
</body>
</html>
'''

@app.route('/')
def home():
    return jsonify({"message": "Welcome to the Todo Chatbot API", "version": "1.0.0"})

@app.route('/docs')
def docs():
    return render_template_string(API_DOCS_HTML)

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "version": "1.0.0"})

@app.route('/auth/register', methods=['POST'])
def register():
    data = request.get_json()
    
    email = data.get('email')
    password = data.get('password')
    
    if not email or not password:
        return jsonify({"detail": "Email and password are required"}), 400
    
    if email in users_db:
        return jsonify({"detail": "User with this email already exists"}), 409
    
    user_id = str(uuid.uuid4())
    users_db[email] = {
        "id": user_id,
        "email": email,
        "password": password,  # In a real app, this would be hashed
        "first_name": data.get('first_name', ''),
        "last_name": data.get('last_name', ''),
        "is_active": True
    }
    
    return jsonify(users_db[email]), 200

@app.route('/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    
    email = data.get('email')
    password = data.get('password')
    
    if not email or not password:
        return jsonify({"detail": "Email and password are required"}), 400
    
    if email not in users_db:
        return jsonify({"detail": "Incorrect email or password"}), 401
    
    stored_user = users_db[email]
    if password != stored_user["password"]:
        return jsonify({"detail": "Incorrect email or password"}), 401
    
    # Create a simple JWT token
    token_payload = {
        "sub": email,
        "user_id": stored_user["id"],
        "exp": time.time() + 3600  # Token expires in 1 hour
    }
    
    access_token = jwt.encode(token_payload, SECRET_KEY, algorithm="HS256")
    
    return jsonify({
        "access_token": access_token,
        "token_type": "bearer"
    }), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)