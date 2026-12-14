"""Automated API and guardrail verification tests for the FastAPI backend scaffold."""

from pathlib import Path
import sys

from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.backend.app import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["knowledge_base_docs"] == 5


def test_kazakh_fx_retake_query_returns_grounded_citation():
    response = client.post(
        "/api/v1/query",
        json={"query": "FX бағасын қалай қайта тапсыруға болады?"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["query_language"] == "kz"
    assert data["grounded"] is True
    assert len(data["citations"]) == 1
    assert data["citations"][0]["document_id"] == "DOC-3"
    assert data["citations"][0]["article"] == "Art. 6.1"


def test_russian_attendance_query_returns_70_percent_rule():
    response = client.post(
        "/api/v1/query",
        json={"query": "Какая минимальная посещаемость для допуска к экзамену?"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["query_language"] == "ru"
    assert data["grounded"] is True
    assert "70%" in data["answer"]
    assert data["citations"][0]["document_id"] == "DOC-1"


def test_out_of_domain_query_triggers_refusal_guardrail():
    response = client.post(
        "/api/v1/query",
        json={"query": "What is on the campus cafeteria menu today?"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["query_language"] == "en"
    assert data["grounded"] is False
    assert data["citations"] == []


def test_attendance_calculator_safe_and_ineligible_thresholds():
    safe = client.post(
        "/api/v1/calculator/attendance",
        json={"classes_per_week": 4, "trimester_weeks": 10, "hours_missed": 2},
    )
    assert safe.status_code == 200
    safe_data = safe.json()
    assert safe_data["total_trimester_hours"] == 40
    assert safe_data["max_allowed_absent_hours"] == 12
    assert safe_data["remaining_allowed_absence_hours"] == 10
    assert safe_data["current_attendance_percentage"] == 95.0
    assert safe_data["status_level"] == "Safe"
    assert safe_data["exam_eligibility"] is True

    barred = client.post(
        "/api/v1/calculator/attendance",
        json={"classes_per_week": 4, "trimester_weeks": 10, "hours_missed": 13},
    )
    assert barred.status_code == 200
    barred_data = barred.json()
    assert barred_data["current_attendance_percentage"] == 67.5
    assert barred_data["status_level"] == "Exam Ineligible"
    assert barred_data["exam_eligibility"] is False
