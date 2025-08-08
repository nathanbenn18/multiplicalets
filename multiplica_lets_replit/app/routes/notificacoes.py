from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from jinja2 import Environment, FileSystemLoader, select_autoescape
from app.db.base import SessionLocal
from app.db.models import Notification
from app.services.security import get_current_user

env = Environment(loader=FileSystemLoader("app/templates"), autoescape=select_autoescape())
router = APIRouter()

@router.get("/notificacoes", response_class=HTMLResponse)
def lista(request: Request):
    user = get_current_user(request)
    if not user: return RedirectResponse(url="/login", status_code=302)
    db = SessionLocal()
    try:
        rows = (db.query(Notification)
                  .filter(Notification.user_id==user.id)
                  .order_by(Notification.created_at.desc())
                  .all())
    finally:
        db.close()
    tpl = env.get_template("notificacoes.html")
    return tpl.render(user=user, rows=rows, title="Notificações")
