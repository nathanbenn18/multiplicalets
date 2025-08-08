from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text, Enum, Float
from sqlalchemy.orm import relationship, Mapped, mapped_column
from datetime import datetime
from app.db.base import Base
import enum

class Role(str, enum.Enum):
    colaborador = "colaborador"
    gestor = "gestor"
    admin = "admin"

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(120))
    email: Mapped[str] = mapped_column(String(200), unique=True, index=True)
    hash_senha: Mapped[str] = mapped_column(String(255))
    role: Mapped[Role] = mapped_column(Enum(Role), default=Role.colaborador)
    area: Mapped[str] = mapped_column(String(120), default="Geral")
    ativo: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class CourseStatus(str, enum.Enum):
    pendente = "pendente"
    aprovado = "aprovado"
    negado = "negado"

class CourseRequest(Base):
    __tablename__ = "course_requests"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    titulo: Mapped[str] = mapped_column(String(200))
    link: Mapped[str] = mapped_column(String(500))
    carga_horaria: Mapped[str] = mapped_column(String(50))
    justificativa: Mapped[str] = mapped_column(Text)
    status: Mapped[CourseStatus] = mapped_column(Enum(CourseStatus), default=CourseStatus.pendente)
    gestor_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"), nullable=True)
    decided_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class DeliverableType(str, enum.Enum):
    certificado = "certificado"
    conteudo = "conteudo"
    apresentacao = "apresentacao"

class DeliverableStatus(str, enum.Enum):
    pendente = "pendente"
    validado = "validado"
    reprovado = "reprovado"

class Deliverable(Base):
    __tablename__ = "deliverables"
    id: Mapped[int] = mapped_column(primary_key=True)
    request_id: Mapped[int] = mapped_column(ForeignKey("course_requests.id"))
    tipo: Mapped[DeliverableType] = mapped_column(Enum(DeliverableType))
    file_id: Mapped[int | None] = mapped_column(ForeignKey("files.id"), nullable=True)
    descricao: Mapped[str] = mapped_column(Text, default="")
    status: Mapped[DeliverableStatus] = mapped_column(Enum(DeliverableStatus), default=DeliverableStatus.pendente)
    validador_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"), nullable=True)
    validated_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class File(Base):
    __tablename__ = "files"
    id: Mapped[int] = mapped_column(primary_key=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    path: Mapped[str] = mapped_column(String(300))
    original_name: Mapped[str] = mapped_column(String(300))
    mime: Mapped[str] = mapped_column(String(120))
    size: Mapped[int] = mapped_column(Integer)
    area: Mapped[str] = mapped_column(String(120), default="Geral")
    visibilidade: Mapped[str] = mapped_column(String(50), default="interna")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class KbItem(Base):
    __tablename__ = "kb_items"
    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(200))
    descricao: Mapped[str] = mapped_column(Text)
    area: Mapped[str] = mapped_column(String(120), default="Geral")
    tags: Mapped[str] = mapped_column(String(300), default="")
    file_id: Mapped[int | None] = mapped_column(ForeignKey("files.id"), nullable=True)
    autor_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    publicado: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class PointsLedger(Base):
    __tablename__ = "points_ledger"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    request_id: Mapped[int | None] = mapped_column(ForeignKey("course_requests.id"), nullable=True)
    deliverable_id: Mapped[int | None] = mapped_column(ForeignKey("deliverables.id"), nullable=True)
    pontos: Mapped[int] = mapped_column(Integer)
    motivo: Mapped[str] = mapped_column(String(300))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class BonusStatus(str, enum.Enum):
    registrado = "registrado"
    pago = "pago"

class Bonus(Base):
    __tablename__ = "bonuses"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    pontos_acumulados_no_momento: Mapped[int] = mapped_column(Integer)
    valor: Mapped[float] = mapped_column(Float, default=400.00)
    status: Mapped[BonusStatus] = mapped_column(Enum(BonusStatus), default=BonusStatus.registrado)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class RankingSnapshot(Base):
    __tablename__ = "ranking_snapshots"
    id: Mapped[int] = mapped_column(primary_key=True)
    periodo: Mapped[str] = mapped_column(String(20))
    data_ref: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    payload_json: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class Notification(Base):
    __tablename__ = "notifications"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    tipo: Mapped[str] = mapped_column(String(50))
    payload_json: Mapped[str] = mapped_column(Text, default="{}")
    lida: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class AuditLog(Base):
    __tablename__ = "audit_log"
    id: Mapped[int] = mapped_column(primary_key=True)
    actor_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"), nullable=True)
    acao: Mapped[str] = mapped_column(String(120))
    entidade: Mapped[str] = mapped_column(String(120))
    entidade_id: Mapped[int | None] = mapped_column(Integer, nullable=True)
    dados_antes_json: Mapped[str] = mapped_column(Text, default="{}")
    dados_depois_json: Mapped[str] = mapped_column(Text, default="{}")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
