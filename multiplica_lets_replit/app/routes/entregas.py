from fastapi import APIRouter, Request, Form, UploadFile, File
from fastapi.responses import HTMLResponse, RedirectResponse
from jinja2 import Environment, FileSystemLoader, select_autoescape
from app.db.base import SessionLocal
from app.db.models import Deliverable, DeliverableType, DeliverableStatus, File as FileModel, CourseRequest
from app.services.security import get_current_user, new_csrf_token, assert_csrf
from app.services.storage import save_upload
from app.services.points import creditar

env = Environment(loader=FileSystemLoader("app/templates"), autoescape=select_autoescape())
router = APIRouter()

@router.get("/requisicoes/{req_id}/entregas", response_class=HTMLResponse)
def tela(request: Request, req_id: int):
    user = get_current_user(request)
    if not user: return RedirectResponse(url="/login", status_code=302)
    db = SessionLocal()
    try:
        req = db.get(CourseRequest, req_id)
        items = db.query(Deliverable).filter(Deliverable.request_id==req_id).order_by(Deliverable.created_at.desc()).all()
    finally:
        db.close()
    tpl = env.get_template("entregas.html")
    csrf = new_csrf_token(request)
    return tpl.render(user=user, req=req, items=items, csrf=csrf, title="Entregas")

@router.post("/entregas")
async def criar(request: Request,
                request_id: int = Form(...),
                tipo: str = Form(...),
                descricao: str = Form(""),
                arquivo: UploadFile | None = File(None),
                csrf_token: str = Form(...)):
    assert_csrf(request, csrf_token)
    user = get_current_user(request)
    if not user: return RedirectResponse(url="/login", status_code=302)
    db = SessionLocal()
    try:
        file_id = None
        if arquivo:
            uid, size, mime = await save_upload(arquivo)
            f = FileModel(owner_id=user.id, path=uid, original_name=arquivo.filename or "", mime=mime, size=size, area="Geral")
            db.add(f); db.flush()
            file_id = f.id
        d = Deliverable(request_id=request_id, tipo=DeliverableType(tipo), file_id=file_id, descricao=descricao)
        db.add(d); db.commit()
    finally:
        db.close()
    return RedirectResponse(url=f"/requisicoes/{request_id}/entregas", status_code=302)

@router.post("/entregas/{entrega_id}/validar")
def validar(request: Request, entrega_id: int, csrf_token: str = Form(...)):
    assert_csrf(request, csrf_token)
    user = get_current_user(request)
    if not user or user.role.value not in ["gestor","admin"]:
        return RedirectResponse(url="/login", status_code=302)
    db = SessionLocal()
    try:
        d = db.get(Deliverable, entrega_id)
        if d:
            d.status = DeliverableStatus.validado
            db.commit()
            creditar(user_id=d.request_id and db.get(CourseRequest, d.request_id).user_id,
                     request_id=d.request_id,
                     deliverable_id=d.id,
                     tipo=d.tipo.value,
                     motivo=f"Entrega validada: {d.tipo.value}")
    finally:
        db.close()
    # redirecionar de volta
    return RedirectResponse(url=f"/requisicoes/{d.request_id}/entregas", status_code=302)
