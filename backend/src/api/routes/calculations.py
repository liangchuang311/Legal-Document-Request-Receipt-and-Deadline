from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from src.db.database import get_db
from src.services.services import DomainCalculationService, AuditLogService
from src.schemas.dto.schemas import (
    CompletionRateResponse, ExceptionResponse, ImportPreviewResponse,
    SummaryReportResponse, AuditLogResponse
)

router = APIRouter(prefix="/calculate", tags=["领域计算"])


@router.get("/completion-rate", response_model=CompletionRateResponse)
def get_completion_rate(db: Session = Depends(get_db)):
    service = DomainCalculationService(db)
    return service.calculate_completion_rate()


@router.get("/material-exception", response_model=ExceptionResponse)
def check_material_exception(
    document_request_id: int = Query(None),
    db: Session = Depends(get_db)
):
    service = DomainCalculationService(db)
    return service.check_material_exception(document_request_id)


@router.get("/batch-conflicts/{batch_id}", response_model=ExceptionResponse)
def check_batch_conflicts(batch_id: int, db: Session = Depends(get_db)):
    service = DomainCalculationService(db)
    return service.check_batch_conflicts(batch_id)


@router.post("/import-preview", response_model=ImportPreviewResponse)
def preview_import(data: List[dict], db: Session = Depends(get_db)):
    service = DomainCalculationService(db)
    return service.preview_import(data)


@router.get("/summary", response_model=SummaryReportResponse)
def get_summary(db: Session = Depends(get_db)):
    service = DomainCalculationService(db)
    return service.generate_summary_report()


audit_router = APIRouter(prefix="/audit-logs", tags=["审计日志"])


@audit_router.get("/", response_model=List[AuditLogResponse])
def list_audit_logs(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    service = AuditLogService(db)
    return service.get_all(skip, limit)


@audit_router.get("/{entity_type}/{entity_id}", response_model=List[AuditLogResponse])
def get_audit_logs_by_entity(
    entity_type: str,
    entity_id: int,
    db: Session = Depends(get_db)
):
    service = AuditLogService(db)
    return service.get_by_entity(entity_type, entity_id)
