from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from src.db.database import get_db
from src.services.services import BusinessBackgroundService
from src.schemas.dto.schemas import (
    BusinessBackgroundCreate, BusinessBackgroundUpdate,
    BusinessBackgroundStatusUpdate, BusinessBackgroundResponse
)

router = APIRouter(prefix="/business-backgrounds", tags=["业务背景"])


@router.get("/", response_model=List[BusinessBackgroundResponse])
def list_business_backgrounds(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    service = BusinessBackgroundService(db)
    return service.get_all(skip, limit)


@router.get("/{bg_id}", response_model=BusinessBackgroundResponse)
def get_business_background(bg_id: int, db: Session = Depends(get_db)):
    service = BusinessBackgroundService(db)
    result = service.get_by_id(bg_id)
    if not result:
        raise HTTPException(status_code=404, detail="Business background not found")
    return result


@router.post("/", response_model=BusinessBackgroundResponse, status_code=201)
def create_business_background(data: BusinessBackgroundCreate, db: Session = Depends(get_db)):
    service = BusinessBackgroundService(db)
    return service.create(data)


@router.put("/{bg_id}", response_model=BusinessBackgroundResponse)
def update_business_background(
    bg_id: int,
    data: BusinessBackgroundUpdate,
    db: Session = Depends(get_db)
):
    service = BusinessBackgroundService(db)
    result = service.update(bg_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Business background not found")
    return result


@router.patch("/{bg_id}/status", response_model=BusinessBackgroundResponse)
def update_business_background_status(
    bg_id: int,
    data: BusinessBackgroundStatusUpdate,
    db: Session = Depends(get_db)
):
    service = BusinessBackgroundService(db)
    result = service.update_status(bg_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Business background not found")
    return result


@router.delete("/{bg_id}", status_code=204)
def delete_business_background(bg_id: int, db: Session = Depends(get_db)):
    service = BusinessBackgroundService(db)
    if not service.delete(bg_id):
        raise HTTPException(status_code=404, detail="Business background not found")
    return None
