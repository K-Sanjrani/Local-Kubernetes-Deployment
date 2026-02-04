from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import Annotated
from ..db.database import get_session
from ..models.user import UserCreate, User as UserModel
from ..models.schemas import Token
from ..services.user_service import create_user, authenticate_user
from ..services.auth_service import create_access_token

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=UserModel)
def register_user(user: UserCreate, session: Session = Depends(get_session)):
    """Register a new user"""
    try:
        print(f"DEBUG: Received registration request for email: {user.email}")
        print(f"DEBUG: Password length: {len(user.password)}")
        db_user = create_user(session=session, user_create=user)
        return db_user
    except HTTPException as e:
        print(f"DEBUG: HTTPException caught: {e.detail}")
        raise e
    except Exception as e:
        print(f"DEBUG: Generic exception caught: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred during registration: {str(e)}"
        )

@router.post("/login", response_model=Token)
def login_user(user_credentials: UserCreate, session: Session = Depends(get_session)):
    """Login a user and return access token"""
    user = authenticate_user(
        session=session,
        email=user_credentials.email,
        password=user_credentials.password
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token_expires = timedelta(minutes=30)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )

    return {"access_token": access_token, "token_type": "bearer"}