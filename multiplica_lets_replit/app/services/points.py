from app.db.base import SessionLocal
from app.db.models import PointsLedger, Bonus, BonusStatus
from sqlalchemy import func

MAP = {"certificado": 5, "conteudo": 10, "apresentacao": 15}

def creditar(user_id: int, request_id: int | None, deliverable_id: int | None, tipo: str, motivo: str):
    pts = MAP.get(tipo, 0)
    if not pts:
        return
    db = SessionLocal()
    try:
        entry = PointsLedger(user_id=user_id, request_id=request_id, deliverable_id=deliverable_id, pontos=pts, motivo=motivo)
        db.add(entry)
        db.flush()

        total = db.query(func.coalesce(func.sum(PointsLedger.pontos), 0)).filter(PointsLedger.user_id==user_id).scalar()
        # Gera bônus a cada múltiplo de 30
        if total and total % 30 == 0:
            b = Bonus(user_id=user_id, pontos_acumulados_no_momento=total, status=BonusStatus.registrado)
            db.add(b)
        db.commit()
    finally:
        db.close()
