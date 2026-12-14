# Agreed MVP — Multilingual Academic Policy RAG Assistant

- **Parent Charter:** [docs/CHARTER.md](./CHARTER.md)
- **Competition Track:** Track B — Engineering Governance & Zero-Defect Challenge
- **Prioritization Method:** MoSCoW (`Must Have`, `Should Have`, `Won't Have (v1)`)

---

## 1. Agreed MVP Feature & Deliverable Matrix

| ID | Feature / MVP Element | Priority | Linked Issue | Primary Owner | Definition of Done (DoD) |
|---|---|---|---|---|---|
| **MVP-1** | **Repository Governance, CI & Delivery Docs** (`README.md`, `CHARTER.md`, `MVP.md`, `PRIOR_WORK.md`, `RACI.md`, `QA_CHECKLIST.md`, PR template, GitHub Actions CI) | Must Have | `#1`, `#2`, `#3`, `#5` | Baknur Aitimbet & Asylkhan Toilybekov | All governance files and docs are merged to protected `main` via peer-reviewed PRs; CI checks pass; 100% traceability verified on GitHub Projects board. |
| **MVP-2** | **Verified FastAPI Backend Scaffold & Automated Test Suite** (`src/backend/app.py` with `/health` & demo cited `/api/v1/query`, `tests/`) | Must Have | `#4` | Baknur Aitimbet | Endpoints respond with valid JSON schemas matching [ux_prototype.md](./ux_prototype.md); `pytest -v tests/` executes and passes automatically in GitHub Actions CI. |
| **MVP-3** | **PDF ETL Parser & Hierarchical Legal Chunker** (5 core AITU regulatory PDFs) | Must Have | `#6` | Asylkhan Toilybekov | All 5 pilot PDFs are parsed with preserved `Document -> Section -> Article -> Clause` metadata and Markdown table fidelity; zero corrupted chunks on validation sample. |
| **MVP-4** | **Cross-Lingual Hybrid Vector Search Engine** (Qdrant + `BGE-M3` + BM25 + `bge-reranker-v2-m3`) | Must Have | `#7` | Asylkhan Toilybekov | Kazakh, Russian, and English queries retrieve matching English regulatory clauses with Context Recall `>= 0.85` (target `>= 0.92`) and payload filtering by document ID/version. |
| **MVP-5** | **FastAPI RAG Gateway, Guardrails & Inline Citations** (Gemini 2.5 Flash, `temperature=0.0`, refusal fallback) | Must Have | `#8` | Baknur Aitimbet | Grounded answers include verbatim `[Doc, Art. X.Y]` citations; out-of-domain queries trigger strict refusal (`100%` refusal rate); TTFT `<= 600ms` via SSE. |
| **MVP-6** | **React Student Chat UI (KZ/RU/EN) & Interactive Citation Drawer** | Must Have | `#9` | Baknur Aitimbet | Student submits a query in KZ/RU/EN, receives a streamed response, and clicks an inline citation badge to inspect the verbatim clause excerpt and source PDF link. |
| **MVP-7** | **75-Question Tri-Lingual Ragas Evaluation & Client-Side Academic Calculators** (70% Attendance & Trimester GPA) | Should Have | `#10` | Asylkhan Toilybekov & Baknur Aitimbet | Benchmark report generated across 25 KZ / 25 RU / 25 EN triples against BM25 baseline; calculators match AITU 70% attendance and trimester GPA formulas. |
| **MVP-8** | **Direct LMS Moodle AITU / SIS API Integration, Telegram Bot, Native Mobile Apps & Unmoderated Web Crawling** | Won't Have (v1) | — | Deferred (v2+) | Explicitly excluded from v1 release; documented in Out-of-Scope to keep initial delivery focused, compliant, and defect-free. |

---

## 2. Rationale for Deferring Out-of-Scope Features (v2+)

Under **Track B (Engineering Governance & Zero-Defect Challenge)**, strict scope discipline is essential to prevent architectural sprawl, unreviewed shortcuts, and factual defects:

1. **Direct LMS Moodle AITU / University SIS Integration (Deferred to v2):** Integrating with internal institutional databases requires formal IT security audits, external API credentials, and student PII compliance reviews that lie outside team control and would block v1 delivery. Client-side calculators deliver immediate student value with zero PII risk.
2. **Telegram Bot & Native iOS/Android Apps (Deferred to v2):** Maintaining multiple client platforms doubles frontend and QA overhead for a 2-person team. A responsive React web platform already supports desktop and mobile browsers while enabling complex UX elements like the side-by-side Citation Drawer.
3. **Unmoderated Automated Crawling (Deferred to v2):** Automatically indexing unverified university web pages risks ingesting outdated announcements that contradict official regulations, undermining our core anti-hallucination requirement (Faithfulness `>= 0.94`).
4. **On-Premise GPU Deployment for Llama-3-8B (Deferred to v2):** Provisioning dedicated GPU infrastructure adds DevOps cost without improving v1 validation speed. Defining the abstract `BaseLLMClient` interface preserves future portability without delaying the MVP.

---

## 3. Scope Change Control Policy

Any proposed addition to `Must Have` scope after Charter sign-off must:
1. Be logged as a dedicated GitHub Issue with impact analysis on timeline and QA coverage.
2. Receive explicit agreement from both team members (Baknur Aitimbet & Asylkhan Toilybekov) and the Course Instructor / Product Owner.
3. Either defer an equivalent lower-priority item or be scheduled into the v2 backlog so WIP limits and Track B zero-defect standards remain intact.
