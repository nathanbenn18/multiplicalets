from datetime import datetime
from app.db.base import SessionLocal
from app.db.models import CourseRequest, CourseStatus, AuditLog

def aprovar(request_id: int, gestor_id: int):
    db = SessionLocal()
    try:
        cr = db.get(CourseRequest, request_id)
        if not cr:
            return False
        antes = {"status": cr.status.value}
        cr.status = CourseStatus.aprovado
        cr.gestor_id = gestor_id
        cr.decided_at = datetime.utcnow()
        db.add(AuditLog(actor_id=gestor_id, acao="aprovar", entidade="course_requests", entidade_id=cr.id, dados_antes_json=str(antes), dados_depois_json=str({"status":"aprovado"})))
        db.commit()
        return True
    finally:
        db.close()

def negar(request_id: int, gestor_id: int):
    db = SessionLocal()
    try:
        cr = db.get(CourseRequest, request_id)
        if not cr:
            return False
        antes = {"status": cr.status.value}
        cr.status = CourseStatus.negado
        cr.gestor_id = gestor_id
        cr.decided_at = datetime.utcnow()
        db.add(AuditLog(actor_id=gestor_id, acao="negar", entidade="course_requests", entidade_id=cr.id, dados_antes_json=str(antes), dados_depois_json=str({"status":"negado"})))
        db.commit()
        return True
    finally:
        db.close()
