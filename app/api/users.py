from fastapi import APIRouter, Depends, HTTPException
from jose import jwt
from app.config import settings
from app.db_init import SessionLocal
from app.models import User

router = APIRouter()

def get_current_user(token: str = None):
    # Simplified for scaffold. Replace with OAuth2PasswordBearer in real app.
    if not token:
        raise HTTPException(status_code=401, detail='Token required')
    try:
        data = jwt.decode(token, settings.JWT_SECRET, algorithms=['HS256'])
        email = data.get('sub')
    except Exception:
        raise HTTPException(status_code=401, detail='Invalid token')
    db = SessionLocal()
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise HTTPException(status_code=401, detail='User not found')
    return user

@router.get('/me')
def me(user = Depends(get_current_user)):
    return {'email': user.email, 'id': user.id}
