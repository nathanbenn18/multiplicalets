from app.db.base import engine, Base, SessionLocal
from app.db.models import User, Role
from app.services.security import hash_senha
import os

def run():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if not db.query(User).filter(User.email=="admin@multiplica").first():
            admin = User(
                nome="Admin",
                email="admin@multiplica",
                hash_senha=hash_senha("Admin12345!"),
                role=Role.admin,
                area="Geral",
            )
            gestor = User(
                nome="Gestor",
                email="gestor@multiplica",
                hash_senha=hash_senha("Gestor12345!"),
                role=Role.gestor,
                area="Vendas",
            )
            user = User(
                nome="Colaborador",
                email="user@multiplica",
                hash_senha=hash_senha("User12345!"),
                role=Role.colaborador,
                area="Vendas",
            )
            db.add_all([admin, gestor, user])
            db.commit()
            print("Usuários criados.")
        else:
            print("Seed já aplicado.")
    finally:
        db.close()

if __name__ == "__main__":
    run()
