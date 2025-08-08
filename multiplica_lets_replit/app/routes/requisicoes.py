from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from jinja2 import Environment, FileSystemLoader, select_autoescape
from app.db.base import SessionLocal
from app.db.models import CourseRequest, CourseStatus
from app.services.security import get_current_user, new_csrf_token, assert_csrf
from app.services.approvals import aprovar, negar

env = Environment(loader=FileSystemLoader("app/templates"), autoescape=select_autoescape())
router = APIRouter()

@router.get("/" , response_class=HTMLResponse)
def lista(request: Request):
    user = get_current_user(request)
    if not user: return RedirectResponse(url="/login", status_code=302)
    db = SessionLocal()
    try:
        rows = (db.query(CourseRequest)
                  .order_by(CourseRequest.created_at.desc())
                  .all())
    finally:
        db.close()
    tpl = env.get_template("requisicoes_list.html")
    csrf = new_csrf_token(request)
    return tpl.render(user=user, rows=rows, csrf=csrf, title="Requisições")

@router.get("/nova", response_class=HTMLResponse)
def nova(request: Request):
    user = get_current_user(request)
    if not user: return RedirectResponse(url="/login", status_code=302)
    tpl = env.get_template("requisicoes_nova.html")
    csrf = new_csrf_token(request)
    return tpl.render(user=user, csrf=csrf, title="Nova Requisição")

@router.post("")
def criar(request: Request, titulo:str=Form(...), link:str=Form(...), carga_horaria:str=Form(...), justificativa:str=Form(...), csrf_token: str = Form(...)):
    assert_csrf(request, csrf_token)
    user = get_current_user(request)
    if not user: return RedirectResponse(url="/login", status_code=302)
    db = SessionLocal()
    try:
        cr = CourseRequest(user_id=user.id, titulo=titulo, link=link, carga_horaria=carga_horaria, justificativa=justificativa)
        db.add(cr)
        db.commit()
    finally:
        db.close()
    return RedirectResponse(url="/requisicoes/", status_code=302)

@router.post("/{req_id}/aprovar")
def aprovar_req(request: Request, req_id: int, csrf_token: str = Form(...)):
    assert_csrf(request, csrf_token)
    user = get_current_user(request)
    if not user or user.role.value not in ["gestor","admin"]:
        return RedirectResponse(url="/login", status_code=302)
    aprovar(req_id, user.id)
    return RedirectResponse(url="/requisicoes/", status_code=302)

@router.post("/{req_id}/negar")
def negar_req(request: Request, req_id: int, csrf_token: str = Form(...)):
    assert_csrf(request, csrf_token)
    user = get_current_user(request)
    if not user or user.role.value not in ["gestor","admin"]:
        return RedirectResponse(url="/login", status_code=302)
    negar(req_id, user.id)
    return RedirectResponse(url="/requisicoes/", status_code=302)
