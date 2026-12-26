from datetime import datetime, timedelta, timezone
import os
import jwt  # PyJWT
from pwdlib import PasswordHash
from app.config import settings

pwd_hasher = PasswordHash.recommended()
SECRET_KEY = settings.secret_key
ALGORITHM = "HS256"

def create_access_token(user_id: int, secret: str = SECRET_KEY, minutes: int = 30) -> str:
    exp = datetime.now(timezone.utc) + timedelta(minutes=settings.access_token_minutes)
    return jwt.encode({"sub": str(user_id), "exp": exp}, secret, algorithm=ALGORITHM)

def hash_password(password: str) -> str:
    return pwd_hasher.hash(password)

def verify_password(password: str, hashed_password: str) -> bool:
    return pwd_hasher.verify(password, hashed_password)

def decode_token(token: str, secret: str = SECRET_KEY) -> int:
    payload = jwt.decode(token, secret, algorithms=[ALGORITHM])
    return int(payload["sub"])