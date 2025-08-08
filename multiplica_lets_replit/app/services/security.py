from passlib.context import CryptContext
from fastapi import Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from app.db.base import SessionLocal
from app.db.models import User
from typing import Optional
import secrets, time

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

SESSION_SECRET = "change-this-secret-please"  # troque em produção
CSRF_KEY = "csrf_token"

def hash_senha(s: str) -> str:
    return pwd_context.hash(s)

def verify_senha(s: str, h: str) -> bool:
    return pwd_context.verify(s, h)

def get_current_user(request: Request) -> Optional[User]:
    user_id = request.session.get("user_id")
    if not user_id:
        return None
    db = SessionLocal()
    try:
        return db.get(User, user_id)
    finally:
        db.close()

def require_login(request: Request):
    user = get_current_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Não autenticado")
    return user

def require_role(request: Request, roles: list[str]):
    user = get_current_user(request)
    if not user or user.role.value not in roles:
        raise HTTPException(status_code=403, detail="Acesso negado")
    return user

def new_csrf_token(request: Request) -> str:
    token = secrets.token_urlsafe(24)
    request.session[CSRF_KEY] = token
    return token

def assert_csrf(request: Request, token: str):
    if not token or request.session.get(CSRF_KEY) != token:
        raise HTTPException(status_code=400, detail="CSRF inválido")
