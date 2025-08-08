from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from jinja2 import Environment, FileSystemLoader, select_autoescape
from app.services.security import get_current_user
from app.db.base import SessionLocal
from app.db.models import PointsLedger

env = Environment(loader=FileSystemLoader("app/templates"), autoescape=select_autoescape())
router = APIRouter()

@router.get("/meus-pontos", response_class=HTMLResponse)
def extrato(request: Request):
    user = get_current_user(request)
    if not user: return RedirectResponse(url="/login", status_code=302)
    db = SessionLocal()
    try:
        rows = (db.query(PointsLedger)
                  .filter(PointsLedger.user_id==user.id)
                  .order_by(PointsLedger.created_at.desc())
                  .all())
        total = sum(x.pontos for x in rows)
    finally:
        db.close()
    tpl = env.get_template("pontos.html")
    return tpl.render(user=user, rows=rows, total=total, title="Meus Pontos")
