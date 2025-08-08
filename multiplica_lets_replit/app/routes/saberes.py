from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from jinja2 import Environment, FileSystemLoader, select_autoescape
from app.db.base import SessionLocal
from app.db.models import KbItem
from app.services.security import get_current_user, new_csrf_token, assert_csrf

env = Environment(loader=FileSystemLoader("app/templates"), autoescape=select_autoescape())
router = APIRouter()

@router.get("/", response_class=HTMLResponse)
def lista(request: Request, q: str = "", area: str = ""):
    user = get_current_user(request)
    if not user: return RedirectResponse(url="/login", status_code=302)
    db = SessionLocal()
    try:
        qry = db.query(KbItem)
        if q:
            like = f"%{q}%"
            qry = qry.filter((KbItem.titulo.ilike(like)) | (KbItem.descricao.ilike(like)) | (KbItem.tags.ilike(like)))
        if area:
            qry = qry.filter(KbItem.area==area)
        rows = qry.order_by(KbItem.created_at.desc()).all()
    finally:
        db.close()
    tpl = env.get_template("saberes_list.html")
    csrf = new_csrf_token(request)
    return tpl.render(user=user, rows=rows, q=q, area=area, csrf=csrf, title="Central de Saberes")

@router.post("")
def criar(request: Request, titulo: str = Form(...), descricao: str = Form(""), area: str = Form("Geral"), tags: str = Form(""), csrf_token: str = Form(...)):
    assert_csrf(request, csrf_token)
    user = get_current_user(request)
    if not user or user.role.value not in ["gestor","admin"]:
        return RedirectResponse(url="/login", status_code=302)
    db = SessionLocal()
    try:
        kb = KbItem(titulo=titulo, descricao=descricao, area=area, tags=tags, autor_id=user.id)
        db.add(kb); db.commit()
    finally:
        db.close()
    return RedirectResponse(url="/saberes/", status_code=302)
