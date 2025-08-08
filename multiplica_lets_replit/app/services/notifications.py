import json
from app.db.base import SessionLocal
from app.db.models import Notification

def notify(user_id: int, tipo: str, payload: dict):
    db = SessionLocal()
    try:
        n = Notification(user_id=user_id, tipo=tipo, payload_json=json.dumps(payload))
        db.add(n)
        db.commit()
    finally:
        db.close()
