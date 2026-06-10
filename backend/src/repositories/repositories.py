from sqlalchemy.orm import Session
from typing import List, Optional
from src.models.models import (
    DocumentRequest, Deadline, MaterialList, BusinessBackground,
    LegalOpinion, SupplementTask, TransferRecord, ArchiveDirectory,
    Batch, User, DeadlineSnapshot, AuditLog, StatusEnum
)


class DocumentRequestRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100) -> List[DocumentRequest]:
        return self.db.query(DocumentRequest).offset(skip).limit(limit).all()

    def get_by_id(self, id: int) -> Optional[DocumentRequest]:
        return self.db.query(DocumentRequest).filter(DocumentRequest.id == id).first()

    def get_by_code(self, code: str) -> Optional[DocumentRequest]:
        return self.db.query(DocumentRequest).filter(DocumentRequest.code == code).first()

    def create(self, data: dict) -> DocumentRequest:
        obj = DocumentRequest(**data)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def update(self, id: int, data: dict) -> Optional[DocumentRequest]:
        obj = self.get_by_id(id)
        if obj:
            for key, value in data.items():
                setattr(obj, key, value)
            self.db.commit()
            self.db.refresh(obj)
        return obj

    def update_status(self, id: int, status: StatusEnum) -> Optional[DocumentRequest]:
        obj = self.get_by_id(id)
        if obj:
            obj.status = status
            self.db.commit()
            self.db.refresh(obj)
        return obj

    def delete(self, id: int) -> bool:
        obj = self.get_by_id(id)
        if obj:
            self.db.delete(obj)
            self.db.commit()
            return True
        return False

    def count(self) -> int:
        return self.db.query(DocumentRequest).count()


class DeadlineRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100) -> List[Deadline]:
        return self.db.query(Deadline).offset(skip).limit(limit).all()

    def get_by_id(self, id: int) -> Optional[Deadline]:
        return self.db.query(Deadline).filter(Deadline.id == id).first()

    def get_by_code(self, code: str) -> Optional[Deadline]:
        return self.db.query(Deadline).filter(Deadline.code == code).first()

    def create(self, data: dict) -> Deadline:
        obj = Deadline(**data)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def update(self, id: int, data: dict) -> Optional[Deadline]:
        obj = self.get_by_id(id)
        if obj:
            for key, value in data.items():
                setattr(obj, key, value)
            self.db.commit()
            self.db.refresh(obj)
        return obj

    def update_status(self, id: int, status: StatusEnum) -> Optional[Deadline]:
        obj = self.get_by_id(id)
        if obj:
            obj.status = status
            self.db.commit()
            self.db.refresh(obj)
        return obj

    def delete(self, id: int) -> bool:
        obj = self.get_by_id(id)
        if obj:
            self.db.delete(obj)
            self.db.commit()
            return True
        return False

    def count(self) -> int:
        return self.db.query(Deadline).count()


class MaterialListRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100) -> List[MaterialList]:
        return self.db.query(MaterialList).offset(skip).limit(limit).all()

    def get_by_id(self, id: int) -> Optional[MaterialList]:
        return self.db.query(MaterialList).filter(MaterialList.id == id).first()

    def get_by_code(self, code: str) -> Optional[MaterialList]:
        return self.db.query(MaterialList).filter(MaterialList.code == code).first()

    def get_by_document_request(self, doc_id: int) -> List[MaterialList]:
        return self.db.query(MaterialList).filter(MaterialList.document_request_id == doc_id).all()

    def create(self, data: dict) -> MaterialList:
        obj = MaterialList(**data)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def update(self, id: int, data: dict) -> Optional[MaterialList]:
        obj = self.get_by_id(id)
        if obj:
            for key, value in data.items():
                setattr(obj, key, value)
            self.db.commit()
            self.db.refresh(obj)
        return obj

    def update_status(self, id: int, status: StatusEnum) -> Optional[MaterialList]:
        obj = self.get_by_id(id)
        if obj:
            obj.status = status
            self.db.commit()
            self.db.refresh(obj)
        return obj

    def delete(self, id: int) -> bool:
        obj = self.get_by_id(id)
        if obj:
            self.db.delete(obj)
            self.db.commit()
            return True
        return False

    def count(self) -> int:
        return self.db.query(MaterialList).count()


class BusinessBackgroundRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100) -> List[BusinessBackground]:
        return self.db.query(BusinessBackground).offset(skip).limit(limit).all()

    def get_by_id(self, id: int) -> Optional[BusinessBackground]:
        return self.db.query(BusinessBackground).filter(BusinessBackground.id == id).first()

    def get_by_code(self, code: str) -> Optional[BusinessBackground]:
        return self.db.query(BusinessBackground).filter(BusinessBackground.code == code).first()

    def create(self, data: dict) -> BusinessBackground:
        obj = BusinessBackground(**data)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def update(self, id: int, data: dict) -> Optional[BusinessBackground]:
        obj = self.get_by_id(id)
        if obj:
            for key, value in data.items():
                setattr(obj, key, value)
            self.db.commit()
            self.db.refresh(obj)
        return obj

    def update_status(self, id: int, status: StatusEnum) -> Optional[BusinessBackground]:
        obj = self.get_by_id(id)
        if obj:
            obj.status = status
            self.db.commit()
            self.db.refresh(obj)
        return obj

    def delete(self, id: int) -> bool:
        obj = self.get_by_id(id)
        if obj:
            self.db.delete(obj)
            self.db.commit()
            return True
        return False

    def count(self) -> int:
        return self.db.query(BusinessBackground).count()


class LegalOpinionRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100) -> List[LegalOpinion]:
        return self.db.query(LegalOpinion).offset(skip).limit(limit).all()

    def get_by_id(self, id: int) -> Optional[LegalOpinion]:
        return self.db.query(LegalOpinion).filter(LegalOpinion.id == id).first()

    def get_by_code(self, code: str) -> Optional[LegalOpinion]:
        return self.db.query(LegalOpinion).filter(LegalOpinion.code == code).first()

    def create(self, data: dict) -> LegalOpinion:
        obj = LegalOpinion(**data)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def update(self, id: int, data: dict) -> Optional[LegalOpinion]:
        obj = self.get_by_id(id)
        if obj:
            for key, value in data.items():
                setattr(obj, key, value)
            self.db.commit()
            self.db.refresh(obj)
        return obj

    def update_status(self, id: int, status: StatusEnum) -> Optional[LegalOpinion]:
        obj = self.get_by_id(id)
        if obj:
            obj.status = status
            self.db.commit()
            self.db.refresh(obj)
        return obj

    def delete(self, id: int) -> bool:
        obj = self.get_by_id(id)
        if obj:
            self.db.delete(obj)
            self.db.commit()
            return True
        return False

    def count(self) -> int:
        return self.db.query(LegalOpinion).count()


class SupplementTaskRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100) -> List[SupplementTask]:
        return self.db.query(SupplementTask).offset(skip).limit(limit).all()

    def get_by_id(self, id: int) -> Optional[SupplementTask]:
        return self.db.query(SupplementTask).filter(SupplementTask.id == id).first()

    def get_by_code(self, code: str) -> Optional[SupplementTask]:
        return self.db.query(SupplementTask).filter(SupplementTask.code == code).first()

    def create(self, data: dict) -> SupplementTask:
        obj = SupplementTask(**data)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def update(self, id: int, data: dict) -> Optional[SupplementTask]:
        obj = self.get_by_id(id)
        if obj:
            for key, value in data.items():
                setattr(obj, key, value)
            self.db.commit()
            self.db.refresh(obj)
        return obj

    def update_status(self, id: int, status: StatusEnum) -> Optional[SupplementTask]:
        obj = self.get_by_id(id)
        if obj:
            obj.status = status
            self.db.commit()
            self.db.refresh(obj)
        return obj

    def delete(self, id: int) -> bool:
        obj = self.get_by_id(id)
        if obj:
            self.db.delete(obj)
            self.db.commit()
            return True
        return False

    def count(self) -> int:
        return self.db.query(SupplementTask).count()


class TransferRecordRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100) -> List[TransferRecord]:
        return self.db.query(TransferRecord).offset(skip).limit(limit).all()

    def get_by_id(self, id: int) -> Optional[TransferRecord]:
        return self.db.query(TransferRecord).filter(TransferRecord.id == id).first()

    def get_by_code(self, code: str) -> Optional[TransferRecord]:
        return self.db.query(TransferRecord).filter(TransferRecord.code == code).first()

    def get_by_document_request(self, doc_id: int) -> List[TransferRecord]:
        return self.db.query(TransferRecord).filter(TransferRecord.document_request_id == doc_id).all()

    def create(self, data: dict) -> TransferRecord:
        obj = TransferRecord(**data)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def update(self, id: int, data: dict) -> Optional[TransferRecord]:
        obj = self.get_by_id(id)
        if obj:
            for key, value in data.items():
                setattr(obj, key, value)
            self.db.commit()
            self.db.refresh(obj)
        return obj

    def update_status(self, id: int, status: StatusEnum) -> Optional[TransferRecord]:
        obj = self.get_by_id(id)
        if obj:
            obj.status = status
            self.db.commit()
            self.db.refresh(obj)
        return obj

    def delete(self, id: int) -> bool:
        obj = self.get_by_id(id)
        if obj:
            self.db.delete(obj)
            self.db.commit()
            return True
        return False

    def count(self) -> int:
        return self.db.query(TransferRecord).count()


class ArchiveDirectoryRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100) -> List[ArchiveDirectory]:
        return self.db.query(ArchiveDirectory).offset(skip).limit(limit).all()

    def get_by_id(self, id: int) -> Optional[ArchiveDirectory]:
        return self.db.query(ArchiveDirectory).filter(ArchiveDirectory.id == id).first()

    def get_by_code(self, code: str) -> Optional[ArchiveDirectory]:
        return self.db.query(ArchiveDirectory).filter(ArchiveDirectory.code == code).first()

    def create(self, data: dict) -> ArchiveDirectory:
        obj = ArchiveDirectory(**data)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def update(self, id: int, data: dict) -> Optional[ArchiveDirectory]:
        obj = self.get_by_id(id)
        if obj:
            for key, value in data.items():
                setattr(obj, key, value)
            self.db.commit()
            self.db.refresh(obj)
        return obj

    def update_status(self, id: int, status: StatusEnum) -> Optional[ArchiveDirectory]:
        obj = self.get_by_id(id)
        if obj:
            obj.status = status
            self.db.commit()
            self.db.refresh(obj)
        return obj

    def delete(self, id: int) -> bool:
        obj = self.get_by_id(id)
        if obj:
            self.db.delete(obj)
            self.db.commit()
            return True
        return False

    def count(self) -> int:
        return self.db.query(ArchiveDirectory).count()


class BatchRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100) -> List[Batch]:
        return self.db.query(Batch).offset(skip).limit(limit).all()

    def get_by_id(self, id: int) -> Optional[Batch]:
        return self.db.query(Batch).filter(Batch.id == id).first()

    def get_by_code(self, code: str) -> Optional[Batch]:
        return self.db.query(Batch).filter(Batch.code == code).first()

    def create(self, data: dict) -> Batch:
        obj = Batch(**data)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def update(self, id: int, data: dict) -> Optional[Batch]:
        obj = self.get_by_id(id)
        if obj:
            for key, value in data.items():
                setattr(obj, key, value)
            self.db.commit()
            self.db.refresh(obj)
        return obj

    def update_status(self, id: int, status: StatusEnum) -> Optional[Batch]:
        obj = self.get_by_id(id)
        if obj:
            obj.status = status
            self.db.commit()
            self.db.refresh(obj)
        return obj

    def delete(self, id: int) -> bool:
        obj = self.get_by_id(id)
        if obj:
            self.db.delete(obj)
            self.db.commit()
            return True
        return False


class DeadlineSnapshotRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_deadline_id(self, deadline_id: int) -> List[DeadlineSnapshot]:
        return self.db.query(DeadlineSnapshot).filter(
            DeadlineSnapshot.deadline_id == deadline_id
        ).order_by(DeadlineSnapshot.created_at.desc()).all()

    def create(self, data: dict) -> DeadlineSnapshot:
        obj = DeadlineSnapshot(**data)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj


class AuditLogRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100) -> List[AuditLog]:
        return self.db.query(AuditLog).order_by(
            AuditLog.created_at.desc()
        ).offset(skip).limit(limit).all()

    def get_by_entity(self, entity_type: str, entity_id: int) -> List[AuditLog]:
        return self.db.query(AuditLog).filter(
            AuditLog.entity_type == entity_type,
            AuditLog.entity_id == entity_id
        ).order_by(AuditLog.created_at.desc()).all()

    def create(self, data: dict) -> AuditLog:
        obj = AuditLog(**data)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj


class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100) -> List[User]:
        return self.db.query(User).offset(skip).limit(limit).all()

    def get_by_id(self, id: int) -> Optional[User]:
        return self.db.query(User).filter(User.id == id).first()

    def get_by_email(self, email: str) -> Optional[User]:
        return self.db.query(User).filter(User.email == email).first()

    def create(self, data: dict) -> User:
        obj = User(**data)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def count(self) -> int:
        return self.db.query(User).count()
