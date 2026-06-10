from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from src.db.database import get_db
from src.services.services import DocumentRequestService
from src.schemas.dto.schemas import (
    DocumentRequestCreate, DocumentRequestUpdate,
    DocumentRequestStatusUpdate, DocumentRequestResponse, StatusEnum
)

router = APIRouter(prefix="/document-requests", tags=["文档请求"])


@router.get("/", response_model=List[DocumentRequestResponse])
def list_document_requests(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    service = DocumentRequestService(db)
    return service.get_all(skip, limit)


@router.get("/{doc_id}", response_model=DocumentRequestResponse)
def get_document_request(doc_id: int, db: Session = Depends(get_db)):
    service = DocumentRequestService(db)
    result = service.get_by_id(doc_id)
    if not result:
        raise HTTPException(status_code=404, detail="Document request not found")
    return result


@router.post("/", response_model=DocumentRequestResponse, status_code=201)
def create_document_request(data: DocumentRequestCreate, db: Session = Depends(get_db)):
    service = DocumentRequestService(db)
    return service.create(data)


@router.put("/{doc_id}", response_model=DocumentRequestResponse)
def update_document_request(
    doc_id: int,
    data: DocumentRequestUpdate,
    db: Session = Depends(get_db)
):
    service = DocumentRequestService(db)
    result = service.update(doc_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Document request not found")
    return result


@router.patch("/{doc_id}/status", response_model=DocumentRequestResponse)
def update_document_request_status(
    doc_id: int,
    data: DocumentRequestStatusUpdate,
    db: Session = Depends(get_db)
):
    service = DocumentRequestService(db)
    result = service.update_status(doc_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Document request not found")
    return result


@router.delete("/{doc_id}", status_code=204)
def delete_document_request(doc_id: int, db: Session = Depends(get_db)):
    service = DocumentRequestService(db)
    if not service.delete(doc_id):
        raise HTTPException(status_code=404, detail="Document request not found")
    return None
