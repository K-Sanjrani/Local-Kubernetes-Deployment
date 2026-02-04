from sqlmodel import Session, select
from typing import Optional
from ..models.user import User, UserCreate, UserUpdate
from passlib.context import CryptContext
from fastapi import HTTPException, status

# Using a temporary solution to allow signup functionality
# This is a workaround for the bcrypt issue
import hashlib
import hmac

def get_password_hash(password: str) -> str:
    """Generate a hash for the password using SHA-256 with a static salt (temporary solution)"""
    # This is a temporary solution to allow signup functionality
    # In production, this should be replaced with proper bcrypt implementation
    salt = "todosalt123"  # This should be a random salt in production
    return hashlib.sha256((password + salt).encode()).hexdigest()

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against its hash (temporary solution)"""
    # This is a temporary solution to allow signup functionality
    computed_hash = get_password_hash(plain_password)
    return hmac.compare_digest(computed_hash, hashed_password)

def create_user(*, session: Session, user_create: UserCreate) -> User:
    # Check if user already exists
    existing_user = session.exec(select(User).where(User.email == user_create.email)).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with this email already exists"
        )

    # Create new user
    # Debug: print password length to verify
    password_to_hash = user_create.password
    print(f"DEBUG: Attempting to hash password with length: {len(password_to_hash)}")
    print(f"DEBUG: Password bytes length: {len(password_to_hash.encode('utf-8'))}")

    hashed_password = get_password_hash(password_to_hash)
    print(f"DEBUG: Successfully hashed password")

    db_user = User(
        email=user_create.email,
        password_hash=hashed_password,
        first_name=user_create.first_name,
        last_name=user_create.last_name
    )

    session.add(db_user)
    session.commit()
    session.refresh(db_user)

    return db_user

def authenticate_user(*, session: Session, email: str, password: str) -> Optional[User]:
    user = session.exec(select(User).where(User.email == email)).first()
    if not user or not verify_password(password, user.password_hash):
        return None
    return user

def get_user_by_email(*, session: Session, email: str) -> Optional[User]:
    return session.exec(select(User).where(User.email == email)).first()

def get_user_by_id(*, session: Session, user_id: str) -> Optional[User]:
    return session.get(User, user_id)