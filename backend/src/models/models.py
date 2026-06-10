from sqlalchemy import Column, String, Integer, DateTime, Text, Float, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum

from src.db.database import Base


class StatusEnum(enum.Enum):
    pending = "pending"
    in_progress = "in_progress"
    completed = "completed"
    cancelled = "cancelled"
    blocked = "blocked"
    exception = "exception"
    archived = "archived"


class SourceChannelEnum(enum.Enum):
    manual = "manual"
    system_import = "system_import"
    api = "api"
    batch = "batch"


class RiskLevelEnum(enum.Enum):
    low = "low"
    medium = "medium"
    high = "high"
    critical = "critical"


class DocumentRequest(Base):
    __tablename__ = "document_requests"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(50), unique=True, nullable=False, index=True)
    name = Column(String(200), nullable=False)
    status = Column(SQLEnum(StatusEnum), default=StatusEnum.pending, nullable=False)
    responsible_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    responsible_name = Column(String(100), nullable=True)
    batch_id = Column(Integer, ForeignKey("batches.id"), nullable=True)
    impact_scope = Column(String(200), nullable=True)
    deadline = Column(DateTime, nullable=True)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    responsible = relationship("User", back_populates="document_requests")
    batch = relationship("Batch", back_populates="document_requests")
    materials = relationship("MaterialList", back_populates="document_request")
    transfer_records = relationship("TransferRecord", back_populates="document_request")


class Deadline(Base):
    __tablename__ = "deadlines"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(50), unique=True, nullable=False, index=True)
    name = Column(String(200), nullable=False)
    status = Column(SQLEnum(StatusEnum), default=StatusEnum.pending, nullable=False)
    responsible_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    responsible_name = Column(String(100), nullable=True)
    impact_scope = Column(String(200), nullable=True)
    deadline_time = Column(DateTime, nullable=True)
    source_channel = Column(SQLEnum(SourceChannelEnum), default=SourceChannelEnum.manual)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    responsible = relationship("User", back_populates="deadlines")


class MaterialList(Base):
    __tablename__ = "material_lists"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(50), unique=True, nullable=False, index=True)
    name = Column(String(200), nullable=False)
    status = Column(SQLEnum(StatusEnum), default=StatusEnum.pending, nullable=False)
    responsible_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    responsible_name = Column(String(100), nullable=True)
    deadline = Column(DateTime, nullable=True)
    source_channel = Column(SQLEnum(SourceChannelEnum), default=SourceChannelEnum.manual)
    amount = Column(Float, nullable=True)
    quantity = Column(Integer, nullable=True)
    document_request_id = Column(Integer, ForeignKey("document_requests.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    document_request = relationship("DocumentRequest", back_populates="materials")


class BusinessBackground(Base):
    __tablename__ = "business_backgrounds"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(50), unique=True, nullable=False, index=True)
    name = Column(String(200), nullable=False)
    status = Column(SQLEnum(StatusEnum), default=StatusEnum.pending, nullable=False)
    responsible_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    responsible_name = Column(String(100), nullable=True)
    source_channel = Column(SQLEnum(SourceChannelEnum), default=SourceChannelEnum.manual)
    amount = Column(Float, nullable=True)
    version = Column(Integer, default=1)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    responsible = relationship("User", back_populates="business_backgrounds")


class LegalOpinion(Base):
    __tablename__ = "legal_opinions"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(50), unique=True, nullable=False, index=True)
    name = Column(String(200), nullable=False)
    status = Column(SQLEnum(StatusEnum), default=StatusEnum.pending, nullable=False)
    responsible_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    responsible_name = Column(String(100), nullable=True)
    amount = Column(Float, nullable=True)
    version = Column(Integer, default=1)
    risk_level = Column(SQLEnum(RiskLevelEnum), default=RiskLevelEnum.low)
    content = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    responsible = relationship("User", back_populates="legal_opinions")


class SupplementTask(Base):
    __tablename__ = "supplement_tasks"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(50), unique=True, nullable=False, index=True)
    name = Column(String(200), nullable=False)
    status = Column(SQLEnum(StatusEnum), default=StatusEnum.pending, nullable=False)
    responsible_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    responsible_name = Column(String(100), nullable=True)
    version = Column(Integer, default=1)
    risk_level = Column(SQLEnum(RiskLevelEnum), default=RiskLevelEnum.low)
    conclusion = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    responsible = relationship("User", back_populates="supplement_tasks")


class TransferRecord(Base):
    __tablename__ = "transfer_records"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(50), unique=True, nullable=False, index=True)
    name = Column(String(200), nullable=False)
    status = Column(SQLEnum(StatusEnum), default=StatusEnum.pending, nullable=False)
    responsible_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    responsible_name = Column(String(100), nullable=True)
    risk_level = Column(SQLEnum(RiskLevelEnum), default=RiskLevelEnum.low)
    conclusion = Column(Text, nullable=True)
    review_comment = Column(Text, nullable=True)
    document_request_id = Column(Integer, ForeignKey("document_requests.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    document_request = relationship("DocumentRequest", back_populates="transfer_records")
    responsible = relationship("User", back_populates="transfer_records")


class ArchiveDirectory(Base):
    __tablename__ = "archive_directories"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(50), unique=True, nullable=False, index=True)
    name = Column(String(200), nullable=False)
    status = Column(SQLEnum(StatusEnum), default=StatusEnum.pending, nullable=False)
    responsible_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    responsible_name = Column(String(100), nullable=True)
    conclusion = Column(Text, nullable=True)
    review_comment = Column(Text, nullable=True)
    evidence_link = Column(String(500), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    responsible = relationship("User", back_populates="archive_directories")


class Batch(Base):
    __tablename__ = "batches"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(50), unique=True, nullable=False, index=True)
    name = Column(String(200), nullable=False)
    status = Column(SQLEnum(StatusEnum), default=StatusEnum.pending, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    document_requests = relationship("DocumentRequest", back_populates="batch")


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False, index=True)
    role = Column(String(50), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    document_requests = relationship("DocumentRequest", back_populates="responsible")
    deadlines = relationship("Deadline", back_populates="responsible")
    material_lists = relationship("MaterialList", back_populates="responsible")
    business_backgrounds = relationship("BusinessBackground", back_populates="responsible")
    legal_opinions = relationship("LegalOpinion", back_populates="responsible")
    supplement_tasks = relationship("SupplementTask", back_populates="responsible")
    transfer_records = relationship("TransferRecord", back_populates="responsible")
    archive_directories = relationship("ArchiveDirectory", back_populates="responsible")


class DeadlineSnapshot(Base):
    __tablename__ = "deadline_snapshots"

    id = Column(Integer, primary_key=True, index=True)
    deadline_id = Column(Integer, ForeignKey("deadlines.id"), nullable=False)
    old_value = Column(String(200), nullable=True)
    new_value = Column(String(200), nullable=True)
    reason = Column(Text, nullable=True)
    reviewer_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    reviewer_name = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    entity_type = Column(String(50), nullable=False)
    entity_id = Column(Integer, nullable=False)
    action = Column(String(50), nullable=False)
    old_value = Column(Text, nullable=True)
    new_value = Column(Text, nullable=True)
    operator_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    operator_name = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
