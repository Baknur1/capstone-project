"""Minimal FastAPI backend scaffold for AITU Multilingual Academic Policy RAG Assistant.

Implements MVP-2 verified API contracts (health check, grounded policy query demo with
anti-hallucination refusal guardrail, and AITU 70% attendance trimester calculator).
"""

from math import floor
from typing import Literal, Optional

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="AITU Multilingual Academic Policy RAG Gateway",
    version="0.1.0-mvp-scaffold",
    description="Cross-lingual (KZ/RU/EN) academic policy retrieval gateway with verifiable citations.",
)

KAZAKH_CHARS = set("әғқңөұүһіӘҒҚҢӨҰҮҺІ")
CYRILLIC_RANGE = range(0x0400, 0x0500)


def detect_language(text: str) -> Literal["kz", "ru", "en"]:
    """Detect query language using lightweight script heuristics."""
    if any(ch in KAZAKH_CHARS for ch in text):
        return "kz"
    if any(ord(ch) in CYRILLIC_RANGE for ch in text):
        return "ru"
    return "en"


class QueryRequest(BaseModel):
    query: str = Field(..., min_length=2, max_length=1000)
    language_override: Optional[Literal["kz", "ru", "en"]] = None


class Citation(BaseModel):
    document_id: str
    document_title: str
    article: str
    verbatim_excerpt: str
    confidence: float


class QueryResponse(BaseModel):
    query_language: Literal["kz", "ru", "en"]
    grounded: bool
    answer: str
    citations: list[Citation]


class AttendanceRequest(BaseModel):
    classes_per_week: int = Field(..., ge=1, le=20)
    trimester_weeks: int = Field(default=10, ge=1, le=15)
    hours_missed: int = Field(default=0, ge=0)


class AttendanceResponse(BaseModel):
    total_trimester_hours: int
    hours_missed: int
    current_attendance_percentage: float
    max_allowed_absent_hours: int
    remaining_allowed_absence_hours: int
    status_level: Literal["Safe", "Caution", "Exam Ineligible"]
    exam_eligibility: bool


@app.get("/health")
def health_check() -> dict:
    """Service liveness endpoint for CI and container probes."""
    return {
        "status": "ok",
        "service": "aitu-academic-rag-gateway",
        "version": app.version,
        "knowledge_base_docs": 5,
    }


@app.post("/api/v1/query", response_model=QueryResponse)
def query_policy(payload: QueryRequest) -> QueryResponse:
    """Grounded demo policy query endpoint with strict out-of-domain refusal guardrail."""
    lang = payload.language_override or detect_language(payload.query)
    q = payload.query.lower()

    if any(token in q for token in ("fx", "retake", "пересдач", "қайта тапсыру")):
        citation = Citation(
            document_id="DOC-3",
            document_title="Midterm & Final Examination Regulations",
            article="Art. 6.1",
            verbatim_excerpt=(
                "An FX grade (25-49%) grants the right to retake the final examination "
                "once on a paid basis equal to 1 academic credit."
            ),
            confidence=0.96,
        )
        answers = {
            "kz": "FX бағасы (25-49%) алған студент 1 академиялық кредит құнын төлеп, қорытынды емтиханды 1 рет қайта тапсыра алады [DOC-3, Art. 6.1].",
            "ru": "При оценке FX (25-49%) студент имеет право один раз пересдать финальный экзамен на платной основе (стоимость 1 академического кредита) [DOC-3, Art. 6.1].",
            "en": "An FX grade (25-49%) allows one paid final exam retake equal to the fee of 1 academic credit [DOC-3, Art. 6.1].",
        }
        return QueryResponse(
            query_language=lang,
            grounded=True,
            answer=answers[lang],
            citations=[citation],
        )

    if any(token in q for token in ("attendance", "70%", "посещаем", "пропуск", "сабақтан қалу", "қатысу")):
        citation = Citation(
            document_id="DOC-1",
            document_title="AITU Academic Policy",
            article="Art. 4.3",
            verbatim_excerpt=(
                "Students must maintain at least 70% attendance (maximum 30% absences) "
                "across the 10-week trimester to remain eligible for final examinations."
            ),
            confidence=0.97,
        )
        answers = {
            "kz": "Емтиханға жіберілу үшін триместр бойынша сабаққа қатысу кемінде 70% болуы тиіс (рұқсат етілген босату шегі — 30%) [DOC-1, Art. 4.3].",
            "ru": "Для допуска к экзамену минимальная посещаемость за 10-недельный триместр составляет 70% (допускается не более 30% пропусков) [DOC-1, Art. 4.3].",
            "en": "Minimum attendance is 70% across the 10-week trimester (at most 30% absences) to remain exam-eligible [DOC-1, Art. 4.3].",
        }
        return QueryResponse(
            query_language=lang,
            grounded=True,
            answer=answers[lang],
            citations=[citation],
        )

    refusals = {
        "kz": "Бұл ақпарат AITU академиялық саясатында көрсетілмеген. Нақтылау үшін Деканатқа немесе эдвайзерге хабарласыңыз.",
        "ru": "Данная информация не регламентируется академической политикой AITU. Для уточнения обратитесь в Деканат или к эдвайзеру.",
        "en": "This inquiry is not covered by the indexed AITU academic regulations. Please consult the Dean's Office or your Academic Advisor.",
    }
    return QueryResponse(
        query_language=lang,
        grounded=False,
        answer=refusals[lang],
        citations=[],
    )


@app.post("/api/v1/calculator/attendance", response_model=AttendanceResponse)
def calculate_attendance(payload: AttendanceRequest) -> AttendanceResponse:
    """Compute AITU 70% minimum attendance threshold (30% max absence limit)."""
    total_hours = payload.classes_per_week * payload.trimester_weeks
    missed = min(payload.hours_missed, total_hours)
    max_absent = floor(total_hours * 0.30)
    remaining = max(0, max_absent - missed)
    attendance_pct = round(((total_hours - missed) / total_hours) * 100.0, 2)
    absence_pct = 100.0 - attendance_pct

    if missed > max_absent or attendance_pct < 70.0:
        status: Literal["Safe", "Caution", "Exam Ineligible"] = "Exam Ineligible"
        eligible = False
    elif absence_pct >= 25.0:
        status = "Caution"
        eligible = True
    else:
        status = "Safe"
        eligible = True

    return AttendanceResponse(
        total_trimester_hours=total_hours,
        hours_missed=missed,
        current_attendance_percentage=attendance_pct,
        max_allowed_absent_hours=max_absent,
        remaining_allowed_absence_hours=remaining,
        status_level=status,
        exam_eligibility=eligible,
    )
