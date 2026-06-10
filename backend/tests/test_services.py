import pytest
from src.services.services import DomainCalculationService
from src.models.models import StatusEnum


def test_calculate_completion_rate_empty(db_session):
    service = DomainCalculationService(db_session)
    result = service.calculate_completion_rate()

    assert result.overall_rate == 0.0
    assert result.document_request_score == 0.0
    assert result.deadline_coverage_score == 0.0
    assert result.material_completion_score == 0.0
    assert result.exception_count == 0


def test_check_material_exception_no_exception(db_session):
    service = DomainCalculationService(db_session)
    result = service.check_material_exception()

    assert result.has_exception == False
    assert result.exception_type == None
    assert len(result.affected_objects) == 0
    assert len(result.suggested_next_steps) == 0


def test_preview_import_valid_data(db_session):
    service = DomainCalculationService(db_session)
    data = [
        {"code": "DOC-001", "name": "Test Document"},
        {"code": "DOC-002", "name": "Another Document"},
    ]
    result = service.preview_import(data)

    assert result.valid_rows == 2
    assert result.invalid_rows == 0
    assert len(result.errors) == 0


def test_preview_import_invalid_data(db_session):
    service = DomainCalculationService(db_session)
    data = [
        {"code": "", "name": "Missing Code"},
        {"name": "Missing Code Too"},
        {"code": "DOC-003", "name": ""},
    ]
    result = service.preview_import(data)

    assert result.valid_rows == 0
    assert result.invalid_rows == 3
    assert len(result.errors) == 3


def test_generate_summary_report_structure(db_session):
    service = DomainCalculationService(db_session)
    result = service.generate_summary_report()

    assert result.total_document_requests == 0
    assert result.pending_requests == 0
    assert result.completed_requests == 0
    assert result.exception_count == 0
    assert result.average_completion_time == 0.0
    assert result.completion_rate == 0.0
    assert isinstance(result.priority_queue, list)


def test_priority_calculation(db_session):
    from src.models.models import DocumentRequest

    doc = DocumentRequest(
        code="DOC-PRIO-001",
        name="Priority Test",
        status=StatusEnum.pending
    )
    db_session.add(doc)
    db_session.commit()

    service = DomainCalculationService(db_session)
    priority = service._calculate_priority(doc, 5, 2)

    assert priority > 0
    assert priority <= 100
