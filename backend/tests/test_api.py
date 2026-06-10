import pytest
from fastapi.testclient import TestClient


def test_health_check(test_client):
    response = test_client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_root(test_client):
    response = test_client.get("/")
    assert response.status_code == 200
    assert "法务文档请求收件与截止日期业务链路看板 API" in response.json()["message"]


def test_create_document_request(test_client):
    payload = {
        "code": "DOC-TEST-001",
        "name": "测试文档请求",
        "responsible_name": "张三",
        "impact_scope": "测试部门",
        "deadline": "2024-12-31T23:59:59"
    }
    response = test_client.post("/document-requests/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["code"] == "DOC-TEST-001"
    assert data["name"] == "测试文档请求"


def test_list_document_requests(test_client):
    payload = {
        "code": "DOC-TEST-002",
        "name": "测试文档请求2",
    }
    test_client.post("/document-requests/", json=payload)

    response = test_client.get("/document-requests/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1


def test_get_document_request_not_found(test_client):
    response = test_client.get("/document-requests/99999")
    assert response.status_code == 404


def test_create_deadline(test_client):
    payload = {
        "code": "DDL-TEST-001",
        "name": "测试截止日期",
        "responsible_name": "李四",
        "deadline_time": "2024-12-31T23:59:59"
    }
    response = test_client.post("/deadlines/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["code"] == "DDL-TEST-001"


def test_create_material_list(test_client):
    payload = {
        "code": "MAT-TEST-001",
        "name": "测试材料",
        "responsible_name": "王五",
        "amount": 1000.00
    }
    response = test_client.post("/material-lists/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["code"] == "MAT-TEST-001"
    assert data["amount"] == 1000.00


def test_completion_rate_endpoint(test_client):
    response = test_client.get("/calculate/completion-rate")
    assert response.status_code == 200
    data = response.json()
    assert "overall_rate" in data
    assert "document_request_score" in data
    assert "deadline_coverage_score" in data
    assert "material_completion_score" in data


def test_summary_endpoint(test_client):
    response = test_client.get("/calculate/summary")
    assert response.status_code == 200
    data = response.json()
    assert "total_document_requests" in data
    assert "pending_requests" in data
    assert "completed_requests" in data
    assert "completion_rate" in data
    assert "priority_queue" in data


def test_audit_logs_endpoint(test_client):
    response = test_client.get("/audit-logs/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
