from sqlalchemy.orm import Session
from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
from src.repositories.repositories import (
    DocumentRequestRepository, DeadlineRepository, MaterialListRepository,
    BusinessBackgroundRepository, LegalOpinionRepository, SupplementTaskRepository,
    TransferRecordRepository, ArchiveDirectoryRepository, BatchRepository,
    DeadlineSnapshotRepository, AuditLogRepository, UserRepository
)
from src.schemas.dto.schemas import (
    DocumentRequestCreate, DocumentRequestUpdate, DocumentRequestStatusUpdate,
    DeadlineCreate, DeadlineUpdate, DeadlineStatusUpdate,
    MaterialListCreate, MaterialListUpdate, MaterialListStatusUpdate,
    BusinessBackgroundCreate, BusinessBackgroundUpdate, BusinessBackgroundStatusUpdate,
    LegalOpinionCreate, LegalOpinionUpdate, LegalOpinionStatusUpdate,
    SupplementTaskCreate, SupplementTaskUpdate, SupplementTaskStatusUpdate,
    TransferRecordCreate, TransferRecordUpdate, TransferRecordStatusUpdate,
    ArchiveDirectoryCreate, ArchiveDirectoryUpdate, ArchiveDirectoryStatusUpdate,
    BatchCreate
)
from src.models.models import StatusEnum, RiskLevelEnum, SourceChannelEnum
from src.schemas.dto.schemas import (
    CompletionRateResponse, ExceptionResponse, ImportPreviewResponse,
    SummaryReportResponse
)


class DocumentRequestService:
    def __init__(self, db: Session):
        self.repo = DocumentRequestRepository(db)

    def get_all(self, skip: int = 0, limit: int = 100) -> List:
        return self.repo.get_all(skip, limit)

    def get_by_id(self, id: int) -> Optional:
        return self.repo.get_by_id(id)

    def create(self, data: DocumentRequestCreate) ->:
        return self.repo.create(data.model_dump())

    def update(self, id: int, data: DocumentRequestUpdate) -> Optional:
        return self.repo.update(id, data.model_dump(exclude_unset=True))

    def update_status(self, id: int, data: DocumentRequestStatusUpdate) -> Optional:
        return self.repo.update_status(id, StatusEnum(data.status.value))

    def delete(self, id: int) -> bool:
        return self.repo.delete(id)

    def count(self) -> int:
        return self.repo.count()


class DeadlineService:
    def __init__(self, db: Session):
        self.repo = DeadlineRepository(db)
        self.snapshot_repo = DeadlineSnapshotRepository(db)

    def get_all(self, skip: int = 0, limit: int = 100) -> List:
        return self.repo.get_all(skip, limit)

    def get_by_id(self, id: int) -> Optional:
        return self.repo.get_by_id(id)

    def create(self, data: DeadlineCreate) ->:
        return self.repo.create(data.model_dump())

    def update(self, id: int, data: DeadlineUpdate, reviewer_name: str = None) -> Optional:
        old_obj = self.repo.get_by_id(id)
        old_value = old_obj.deadline_time.isoformat() if old_obj and old_obj.deadline_time else None

        updated = self.repo.update(id, data.model_dump(exclude_unset=True))

        if updated and data.deadline_time and old_value != data.deadline_time.isoformat():
            self.snapshot_repo.create({
                "deadline_id": id,
                "old_value": old_value,
                "new_value": data.deadline_time.isoformat(),
                "reason": data.deadline_time.isoformat(),
                "reviewer_name": reviewer_name
            })
        return updated

    def update_status(self, id: int, data: DeadlineStatusUpdate) -> Optional:
        return self.repo.update_status(id, StatusEnum(data.status.value))

    def delete(self, id: int) -> bool:
        return self.repo.delete(id)

    def get_snapshots(self, deadline_id: int) -> List:
        return self.snapshot_repo.get_by_deadline_id(deadline_id)


class MaterialListService:
    def __init__(self, db: Session):
        self.repo = MaterialListRepository(db)

    def get_all(self, skip: int = 0, limit: int = 100) -> List:
        return self.repo.get_all(skip, limit)

    def get_by_id(self, id: int) -> Optional:
        return self.repo.get_by_id(id)

    def get_by_document_request(self, doc_id: int) -> List:
        return self.repo.get_by_document_request(doc_id)

    def create(self, data: MaterialListCreate) ->:
        return self.repo.create(data.model_dump())

    def update(self, id: int, data: MaterialListUpdate) -> Optional:
        return self.repo.update(id, data.model_dump(exclude_unset=True))

    def update_status(self, id: int, data: MaterialListStatusUpdate) -> Optional:
        return self.repo.update_status(id, StatusEnum(data.status.value))

    def delete(self, id: int) -> bool:
        return self.repo.delete(id)


class BusinessBackgroundService:
    def __init__(self, db: Session):
        self.repo = BusinessBackgroundRepository(db)

    def get_all(self, skip: int = 0, limit: int = 100) -> List:
        return self.repo.get_all(skip, limit)

    def get_by_id(self, id: int) -> Optional:
        return self.repo.get_by_id(id)

    def create(self, data: BusinessBackgroundCreate) ->:
        return self.repo.create(data.model_dump())

    def update(self, id: int, data: BusinessBackgroundUpdate) -> Optional:
        return self.repo.update(id, data.model_dump(exclude_unset=True))

    def update_status(self, id: int, data: BusinessBackgroundStatusUpdate) -> Optional:
        return self.repo.update_status(id, StatusEnum(data.status.value))

    def delete(self, id: int) -> bool:
        return self.repo.delete(id)


class LegalOpinionService:
    def __init__(self, db: Session):
        self.repo = LegalOpinionRepository(db)

    def get_all(self, skip: int = 0, limit: int = 100) -> List:
        return self.repo.get_all(skip, limit)

    def get_by_id(self, id: int) -> Optional:
        return self.repo.get_by_id(id)

    def create(self, data: LegalOpinionCreate) ->:
        return self.repo.create(data.model_dump())

    def update(self, id: int, data: LegalOpinionUpdate) -> Optional:
        return self.repo.update(id, data.model_dump(exclude_unset=True))

    def update_status(self, id: int, data: LegalOpinionStatusUpdate) -> Optional:
        return self.repo.update_status(id, StatusEnum(data.status.value))

    def delete(self, id: int) -> bool:
        return self.repo.delete(id)


class SupplementTaskService:
    def __init__(self, db: Session):
        self.repo = SupplementTaskRepository(db)

    def get_all(self, skip: int = 0, limit: int = 100) -> List:
        return self.repo.get_all(skip, limit)

    def get_by_id(self, id: int) -> Optional:
        return self.repo.get_by_id(id)

    def create(self, data: SupplementTaskCreate) ->:
        return self.repo.create(data.model_dump())

    def update(self, id: int, data: SupplementTaskUpdate) -> Optional:
        return self.repo.update(id, data.model_dump(exclude_unset=True))

    def update_status(self, id: int, data: SupplementTaskStatusUpdate) -> Optional:
        return self.repo.update_status(id, StatusEnum(data.status.value))

    def delete(self, id: int) -> bool:
        return self.repo.delete(id)


class TransferRecordService:
    def __init__(self, db: Session):
        self.repo = TransferRecordRepository(db)

    def get_all(self, skip: int = 0, limit: int = 100) -> List:
        return self.repo.get_all(skip, limit)

    def get_by_id(self, id: int) -> Optional:
        return self.repo.get_by_id(id)

    def get_by_document_request(self, doc_id: int) -> List:
        return self.repo.get_by_document_request(doc_id)

    def create(self, data: TransferRecordCreate) ->:
        return self.repo.create(data.model_dump())

    def update(self, id: int, data: TransferRecordUpdate) -> Optional:
        return self.repo.update(id, data.model_dump(exclude_unset=True))

    def update_status(self, id: int, data: TransferRecordStatusUpdate) -> Optional:
        return self.repo.update_status(id, StatusEnum(data.status.value))

    def delete(self, id: int) -> bool:
        return self.repo.delete(id)


class ArchiveDirectoryService:
    def __init__(self, db: Session):
        self.repo = ArchiveDirectoryRepository(db)

    def get_all(self, skip: int = 0, limit: int = 100) -> List:
        return self.repo.get_all(skip, limit)

    def get_by_id(self, id: int) -> Optional:
        return self.repo.get_by_id(id)

    def create(self, data: ArchiveDirectoryCreate) ->:
        return self.repo.create(data.model_dump())

    def update(self, id: int, data: ArchiveDirectoryUpdate) -> Optional:
        return self.repo.update(id, data.model_dump(exclude_unset=True))

    def update_status(self, id: int, data: ArchiveDirectoryStatusUpdate) -> Optional:
        return self.repo.update_status(id, StatusEnum(data.status.value))

    def delete(self, id: int) -> bool:
        return self.repo.delete(id)


class BatchService:
    def __init__(self, db: Session):
        self.repo = BatchRepository(db)

    def get_all(self, skip: int = 0, limit: int = 100) -> List:
        return self.repo.get_all(skip, limit)

    def get_by_id(self, id: int) -> Optional:
        return self.repo.get_by_id(id)

    def create(self, data: BatchCreate) ->:
        return self.repo.create(data.model_dump())


class AuditLogService:
    def __init__(self, db: Session):
        self.repo = AuditLogRepository(db)

    def get_all(self, skip: int = 0, limit: int = 100) -> List:
        return self.repo.get_all(skip, limit)

    def get_by_entity(self, entity_type: str, entity_id: int) -> List:
        return self.repo.get_by_entity(entity_type, entity_id)

    def create_log(self, entity_type: str, entity_id: int, action: str,
                   old_value: str = None, new_value: str = None,
                   operator_id: int = None, operator_name: str = None):
        return self.repo.create({
            "entity_type": entity_type,
            "entity_id": entity_id,
            "action": action,
            "old_value": old_value,
            "new_value": new_value,
            "operator_id": operator_id,
            "operator_name": operator_name
        })


class DomainCalculationService:
    def __init__(self, db: Session):
        self.db = db
        self.doc_repo = DocumentRequestRepository(db)
        self.deadline_repo = DeadlineRepository(db)
        self.material_repo = MaterialListRepository(db)
        self.supplement_repo = SupplementTaskRepository(db)
        self.transfer_repo = TransferRecordRepository(db)

    def calculate_completion_rate(self) -> CompletionRateResponse:
        total_docs = self.doc_repo.count()
        if total_docs == 0:
            return CompletionRateResponse(
                overall_rate=0.0,
                document_request_score=0.0,
                deadline_coverage_score=0.0,
                material_completion_score=0.0,
                exception_count=0,
                breakdown={}
            )

        docs = self.doc_repo.get_all(limit=1000)
        completed_docs = len([d for d in docs if d.status == StatusEnum.completed])
        pending_docs = len([d for d in docs if d.status == StatusEnum.pending])
        blocked_docs = len([d for d in docs if d.status in [StatusEnum.blocked, StatusEnum.exception]])

        doc_score = (completed_docs / total_docs) * 100 if total_docs > 0 else 0

        deadlines = self.deadline_repo.get_all(limit=1000)
        total_deadlines = len(deadlines)
        covered_deadlines = len([d for d in deadlines if d.deadline_time is not None])
        deadline_score = (covered_deadlines / total_deadlines * 100) if total_deadlines > 0 else 0

        materials = self.material_repo.get_all(limit=1000)
        total_materials = len(materials)
        completed_materials = len([m for m in materials if m.status == StatusEnum.completed])
        material_score = (completed_materials / total_materials * 100) if total_materials > 0 else 0

        supplements = self.supplement_repo.get_all(limit=1000)
        exception_count = len([s for s in supplements if s.status == StatusEnum.exception])

        overall_rate = (doc_score + deadline_score + material_score) / 3

        return CompletionRateResponse(
            overall_rate=round(overall_rate, 2),
            document_request_score=round(doc_score, 2),
            deadline_coverage_score=round(deadline_score, 2),
            material_completion_score=round(material_score, 2),
            exception_count=exception_count,
            breakdown={
                "total_documents": total_docs,
                "completed_documents": completed_docs,
                "pending_documents": pending_docs,
                "blocked_documents": blocked_docs,
                "total_deadlines": total_deadlines,
                "covered_deadlines": covered_deadlines,
                "total_materials": total_materials,
                "completed_materials": completed_materials
            }
        )

    def check_material_exception(self, document_request_id: int = None) -> ExceptionResponse:
        affected_objects = []
        suggested_steps = []
        has_exception = False
        exception_type = None
        responsible_person = None

        materials = self.material_repo.get_all(limit=1000)
        if document_request_id:
            materials = [m for m in materials if m.document_request_id == document_request_id]

        missing_materials = [m for m in materials if m.status == StatusEnum.pending and m.deadline and m.deadline < datetime.utcnow()]
        if missing_materials:
            has_exception = True
            exception_type = "material_missing"
            responsible_person = missing_materials[0].responsible_name if missing_materials[0].responsible_name else "Unknown"
            affected_objects = [f"Material: {m.code} - {m.name}" for m in missing_materials]
            suggested_steps = [
                "联系责任人补交材料",
                "更新材料截止日期",
                "评估是否需要延期"
            ]

        deadlines = self.deadline_repo.get_all(limit=1000)
        overdue_deadlines = [d for d in deadlines if d.status == StatusEnum.pending and d.deadline_time and d.deadline_time < datetime.utcnow()]
        if overdue_deadlines:
            has_exception = True
            if exception_type:
                exception_type = "multiple_exceptions"
            else:
                exception_type = "deadline_conflict"
            affected_objects.extend([f"Deadline: {d.code} - {d.name}" for d in overdue_deadlines])
            suggested_steps.append("重新评估并排布截止日期")

        return ExceptionResponse(
            has_exception=has_exception,
            exception_type=exception_type,
            responsible_person=responsible_person,
            affected_objects=affected_objects,
            suggested_next_steps=suggested_steps
        )

    def check_batch_conflicts(self, batch_id: int) -> ExceptionResponse:
        docs = self.doc_repo.get_all(limit=1000)
        batch_docs = [d for d in docs if d.batch_id == batch_id]

        affected_objects = []
        suggested_steps = []
        has_conflict = False

        for doc in batch_docs:
            materials = self.material_repo.get_by_document_request(doc.id)
            for material in materials:
                if material.deadline and doc.deadline:
                    if material.deadline > doc.deadline:
                        has_conflict = True
                        affected_objects.append(f"材料 {material.code} 截止日期晚于文档请求 {doc.code} 截止日期")

        if has_conflict:
            suggested_steps.append("调整材料截止日期以匹配文档请求截止日期")
            return ExceptionResponse(
                has_exception=True,
                exception_type="batch_conflict",
                responsible_person=None,
                affected_objects=affected_objects,
                suggested_next_steps=suggested_steps
            )

        return ExceptionResponse(
            has_exception=False,
            exception_type=None,
            responsible_person=None,
            affected_objects=[],
            suggested_next_steps=[]
        )

    def preview_import(self, data: List[dict]) -> ImportPreviewResponse:
        valid_rows = 0
        invalid_rows = 0
        errors = []
        warnings = []

        for idx, row in enumerate(data):
            row_errors = []
            if not row.get("code"):
                row_errors.append("缺少code字段")
            if not row.get("name"):
                row_errors.append("缺少name字段")

            if row_errors:
                invalid_rows += 1
                errors.append({"row": idx + 1, "errors": row_errors})
            else:
                valid_rows += 1

        return ImportPreviewResponse(
            valid_rows=valid_rows,
            invalid_rows=invalid_rows,
            errors=errors,
            warnings=warnings
        )

    def generate_summary_report(self) -> SummaryReportResponse:
        total_docs = self.doc_repo.count()
        docs = self.doc_repo.get_all(limit=1000) if total_docs > 0 else []

        pending = len([d for d in docs if d.status == StatusEnum.pending])
        completed = len([d for d in docs if d.status == StatusEnum.completed])

        supplements = self.supplement_repo.get_all(limit=1000)
        exception_count = len([s for s in supplements if s.status == StatusEnum.exception])

        priority_queue = []
        for doc in docs:
            supplement_count = len([s for s in supplements if s.status == StatusEnum.pending])
            priority = self._calculate_priority(doc, supplement_count, exception_count)
            priority_queue.append({
                "code": doc.code,
                "name": doc.name,
                "priority": priority,
                "status": doc.status.value
            })

        priority_queue.sort(key=lambda x: x["priority"], reverse=True)

        completion_rate_calc = self.calculate_completion_rate()

        return SummaryReportResponse(
            total_document_requests=total_docs,
            pending_requests=pending,
            completed_requests=completed,
            exception_count=exception_count,
            average_completion_time=0.0,
            completion_rate=completion_rate_calc.overall_rate,
            priority_queue=priority_queue[:20]
        )

    def _calculate_priority(self, doc, supplement_count: int, exception_count: int) -> float:
        base_priority = 50.0

        if doc.status == StatusEnum.pending:
            base_priority += 20
        elif doc.status == StatusEnum.blocked:
            base_priority += 30

        if doc.deadline:
            days_until_deadline = (doc.deadline - datetime.utcnow()).days
            if days_until_deadline < 0:
                base_priority += 40
            elif days_until_deadline < 3:
                base_priority += 20
            elif days_until_deadline < 7:
                base_priority += 10

        base_priority += min(supplement_count * 2, 20)
        base_priority += min(exception_count * 5, 25)

        return round(base_priority, 2)


class UserService:
    def __init__(self, db: Session):
        self.repo = UserRepository(db)

    def get_all(self, skip: int = 0, limit: int = 100) -> List:
        return self.repo.get_all(skip, limit)

    def get_by_id(self, id: int) -> Optional:
        return self.repo.get_by_id(id)

    def create(self, name: str, email: str, role: str = None) ->:
        return self.repo.create({"name": name, "email": email, "role": role})
