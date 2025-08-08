from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from jinja2 import Environment, FileSystemLoader, select_autoescape
from app.services.security import get_current_user
from app.services.ranking import top_usuarios

env = Environment(loader=FileSystemLoader("app/templates"), autoescape=select_autoescape())
router = APIRouter()

@router.get("/ranking", response_class=HTMLResponse)
def page(request: Request):
    user = get_current_user(request)
    if not user: return RedirectResponse(url="/login", status_code=302)
    rows = top_usuarios()
    tpl = env.get_template("ranking.html")
    return tpl.render(user=user, rows=rows, title="Ranking")
