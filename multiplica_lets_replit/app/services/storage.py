import os, uuid, mimetypes
from fastapi import UploadFile, HTTPException

UPLOAD_DIR = "data/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

ALLOWED_EXT = {".pdf",".png",".jpg",".jpeg",".webp"}
MAX_SIZE = 15 * 1024 * 1024  # 15MB

async def save_upload(file: UploadFile) -> tuple[str, int, str]:
    name = file.filename or "arquivo"
    _, ext = os.path.splitext(name.lower())
    if ext not in ALLOWED_EXT:
        raise HTTPException(status_code=400, detail="Extensão não permitida")
    data = await file.read()
    if len(data) > MAX_SIZE:
        raise HTTPException(status_code=400, detail="Arquivo muito grande")
    uid = f"{uuid.uuid4().hex}{ext}"
    path = os.path.join(UPLOAD_DIR, uid)
    with open(path, "wb") as f:
        f.write(data)
    mime = mimetypes.guess_type(path)[0] or "application/octet-stream"
    return uid, len(data), mime
