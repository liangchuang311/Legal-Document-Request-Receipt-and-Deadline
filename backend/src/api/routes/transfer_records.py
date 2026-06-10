from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from src.db.database import get_db
from src.services.services import TransferRecordService
from src.schemas.dto.schemas import (
    TransferRecordCreate, TransferRecordUpdate,
    TransferRecordStatusUpdate, TransferRecordResponse
)

router = APIRouter(prefix="/transfer-records", tags=["流转记录"])


@router.get("/", response_model=List[TransferRecordResponse])
def list_transfer_records(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    service = TransferRecordService(db)
    return service.get_all(skip, limit)


@router.get("/{record_id}", response_model=TransferRecordResponse)
def get_transfer_record(record_id: int, db: Session = Depends(get_db)):
    service = TransferRecordService(db)
    result = service.get_by_id(record_id)
    if not result:
        raise HTTPException(status_code=404, detail="Transfer record not found")
    return result


@router.post("/", response_model=TransferRecordResponse, status_code=201)
def create_transfer_record(data: TransferRecordCreate, db: Session = Depends(get_db)):
    service = TransferRecordService(db)
    return service.create(data)


@router.put("/{record_id}", response_model=TransferRecordResponse)
def update_transfer_record(
    record_id: int,
    data: TransferRecordUpdate,
    db: Session = Depends(get_db)
):
    service = TransferRecordService(db)
    result = service.update(record_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Transfer record not found")
    return result


@router.patch("/{record_id}/status", response_model=TransferRecordResponse)
def update_transfer_record_status(
    record_id: int,
    data: TransferRecordStatusUpdate,
    db: Session = Depends(get_db)
):
    service = TransferRecordService(db)
    result = service.update_status(record_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Transfer record not found")
    return result


@router.delete("/{record_id}", status_code=204)
def delete_transfer_record(record_id: int, db: Session = Depends(get_db)):
    service = TransferRecordService(db)
    if not service.delete(record_id):
        raise HTTPException(status_code=404, detail="Transfer record not found")
    return None
