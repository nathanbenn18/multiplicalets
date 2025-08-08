from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import FileResponse
from app.db.base import SessionLocal
from app.db.models import File as FileModel
from app.services.security import get_current_user
import os

router = APIRouter()

@router.get("/arquivo/{file_id}")
def baixar(request: Request, file_id: int):
    user = get_current_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Não autenticado")
    db = SessionLocal()
    try:
        f = db.get(FileModel, file_id)
        if not f:
            raise HTTPException(status_code=404, detail="Arquivo não encontrado")
        path = os.path.join("data/uploads", f.path)
        if not os.path.exists(path):
            raise HTTPException(status_code=404, detail="Arquivo ausente")
        return FileResponse(path, media_type=f.mime, filename=f.original_name)
    finally:
        db.close()
