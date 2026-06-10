from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from src.db.database import get_db
from src.services.services import MaterialListService
from src.schemas.dto.schemas import (
    MaterialListCreate, MaterialListUpdate,
    MaterialListStatusUpdate, MaterialListResponse
)

router = APIRouter(prefix="/material-lists", tags=["材料清单"])


@router.get("/", response_model=List[MaterialListResponse])
def list_material_lists(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    service = MaterialListService(db)
    return service.get_all(skip, limit)


@router.get("/{material_id}", response_model=MaterialListResponse)
def get_material_list(material_id: int, db: Session = Depends(get_db)):
    service = MaterialListService(db)
    result = service.get_by_id(material_id)
    if not result:
        raise HTTPException(status_code=404, detail="Material list not found")
    return result


@router.post("/", response_model=MaterialListResponse, status_code=201)
def create_material_list(data: MaterialListCreate, db: Session = Depends(get_db)):
    service = MaterialListService(db)
    return service.create(data)


@router.put("/{material_id}", response_model=MaterialListResponse)
def update_material_list(
    material_id: int,
    data: MaterialListUpdate,
    db: Session = Depends(get_db)
):
    service = MaterialListService(db)
    result = service.update(material_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Material list not found")
    return result


@router.patch("/{material_id}/status", response_model=MaterialListResponse)
def update_material_list_status(
    material_id: int,
    data: MaterialListStatusUpdate,
    db: Session = Depends(get_db)
):
    service = MaterialListService(db)
    result = service.update_status(material_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Material list not found")
    return result


@router.delete("/{material_id}", status_code=204)
def delete_material_list(material_id: int, db: Session = Depends(get_db)):
    service = MaterialListService(db)
    if not service.delete(material_id):
        raise HTTPException(status_code=404, detail="Material list not found")
    return None
