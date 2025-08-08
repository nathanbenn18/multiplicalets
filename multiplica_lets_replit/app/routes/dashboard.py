from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from jinja2 import Environment, FileSystemLoader, select_autoescape
from app.services.security import get_current_user
from app.db.base import SessionLocal
from app.db.models import PointsLedger

env = Environment(loader=FileSystemLoader("app/templates"), autoescape=select_autoescape())
router = APIRouter()

@router.get("/", response_class=HTMLResponse)
def home(request: Request):
    user = get_current_user(request)
    if not user:
        return RedirectResponse(url="/login", status_code=302)
    db = SessionLocal()
    try:
        pontos = 0
        if user:
            q = db.query(PointsLedger).filter(PointsLedger.user_id==user.id).all()
            pontos = sum(p.pontos for p in q)
    finally:
        db.close()
    tpl = env.get_template("dashboard.html")
    return tpl.render(user=user, pontos=pontos, title="Dashboard")
