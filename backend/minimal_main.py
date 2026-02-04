from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Todo Management API - Minimal",
    version="1.0.0",
    description="Minimal Todo management API with authentication"
)

# Add CORS middleware to allow requests from the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Simple in-memory user storage for testing
fake_users_db = {}

from fastapi import HTTPException, status
from pydantic import BaseModel
from typing import Optional
import uuid
import time
import jwt

# Define the models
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
    """Register a new user"""
    try:
        # Check if user already exists
        if user.email in fake_users_db:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="User with this email already exists"
            )
        
        # Create new user
        user_id = str(uuid.uuid4())
        fake_users_db[user.email] = {
            "id": user_id,
            "email": user.email,
            "password": user.password,  # In a real app, this would be hashed
            "first_name": user.first_name,
            "last_name": user.last_name,
            "is_active": True
        }
        
        return User(**fake_users_db[user.email])
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred during registration: {str(e)}"
        )

@app.post("/auth/login", response_model=Token)
def login_user(user_credentials: UserCreate):
    """Login a user and return access token"""
    # Check if user exists in our fake db
    if user_credentials.email not in fake_users_db:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Check if password matches
    stored_user = fake_users_db[user_credentials.email]
    if user_credentials.password != stored_user["password"]:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Create a simple token
    SECRET_KEY = "your-secret-key-change-this-in-production"
    ALGORITHM = "HS256"
    
    token_data = {"sub": user_credentials.email, "exp": time.time() + 3600}
    access_token = jwt.encode(token_data, SECRET_KEY, algorithm=ALGORITHM)

    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/")
def read_root():
    return {"message": "Welcome to the Minimal Todo API", "version": "1.0.0"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "version": "1.0.0"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "minimal_main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )