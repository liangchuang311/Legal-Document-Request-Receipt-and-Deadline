from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum


class StatusEnum(str, Enum):
    pending = "pending"
    in_progress = "in_progress"
    completed = "completed"
    cancelled = "cancelled"
    blocked = "blocked"
    exception = "exception"
    archived = "archived"


class SourceChannelEnum(str, Enum):
    manual = "manual"
    system_import = "system_import"
    api = "api"
    batch = "batch"


class RiskLevelEnum(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"
    critical = "critical"


class DocumentRequestBase(BaseModel):
    code: str = Field(..., max_length=50)
    name: str = Field(..., max_length=200)
    responsible_name: Optional[str] = Field(None, max_length=100)
    batch_id: Optional[int] = None
    impact_scope: Optional[str] = Field(None, max_length=200)
    deadline: Optional[datetime] = None
    description: Optional[str] = None


class DocumentRequestCreate(DocumentRequestBase):
    pass


class DocumentRequestUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=200)
    responsible_name: Optional[str] = Field(None, max_length=100)
    batch_id: Optional[int] = None
    impact_scope: Optional[str] = Field(None, max_length=200)
    deadline: Optional[datetime] = None
    description: Optional[str] = None


class DocumentRequestStatusUpdate(BaseModel):
    status: StatusEnum


class DocumentRequestResponse(DocumentRequestBase):
    id: int
    status: StatusEnum
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class DeadlineBase(BaseModel):
    code: str = Field(..., max_length=50)
    name: str = Field(..., max_length=200)
    responsible_name: Optional[str] = Field(None, max_length=100)
    impact_scope: Optional[str] = Field(None, max_length=200)
    deadline_time: Optional[datetime] = None
    source_channel: SourceChannelEnum = SourceChannelEnum.manual


class DeadlineCreate(DeadlineBase):
    pass


class DeadlineUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=200)
    responsible_name: Optional[str] = Field(None, max_length=100)
    impact_scope: Optional[str] = Field(None, max_length=200)
    deadline_time: Optional[datetime] = None
    source_channel: Optional[SourceChannelEnum] = None


class DeadlineStatusUpdate(BaseModel):
    status: StatusEnum


class DeadlineResponse(DeadlineBase):
    id: int
    status: StatusEnum
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class MaterialListBase(BaseModel):
    code: str = Field(..., max_length=50)
    name: str = Field(..., max_length=200)
    responsible_name: Optional[str] = Field(None, max_length=100)
    deadline: Optional[datetime] = None
    source_channel: SourceChannelEnum = SourceChannelEnum.manual
    amount: Optional[float] = None
    quantity: Optional[int] = None
    document_request_id: Optional[int] = None


class MaterialListCreate(MaterialListBase):
    pass


class MaterialListUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=200)
    responsible_name: Optional[str] = Field(None, max_length=100)
    deadline: Optional[datetime] = None
    source_channel: Optional[SourceChannelEnum] = None
    amount: Optional[float] = None
    quantity: Optional[int] = None
    document_request_id: Optional[int] = None


class MaterialListStatusUpdate(BaseModel):
    status: StatusEnum


class MaterialListResponse(MaterialListBase):
    id: int
    status: StatusEnum
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class BusinessBackgroundBase(BaseModel):
    code: str = Field(..., max_length=50)
    name: str = Field(..., max_length=200)
    responsible_name: Optional[str] = Field(None, max_length=100)
    source_channel: SourceChannelEnum = SourceChannelEnum.manual
    amount: Optional[float] = None
    version: int = 1


class BusinessBackgroundCreate(BusinessBackgroundBase):
    pass


class BusinessBackgroundUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=200)
    responsible_name: Optional[str] = Field(None, max_length=100)
    source_channel: Optional[SourceChannelEnum] = None
    amount: Optional[float] = None


class BusinessBackgroundStatusUpdate(BaseModel):
    status: StatusEnum


class BusinessBackgroundResponse(BusinessBackgroundBase):
    id: int
    status: StatusEnum
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class LegalOpinionBase(BaseModel):
    code: str = Field(..., max_length=50)
    name: str = Field(..., max_length=200)
    responsible_name: Optional[str] = Field(None, max_length=100)
    amount: Optional[float] = None
    version: int = 1
    risk_level: RiskLevelEnum = RiskLevelEnum.low
    content: Optional[str] = None


class LegalOpinionCreate(LegalOpinionBase):
    pass


class LegalOpinionUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=200)
    responsible_name: Optional[str] = Field(None, max_length=100)
    amount: Optional[float] = None
    risk_level: Optional[RiskLevelEnum] = None
    content: Optional[str] = None


class LegalOpinionStatusUpdate(BaseModel):
    status: StatusEnum


class LegalOpinionResponse(LegalOpinionBase):
    id: int
    status: StatusEnum
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class SupplementTaskBase(BaseModel):
    code: str = Field(..., max_length=50)
    name: str = Field(..., max_length=200)
    responsible_name: Optional[str] = Field(None, max_length=100)
    version: int = 1
    risk_level: RiskLevelEnum = RiskLevelEnum.low
    conclusion: Optional[str] = None


class SupplementTaskCreate(SupplementTaskBase):
    pass


class SupplementTaskUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=200)
    responsible_name: Optional[str] = Field(None, max_length=100)
    risk_level: Optional[RiskLevelEnum] = None
    conclusion: Optional[str] = None


class SupplementTaskStatusUpdate(BaseModel):
    status: StatusEnum


class SupplementTaskResponse(SupplementTaskBase):
    id: int
    status: StatusEnum
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class TransferRecordBase(BaseModel):
    code: str = Field(..., max_length=50)
    name: str = Field(..., max_length=200)
    responsible_name: Optional[str] = Field(None, max_length=100)
    risk_level: RiskLevelEnum = RiskLevelEnum.low
    conclusion: Optional[str] = None
    review_comment: Optional[str] = None
    document_request_id: Optional[int] = None


class TransferRecordCreate(TransferRecordBase):
    pass


class TransferRecordUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=200)
    responsible_name: Optional[str] = Field(None, max_length=100)
    risk_level: Optional[RiskLevelEnum] = None
    conclusion: Optional[str] = None
    review_comment: Optional[str] = None
    document_request_id: Optional[int] = None


class TransferRecordStatusUpdate(BaseModel):
    status: StatusEnum


class TransferRecordResponse(TransferRecordBase):
    id: int
    status: StatusEnum
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ArchiveDirectoryBase(BaseModel):
    code: str = Field(..., max_length=50)
    name: str = Field(..., max_length=200)
    responsible_name: Optional[str] = Field(None, max_length=100)
    conclusion: Optional[str] = None
    review_comment: Optional[str] = None
    evidence_link: Optional[str] = Field(None, max_length=500)


class ArchiveDirectoryCreate(ArchiveDirectoryBase):
    pass


class ArchiveDirectoryUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=200)
    responsible_name: Optional[str] = Field(None, max_length=100)
    conclusion: Optional[str] = None
    review_comment: Optional[str] = None
    evidence_link: Optional[str] = Field(None, max_length=500)


class ArchiveDirectoryStatusUpdate(BaseModel):
    status: StatusEnum


class ArchiveDirectoryResponse(ArchiveDirectoryBase):
    id: int
    status: StatusEnum
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class BatchBase(BaseModel):
    code: str = Field(..., max_length=50)
    name: str = Field(..., max_length=200)


class BatchCreate(BatchBase):
    pass


class BatchResponse(BatchBase):
    id: int
    status: StatusEnum
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class DeadlineSnapshotBase(BaseModel):
    deadline_id: int
    old_value: Optional[str] = None
    new_value: Optional[str] = None
    reason: Optional[str] = None
    reviewer_name: Optional[str] = None


class DeadlineSnapshotResponse(DeadlineSnapshotBase):
    id: int
    reviewer_id: Optional[int]
    created_at: datetime

    class Config:
        from_attributes = True


class AuditLogResponse(BaseModel):
    id: int
    entity_type: str
    entity_id: int
    action: str
    old_value: Optional[str]
    new_value: Optional[str]
    operator_id: Optional[int]
    operator_name: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class CompletionRateResponse(BaseModel):
    overall_rate: float
    document_request_score: float
    deadline_coverage_score: float
    material_completion_score: float
    exception_count: int
    breakdown: dict


class ExceptionResponse(BaseModel):
    has_exception: bool
    exception_type: Optional[str]
    responsible_person: Optional[str]
    affected_objects: List[str]
    suggested_next_steps: List[str]


class ImportPreviewResponse(BaseModel):
    valid_rows: int
    invalid_rows: int
    errors: List[dict]
    warnings: List[dict]


class SummaryReportResponse(BaseModel):
    total_document_requests: int
    pending_requests: int
    completed_requests: int
    exception_count: int
    average_completion_time: float
    completion_rate: float
    priority_queue: List[dict]


class PaginatedResponse(BaseModel):
    items: List
    total: int
    page: int
    page_size: int
    total_pages: int
