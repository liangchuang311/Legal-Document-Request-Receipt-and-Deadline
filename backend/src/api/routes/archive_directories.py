from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from src.db.database import get_db
from src.services.services import ArchiveDirectoryService
from src.schemas.dto.schemas import (
    ArchiveDirectoryCreate, ArchiveDirectoryUpdate,
    ArchiveDirectoryStatusUpdate, ArchiveDirectoryResponse
)

router = APIRouter(prefix="/archive-directories", tags=["归档目录"])


@router.get("/", response_model=List[ArchiveDirectoryResponse])
def list_archive_directories(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    service = ArchiveDirectoryService(db)
    return service.get_all(skip, limit)


@router.get("/{archive_id}", response_model=ArchiveDirectoryResponse)
def get_archive_directory(archive_id: int, db: Session = Depends(get_db)):
    service = ArchiveDirectoryService(db)
    result = service.get_by_id(archive_id)
    if not result:
        raise HTTPException(status_code=404, detail="Archive directory not found")
    return result


@router.post("/", response_model=ArchiveDirectoryResponse, status_code=201)
def create_archive_directory(data: ArchiveDirectoryCreate, db: Session = Depends(get_db)):
    service = ArchiveDirectoryService(db)
    return service.create(data)


@router.put("/{archive_id}", response_model=ArchiveDirectoryResponse)
def update_archive_directory(
    archive_id: int,
    data: ArchiveDirectoryUpdate,
    db: Session = Depends(get_db)
):
    service = ArchiveDirectoryService(db)
    result = service.update(archive_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Archive directory not found")
    return result


@router.patch("/{archive_id}/status", response_model=ArchiveDirectoryResponse)
def update_archive_directory_status(
    archive_id: int,
    data: ArchiveDirectoryStatusUpdate,
    db: Session = Depends(get_db)
):
    service = ArchiveDirectoryService(db)
    result = service.update_status(archive_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Archive directory not found")
    return result


@router.delete("/{archive_id}", status_code=204)
def delete_archive_directory(archive_id: int, db: Session = Depends(get_db)):
    service = ArchiveDirectoryService(db)
    if not service.delete(archive_id):
        raise HTTPException(status_code=404, detail="Archive directory not found")
    return None
