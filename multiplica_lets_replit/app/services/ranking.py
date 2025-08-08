from sqlalchemy import func, desc
from app.db.base import SessionLocal
from app.db.models import PointsLedger, User

def top_usuarios(limit=50):
    db = SessionLocal()
    try:
        rows = (db.query(User.nome, User.area, func.sum(PointsLedger.pontos).label("pontos"))
                  .join(PointsLedger, PointsLedger.user_id==User.id)
                  .group_by(User.id)
                  .order_by(desc("pontos"))
                  .limit(limit)
                  .all())
        return rows
    finally:
        db.close()
