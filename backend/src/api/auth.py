from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Optional
from sqlmodel import Session
from database.database import get_session
from models.user import User
from pydantic import BaseModel, validator
import uuid
import re
import hashlib
import secrets

router = APIRouter()
security = HTTPBearer()

# Request/Response models
class SignupRequest(BaseModel):
    email: str
    password: str

class SigninRequest(BaseModel):
    email: str
    password: str

class AuthResponse(BaseModel):
    user: dict
    token: str

# Mock Better Auth integration - in real implementation, this would connect to Better Auth
# For this implementation, we'll use a simple token system for demonstration


# In-memory storage for demo purposes - would be replaced with proper Better Auth integration
valid_tokens = set()

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against a hashed password"""
    # hashed_password is in format "salt:hash"
    salt, stored_hash = hashed_password.split(':')
    return hashlib.sha256(salt.encode() + plain_password.encode()).hexdigest() == stored_hash

def get_password_hash(password: str) -> str:
    """Hash a plain password with salt"""
    salt = secrets.token_hex(16)  # Generate a random salt
    pwdhash = hashlib.sha256(salt.encode() + password.encode()).hexdigest()
    return f"{salt}:{pwdhash}"

@router.post("/signup", response_model=AuthResponse)
async def signup(request: SignupRequest, session: Session = Depends(get_session)):
    # Validate email format
    email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(email_regex, request.email):
        raise HTTPException(status_code=400, detail="Invalid email format")

    # Validate password strength (at least 8 characters, max 72 for bcrypt)
    if len(request.password) < 8:
        raise HTTPException(status_code=400, detail="Password must be at least 8 characters long")
    if len(request.password.encode('utf-8')) > 72:
        raise HTTPException(status_code=400, detail="Password must be no more than 72 bytes long")

    # Check if user with this email already exists
    existing_user = session.query(User).filter(User.email == request.email).first()
    if existing_user:
        raise HTTPException(status_code=409, detail="User with this email already exists")

    # Hash the password
    hashed_password = get_password_hash(request.password)

    # In a real implementation, this would connect to Better Auth
    # For now, we'll create a mock user and token
    user_id = str(uuid.uuid4())
    new_user = User(id=user_id, email=request.email, password=hashed_password)
    session.add(new_user)
    session.commit()
    session.refresh(new_user)

    # Generate mock token
    token = str(uuid.uuid4())
    valid_tokens.add(token)

    return {"user": {"id": new_user.id, "email": new_user.email}, "token": token}


@router.post("/signin", response_model=AuthResponse)
async def signin(request: SigninRequest, session: Session = Depends(get_session)):
    # In a real implementation, this would connect to Better Auth
    # For now, we'll verify the user exists and the password is correct
    user = session.query(User).filter(User.email == request.email).first()
    if not user or not verify_password(request.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # Generate mock token
    token = str(uuid.uuid4())
    valid_tokens.add(token)

    return {"user": {"id": user.id, "email": user.email}, "token": token}


@router.post("/signout")
async def signout(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    if token in valid_tokens:
        valid_tokens.remove(token)
        return {"message": "Successfully signed out"}
    else:
        raise HTTPException(status_code=401, detail="Invalid token")


def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)) -> str:
    """Verify the token and return user ID"""
    token = credentials.credentials
    if token not in valid_tokens:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    # In a real implementation, this would return the user ID from Better Auth
    # For demo, we'll just return a placeholder
    return "demo_user_id"