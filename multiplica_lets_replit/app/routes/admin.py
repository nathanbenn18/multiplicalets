from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse, FileResponse
from jinja2 import Environment, FileSystemLoader, select_autoescape
from app.services.security import get_current_user
from app.services.backup import gerar_backup_zip

env = Environment(loader=FileSystemLoader("app/templates"), autoescape=select_autoescape())
router = APIRouter()

@router.get("/backup", response_class=HTMLResponse)
def page(request: Request):
    user = get_current_user(request)
    if not user or user.role.value not in ["admin"]:
        return RedirectResponse(url="/login", status_code=302)
    tpl = env.get_template("admin_backup.html")
    return tpl.render(user=user, title="Backup")

@router.get("/backup/gerar")
def gerar(request: Request):
    user = get_current_user(request)
    if not user or user.role.value not in ["admin"]:
        return RedirectResponse(url="/login", status_code=302)
    path = gerar_backup_zip()
    return FileResponse(path, media_type="application/zip", filename=path.split("/")[-1])
