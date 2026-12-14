# Multilingual Academic Policy RAG Assistant (AITU Handbook Platform)

[![CLO: CLO1 & CLO3](https://img.shields.io/badge/CLO-CLO1%20%26%20CLO3-blue.svg)](#1-clo1--clo3-submission-evidence-package)
[![Track B: Engineering Governance](https://img.shields.io/badge/Track%20B-Engineering%20Governance%20%26%20Zero--Defect-orange.svg)](#4-branching-pr--track-b-governance-policy)
[![Protected Branch: main](https://img.shields.io/badge/main-Protected%20(0%20Direct%20Pushes)-brightgreen.svg)](#4-branching-pr--track-b-governance-policy)

> **Development and evaluation of a multilingual (Russian/Kazakh/English) Retrieval-Augmented Generation assistant for answering student questions based on university regulations and academic policies.**

---

## 1. CLO1 & CLO3 Submission Evidence Package

| # | Required Deliverable | CLO Focus | Repository Artifact / Link |
|---|---|---|---|
| **1** | **Project Charter** (all 5 mandatory sections) | CLO1 | [docs/CHARTER.md](./docs/CHARTER.md) |
| **2** | **Agreed MVP** (MoSCoW priorities, DoD & v2 deferral rationale) | CLO1 | [docs/MVP.md](./docs/MVP.md) |
| **3** | **Prior-Work Snapshot** (baseline commit `5818c01`, prior assets & risks) | CLO3 | [docs/PRIOR_WORK.md](./docs/PRIOR_WORK.md) |
| **4** | **Repository & Task Board Setup** (PR template, CI, QA checklist, board) | CLO3 | [.github/pull_request_template.md](./.github/pull_request_template.md) · [.github/workflows/governance-ci.yml](./.github/workflows/governance-ci.yml) · [docs/QA_CHECKLIST.md](./docs/QA_CHECKLIST.md) · [GitHub Projects Board](https://github.com/Baknur1/capstone-project/projects) |
| **5** | **Individual Responsibilities (RACI / Ownership)** | CLO3 | [docs/RACI.md](./docs/RACI.md) |
| **Audit** | **Full Traceability Matrix (`Charter -> Issue -> PR -> Commit`)** | CLO1, CLO3 | [docs/SUBMISSION_EVIDENCE.md](./docs/SUBMISSION_EVIDENCE.md) |

---

## 2. Project Overview & Problem Statement

At **Astana IT University (AITU)**, official academic regulations, grading scales, attendance thresholds (70% minimum attendance / 30% maximum absence limit), and examination procedures are published primarily in English across lengthy PDFs, whereas students predominantly submit inquiries in Kazakh and Russian.

- **Search Friction:** Keyword search in **LMS Moodle AITU** and static portals fails on cross-lingual natural-language questions.
- **Staff Overload:** Academic advisors and Dean's Office personnel spend 35–40% of their working hours answering recurring procedural questions.
- **Hallucination Risk in General AI:** Public LLMs lack access to internal, version-controlled AITU documents and fabricate rules from external universities.

**Proposed Solution:** A cross-lingual (KZ/RU/EN) Retrieval-Augmented Generation (RAG) web platform grounded strictly in 5 approved AITU regulatory documents, providing verifiable inline clause citations (`[Doc, Art. X.Y]`), anti-hallucination guardrails (`temperature=0.0` + refusal fallback), and integrated client-side academic calculators (70% attendance & trimester GPA).

---

## 3. Team Members & Responsibilities

**Institution:** Astana IT University (AITU), School of Software Engineering  
**Instructor / Product Owner:** Course Instructor

| Contributor | GitHub | Role & Specialization | Primary Deliverables |
|---|---|---|---|
| **Baknur Aitimbet** | `@Baknur1` | Team Lead, Full-Stack Architecture & DevOps Governance | `CHARTER.md`, `MVP.md`, Branch Protection, PR template, CI workflow, FastAPI gateway (`src/backend/`), React UI & Citation Drawer, peer reviews |
| **Asylkhan Toilybekov** | `@Asyk0405` | AI/NLP Engineering, Vector Retrieval, QA & Documentation | `PRIOR_WORK.md`, `RACI.md`, `README.md`, `SUBMISSION_EVIDENCE.md`, PDF ETL & hierarchical chunking, Qdrant + `BGE-M3` hybrid retrieval, 75-question Ragas benchmark, peer reviews |

Full RACI ownership and unavailability handoff protocol: [docs/RACI.md](./docs/RACI.md).

---

## 4. Branching, PR & Track B Governance Policy

This repository strictly enforces **Track B (Engineering Governance & Zero-Defect Challenge)**:

1. **Zero Direct Pushes to `main`:** Protected via GitHub Branch Protection (`Require a pull request before merging`, `Require approvals = 1`, `Dismiss stale approvals`, `Do not allow bypassing the above settings`, force-push & deletion blocked).
2. **Feature Branch Naming:** `<type>/<issue-id>-<short-slug>` (e.g., `chore/1-repo-governance-ci`, `docs/2-charter-and-mvp`, `feat/4-backend-scaffold-tests`).
3. **Issue-Linked Commits & PRs:** Every commit references its GitHub Issue (`(#N)`) and every PR uses [.github/pull_request_template.md](./.github/pull_request_template.md) with `Closes #N`.
4. **Automated & Manual QA Gates:** GitHub Actions ([governance-ci.yml](./.github/workflows/governance-ci.yml)) runs **PR Traceability Check** and **Automated Governance & Unit Tests** (`pytest -v tests/`) on every PR; peer reviewers verify [docs/QA_CHECKLIST.md](./docs/QA_CHECKLIST.md) before approving.
5. **Task Board Hygiene:** [GitHub Projects Board](https://github.com/Baknur1/capstone-project/projects) tracks columns `Charter & Setup`, `To Do (MVP)`, `In Progress` (WIP limit `<= 2` tasks/person), `Review / QA`, and `Done` with `Assignee`, `Priority (P1/P2)`, `CLO Tag`, and `Due Date`.

---

## 5. Technology Stack & Pilot Scope

- **Frontend:** React (Next.js / Vite), TailwindCSS, SSE/WebSocket streaming client, i18next (KZ/RU/EN).
- **Backend API Gateway:** Python 3.11+, FastAPI, Pydantic v2, Redis cache & rate limiting.
- **Vector Search & AI:** Qdrant (HNSW + payload filtering), `BGE-M3` + BM25 hybrid retrieval, `bge-reranker-v2-m3`, Google Gemini 2.5 Flash (with abstract `BaseLLMClient` fallback to Llama-3-8B-Instruct), Ragas evaluation.
- **Pilot Knowledge Base (5 Core AITU Regulations):** Academic Policy, Student Handbook, Midterm & Final Examination Regulations, Credit Technology & GPA Regulations, Scholarship & Tuition Discount Rules.

---

## 6. Repository Structure

```text
capstone-project/
├── .github/
│   ├── pull_request_template.md        <- Track B standardized PR & QA template
│   └── workflows/
│       └── governance-ci.yml           <- Automated PR traceability & pytest CI
├── .gitignore                          <- Python, Node, secrets & cache ignore rules
├── README.md                           <- Project overview & CLO1/CLO3 evidence index
├── requirements.txt                    <- Backend scaffold & pytest dependencies (PR #9)
├── docs/
│   ├── CHARTER.md                      <- CLO1: Unified 5-section Project Charter
│   ├── MVP.md                          <- CLO1: Agreed MVP matrix, DoD & v2 rationale
│   ├── PRIOR_WORK.md                   <- CLO3: Baseline snapshot at commit 5818c01
│   ├── RACI.md                         <- CLO3: Individual responsibilities & handoff plan
│   ├── QA_CHECKLIST.md                 <- Track B: Automated & manual QA gates
│   ├── SUBMISSION_EVIDENCE.md          <- End-to-end Charter -> Issue -> PR -> Commit audit
│   ├── project_proposal.md             <- Prior work: Initial proposal
│   ├── evidence_of_relevance.md        <- Prior work: Stakeholder interviews
│   ├── requirements_specification.md   <- Prior work: SRS (FR-01..08, NFR-01..06)
│   ├── literature_review.md            <- Prior work: 14-paper RAG review
│   ├── existing_system_comparison.md   <- Prior work: 4-system benchmark matrix
│   ├── technology_comparison.md        <- Prior work: Tech stack trade-offs
│   ├── ux_prototype.md                 <- Prior work: UI wireframes & API contracts
│   ├── verification_and_risks.md       <- Prior work: 75-question benchmark & risk register
│   ├── supervisor_feedback.md          <- Prior work: Architecture review log
│   └── assets/wireframes/              <- 5 UI wireframe screen exports
├── diagrams/
│   ├── system_context.png              <- C4 System Context Diagram
│   ├── use_case.png                    <- UML Use Case Diagram (70% attendance aligned)
│   ├── component_diagram.png           <- 4-Layer Component Architecture Diagram
│   └── sources/                        <- Editable .drawio sources
├── src/
│   └── backend/                        <- FastAPI gateway scaffold (`app.py`, PR #9)
└── tests/
    ├── test_governance.py              <- Automated layout, link & secret checks
    └── test_api.py                     <- Automated FastAPI endpoint & guardrail tests (PR #9)
```

---

## 7. Quick Start & Local Verification

```bash
# Clone the repository
git clone https://github.com/Baknur1/capstone-project.git
cd capstone-project

# Verify baseline snapshot integrity (Prior-Work state)
git show --stat 5818c01

# Verify zero direct pushes to main after baseline
git log --first-parent --oneline 5818c01..main

# Install dependencies and run automated QA test suite
pip install -r requirements.txt
pytest -v tests/
```
