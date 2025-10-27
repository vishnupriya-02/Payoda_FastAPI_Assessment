# app/routers/auth.py (Updated for JSON Body)
from fastapi import APIRouter, Depends, HTTPException, status, Body
from pydantic import BaseModel
from app.core.security import Token, authenticate_user, create_access_token
from app.core.config import settings
from datetime import timedelta

router = APIRouter(prefix="/auth", tags=["auth"])

class LoginRequest(BaseModel):
    username: str
    password: str

@router.post("/login", response_model=Token)
def login(login_data: LoginRequest = Body(...)):
    """
    Authenticate user and return JWT token.
    Hardcoded credentials: username='admin', password='secret'
    """
    username = login_data.username
    password = login_data.password
    if not authenticate_user(username, password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}