from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uuid
import time

app = FastAPI(
    title="Todo API - Ultra Minimal",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Simple in-memory storage
users_db = {}

class UserCreate(BaseModel):
    email: str
    password: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None

class User(BaseModel):
    id: str
    email: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    is_active: bool = True

class Token(BaseModel):
    access_token: str
    token_type: str

@app.post("/auth/register", response_model=User)
def register_user(user: UserCreate):
    if user.email in users_db:
        raise Exception("User already exists")
    
    user_id = str(uuid.uuid4())
    users_db[user.email] = {
        "id": user_id,
        "email": user.email,
        "password": user.password,
        "first_name": user.first_name,
        "last_name": user.last_name,
        "is_active": True
    }
    
    return User(**users_db[user.email])

@app.post("/auth/login", response_model=Token)
def login_user(user_credentials: UserCreate):
    if user_credentials.email not in users_db:
        raise Exception("Invalid credentials")
    
    stored_user = users_db[user_credentials.email]
    if user_credentials.password != stored_user["password"]:
        raise Exception("Invalid credentials")
    
    # Create a simple token (in practice, use proper JWT)
    token = f"fake-token-{user_credentials.email}-{int(time.time())}"
    
    return {"access_token": token, "token_type": "bearer"}

@app.get("/")
def read_root():
    return {"message": "Ultra Minimal Todo API", "version": "1.0.0"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")