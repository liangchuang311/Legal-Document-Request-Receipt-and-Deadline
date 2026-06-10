from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from src.db.database import get_db
from src.services.services import DeadlineService
from src.schemas.dto.schemas import (
    DeadlineCreate, DeadlineUpdate,
    DeadlineStatusUpdate, DeadlineResponse, DeadlineSnapshotResponse
)

router = APIRouter(prefix="/deadlines", tags=["截止日期"])


@router.get("/", response_model=List[DeadlineResponse])
def list_deadlines(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    service = DeadlineService(db)
    return service.get_all(skip, limit)


@router.get("/{deadline_id}", response_model=DeadlineResponse)
def get_deadline(deadline_id: int, db: Session = Depends(get_db)):
    service = DeadlineService(db)
    result = service.get_by_id(deadline_id)
    if not result:
        raise HTTPException(status_code=404, detail="Deadline not found")
    return result


@router.post("/", response_model=DeadlineResponse, status_code=201)
def create_deadline(data: DeadlineCreate, db: Session = Depends(get_db)):
    service = DeadlineService(db)
    return service.create(data)


@router.put("/{deadline_id}", response_model=DeadlineResponse)
def update_deadline(
    deadline_id: int,
    data: DeadlineUpdate,
    db: Session = Depends(get_db)
):
    service = DeadlineService(db)
    result = service.update(deadline_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Deadline not found")
    return result


@router.patch("/{deadline_id}/status", response_model=DeadlineResponse)
def update_deadline_status(
    deadline_id: int,
    data: DeadlineStatusUpdate,
    db: Session = Depends(get_db)
):
    service = DeadlineService(db)
    result = service.update_status(deadline_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Deadline not found")
    return result


@router.delete("/{deadline_id}", status_code=204)
def delete_deadline(deadline_id: int, db: Session = Depends(get_db)):
    service = DeadlineService(db)
    if not service.delete(deadline_id):
        raise HTTPException(status_code=404, detail="Deadline not found")
    return None


@router.get("/{deadline_id}/snapshots", response_model=List[DeadlineSnapshotResponse])
def get_deadline_snapshots(deadline_id: int, db: Session = Depends(get_db)):
    service = DeadlineService(db)
    return service.get_snapshots(deadline_id)
