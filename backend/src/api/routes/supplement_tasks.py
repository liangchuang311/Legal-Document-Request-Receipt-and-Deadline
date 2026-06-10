from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from src.db.database import get_db
from src.services.services import SupplementTaskService
from src.schemas.dto.schemas import (
    SupplementTaskCreate, SupplementTaskUpdate,
    SupplementTaskStatusUpdate, SupplementTaskResponse
)

router = APIRouter(prefix="/supplement-tasks", tags=["补件任务"])


@router.get("/", response_model=List[SupplementTaskResponse])
def list_supplement_tasks(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    service = SupplementTaskService(db)
    return service.get_all(skip, limit)


@router.get("/{task_id}", response_model=SupplementTaskResponse)
def get_supplement_task(task_id: int, db: Session = Depends(get_db)):
    service = SupplementTaskService(db)
    result = service.get_by_id(task_id)
    if not result:
        raise HTTPException(status_code=404, detail="Supplement task not found")
    return result


@router.post("/", response_model=SupplementTaskResponse, status_code=201)
def create_supplement_task(data: SupplementTaskCreate, db: Session = Depends(get_db)):
    service = SupplementTaskService(db)
    return service.create(data)


@router.put("/{task_id}", response_model=SupplementTaskResponse)
def update_supplement_task(
    task_id: int,
    data: SupplementTaskUpdate,
    db: Session = Depends(get_db)
):
    service = SupplementTaskService(db)
    result = service.update(task_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Supplement task not found")
    return result


@router.patch("/{task_id}/status", response_model=SupplementTaskResponse)
def update_supplement_task_status(
    task_id: int,
    data: SupplementTaskStatusUpdate,
    db: Session = Depends(get_db)
):
    service = SupplementTaskService(db)
    result = service.update_status(task_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Supplement task not found")
    return result


@router.delete("/{task_id}", status_code=204)
def delete_supplement_task(task_id: int, db: Session = Depends(get_db)):
    service = SupplementTaskService(db)
    if not service.delete(task_id):
        raise HTTPException(status_code=404, detail="Supplement task not found")
    return None
