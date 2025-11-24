from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, EmailStr
from passlib.hash import bcrypt
from app.db_init import SessionLocal
from app.models import User
from jose import jwt
from app.config import settings
from datetime import datetime, timedelta

router = APIRouter()

class RegisterSchema(BaseModel):
    email: EmailStr
    password: str

class LoginSchema(BaseModel):
    email: EmailStr
    password: str

def create_token(data: dict, expires_delta: int = 60*24):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=expires_delta)
    to_encode.update({"exp": expire.isoformat()})
    return jwt.encode(to_encode, settings.JWT_SECRET, algorithm="HS256")

@router.post('/register')
def register(payload: RegisterSchema):
    db = SessionLocal()
    existing = db.query(User).filter(User.email == payload.email).first()
    if existing:
        raise HTTPException(status_code=400, detail='User exists')
    user = User(email=payload.email, password_hash=bcrypt.hash(payload.password))
    db.add(user)
    db.commit()
    return {'msg':'registered'}

@router.post('/login')
def login(payload: LoginSchema):
    db = SessionLocal()
    user = db.query(User).filter(User.email == payload.email).first()
    if not user or not bcrypt.verify(payload.password, user.password_hash):
        raise HTTPException(status_code=401, detail='Invalid credentials')
    token = create_token({'sub': user.email})
    return {'access_token': token, 'token_type':'bearer'}
