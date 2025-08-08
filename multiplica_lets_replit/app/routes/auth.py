from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from jinja2 import Environment, FileSystemLoader, select_autoescape
from app.db.base import SessionLocal
from app.db.models import User
from app.services.security import verify_senha, new_csrf_token, assert_csrf, get_current_user

env = Environment(loader=FileSystemLoader("app/templates"), autoescape=select_autoescape())

router = APIRouter()

@router.get("/login", response_class=HTMLResponse)
def get_login(request: Request):
    if get_current_user(request):
        return RedirectResponse(url="/", status_code=302)
    tpl = env.get_template("login.html")
    csrf = new_csrf_token(request)
    return tpl.render(csrf=csrf, title="Entrar")

@router.post("/login")
def post_login(request: Request, email: str = Form(...), senha: str = Form(...), csrf_token: str = Form(...)):
    assert_csrf(request, csrf_token)
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.email==email).first()
        if not user or not verify_senha(senha, user.hash_senha):
            tpl = env.get_template("login.html")
            csrf = new_csrf_token(request)
            return HTMLResponse(tpl.render(error="Credenciais inválidas", csrf=csrf, title="Entrar"), status_code=400)
        request.session["user_id"] = user.id
    finally:
        db.close()
    return RedirectResponse(url="/", status_code=302)

@router.post("/logout")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse(url="/login", status_code=302)
