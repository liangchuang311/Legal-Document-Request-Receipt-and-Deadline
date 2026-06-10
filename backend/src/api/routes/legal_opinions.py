from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from src.db.database import get_db
from src.services.services import LegalOpinionService
from src.schemas.dto.schemas import (
    LegalOpinionCreate, LegalOpinionUpdate,
    LegalOpinionStatusUpdate, LegalOpinionResponse
)

router = APIRouter(prefix="/legal-opinions", tags=["法务意见"])


@router.get("/", response_model=List[LegalOpinionResponse])
def list_legal_opinions(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    service = LegalOpinionService(db)
    return service.get_all(skip, limit)


@router.get("/{opinion_id}", response_model=LegalOpinionResponse)
def get_legal_opinion(opinion_id: int, db: Session = Depends(get_db)):
    service = LegalOpinionService(db)
    result = service.get_by_id(opinion_id)
    if not result:
        raise HTTPException(status_code=404, detail="Legal opinion not found")
    return result


@router.post("/", response_model=LegalOpinionResponse, status_code=201)
def create_legal_opinion(data: LegalOpinionCreate, db: Session = Depends(get_db)):
    service = LegalOpinionService(db)
    return service.create(data)


@router.put("/{opinion_id}", response_model=LegalOpinionResponse)
def update_legal_opinion(
    opinion_id: int,
    data: LegalOpinionUpdate,
    db: Session = Depends(get_db)
):
    service = LegalOpinionService(db)
    result = service.update(opinion_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Legal opinion not found")
    return result


@router.patch("/{opinion_id}/status", response_model=LegalOpinionResponse)
def update_legal_opinion_status(
    opinion_id: int,
    data: LegalOpinionStatusUpdate,
    db: Session = Depends(get_db)
):
    service = LegalOpinionService(db)
    result = service.update_status(opinion_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Legal opinion not found")
    return result


@router.delete("/{opinion_id}", status_code=204)
def delete_legal_opinion(opinion_id: int, db: Session = Depends(get_db)):
    service = LegalOpinionService(db)
    if not service.delete(opinion_id):
        raise HTTPException(status_code=404, detail="Legal opinion not found")
    return None
