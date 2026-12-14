# Multilingual Academic Policy RAG Assistant (AITU Handbook Platform)

[![Project: Capstone](https://img.shields.io/badge/Project-Capstone-blue.svg)](#)
[![Track: Track B](https://img.shields.io/badge/Track-Engineering%20Governance-orange.svg)](#)
[![License: Academic](https://img.shields.io/badge/License-Academic-lightgrey.svg)](#)

> **Development and evaluation of a multilingual (Russian/Kazakh/English) Retrieval-Augmented Generation assistant for answering student questions based on university regulations and academic policies**  
> *«Разработка и оценка трехязычного (русский/казахский/английский) RAG-ассистента для ответов на вопросы студентов на основе нормативных документов и академических регламентов университета»*  
> *«Университеттің нормативтік құжаттары мен академиялық ережелері негізінде студенттердің сұрақтарына жауап беретін үш тілді (орыс/қазақ/ағылшын) RAG-көмекшіні әзірлеу және бағалау»*

---

## 1. Project Overview & Problem Statement

### 1.1. Problem Statement
At **Astana IT University (AITU)**, official academic regulations, policies, grading scales, and examination procedures are published primarily in English, whereas the student body predominantly seeks advice and submits inquiries in Kazakh and Russian. Furthermore, these critical rules are dispersed across dozens of multi-page PDF documents. As a consequence:
1. **Information Asymmetry & Search Overhead:** Students struggle to locate up-to-date regulations, frequently relying on informal peer advice or unverified chat rumors.
2. **Staff Overload:** Academic advisors, curating faculty, and the Dean's Office spend upwards of 35–40% of their time answering recurring, standard procedural questions, especially during midterm examinations, registration, and final exam periods.
3. **Shortcomings of Existing Tools:** Traditional university portal search engines rely on basic keyword matching that fails with natural language questions. General-purpose public AI assistants (e.g., ChatGPT) lack access to private, versioned university documents and inevitably produce plausible hallucinations.

### 1.2. Proposed Solution
This project implements a **comprehensive web platform** powered by a cross-lingual Retrieval-Augmented Generation (RAG) architecture. The platform acts as a unified digital assistant, providing students with verified, grounded, and cited answers to academic policy inquiries in Kazakh, Russian, and English, backed by an administrative moderation dashboard for university staff.

---

## 2. Team Members & Responsibilities

**Academic Institution:** Astana IT University (AITU)  
**Department:** School of Software Engineering  
**Instructor / Product Owner:** Course Instructor

| Contributor | Role & Specialization | Key Responsibilities |
|---|---|---|
| **Baknur Aitimbet** | **Full-Stack Development, RAG Integration & System Architecture** | • System architecture modeling and web platform design<br>• Frontend engineering (React, TailwindCSS, streaming chat UI, citation drawer)<br>• Asynchronous API Gateway & backend microservices (FastAPI)<br>• Session management, caching, and rate limiting (Redis)<br>• Administrative panel for document ingestion & validation<br>• Containerization (Docker) and CI/CD pipelines |
| **Asylkhan Toilybekov** | **AI/NLP Engineering, Multilingual Vector Search & Retrieval Evaluation** | • Document ingestion pipeline (ETL, hierarchical legal text chunking)<br>• Multilingual dense embeddings evaluation (BGE-M3, Cohere Multilingual)<br>• Vector database configuration (Qdrant) and hybrid retrieval (Dense + BM25)<br>• Cross-Encoder re-ranking and anti-hallucination guardrails<br>• Quantitative benchmark creation (75 academic QA triples in KZ/RU/EN)<br>• RAG quality evaluation (Ragas framework: Faithfulness, Relevance, Recall) |

---

## 3. Technology Stack

* **Frontend Client:** React (Next.js / Vite), TailwindCSS, Lucide Icons, WebSocket / Server-Sent Events (SSE) streaming client, i18next (KZ/RU/EN localization).
* **Backend API Gateway:** Python 3.11+, FastAPI (asynchronous ASGI framework), Pydantic v2 schemas.
* **Vector Database & Search:** Qdrant (HNSW vector indexing, payload metadata filtering by language, document ID, section, and effective date).
* **AI & Orchestration:** LlamaIndex / LangChain, BGE-M3 / Cohere Multilingual dense embeddings, Cross-Encoder re-ranker.
* **LLM Engine:** Google Gemini 2.5 Flash (primary cloud LLM for high speed and multilingual fluency) with an abstracted provider pattern enabling on-premise execution via Llama-3-8B-Instruct.
* **Cache & State Store:** Redis (session states, query embedding cache, rate limiting).
* **Evaluation Framework:** Ragas / TruLens (Faithfulness, Answer Relevance, Context Recall).
* **Infrastructure:** Docker, Docker Compose, Nginx reverse proxy.

---

## 4. Project Scope & Ingestion Boundaries

For the pilot deployment (MVP), the knowledge base is scoped strictly to 5 core approved institutional documents of Astana IT University:
1. **AITU Academic Policy** (*Академическая политика AITU*) — grading, academic integrity, course registration, dismissal, readmission.
2. **Student Handbook** (*Справочник-путеводитель студента*) — university services directory, campus procedures, structural divisions.
3. **Midterm & Final Examination Regulations** (*Положение о проведении текущего контроля и промежуточной аттестации*) — FX/F retakes, appeal procedures, summer term.
4. **Credit Technology & GPA Calculation Regulations** (*Положение об организации учебного процесса по кредитной технологии*) — ECTS conversion, trimester/cumulative GPA thresholds.
5. **Scholarship & Tuition Discount Rules** (*Правила назначения академических стипендий и ректорских грантов/скидок*) — eligibility criteria, academic ranking.

---

## 5. Repository Structure

```text
capstone-project/
├── .gitignore                          <- Standardized ignore rules for Python, Node, and secrets
├── README.md                           <- Root project overview and tracking guide
├── docs/                               <- Project documentation for all development stages
│   ├── project_proposal.md             <- Project proposal, objectives, and scope
│   ├── evidence_of_relevance.md        <- Stakeholder interviews and empirical findings
│   ├── requirements_specification.md   <- Functional & non-functional requirements
│   ├── literature_review.md            <- State-of-the-art review (14 sources)
│   ├── existing_system_comparison.md   <- Benchmark matrix of comparable tools
│   ├── technology_comparison.md        <- Architectural trade-off analysis
│   ├── ux_prototype.md                 <- Interface wireframes and API I/O contracts
│   ├── verification_and_risks.md       <- Test plan, Ragas metrics, and risk register
│   └── supervisor_feedback.md          <- Architecture review & iteration log
├── diagrams/                           <- Architecture and modeling assets
│   ├── system_context.png              <- System Context Diagram export
│   ├── use_case.png                    <- Use Case Diagram export
│   ├── component_diagram.png           <- Component Diagram export
│   └── sources/                        <- Editable source diagrams (.drawio)
└── src/                                <- Source code (populated in implementation stages)
    └── .gitkeep
```

---

## 6. Project Management and Tracking

Project activities, milestones, and individual task ownership are tracked on the project task board:

* **Task Board URL:** [GitHub Projects Board](https://github.com/Baknur1/capstone-project/projects)
* **Baseline Research & Architecture Artifacts:**
  * Project Proposal & Scope (`docs/project_proposal.md`)
  * Technology Stack Evaluation & Architecture Modeling (`docs/technology_comparison.md`, `diagrams/`)
  * Verification Plan, Performance Baseline & Risk Register (`docs/verification_and_risks.md`)
  * User Interviews & Requirements Specification (`docs/evidence_of_relevance.md`, `docs/requirements_specification.md`)
  * Literature Review & Comparative System Analysis (`docs/literature_review.md`, `docs/existing_system_comparison.md`)
  * Web Platform UX Scenarios & Wireframes (`docs/ux_prototype.md`)

---

## 7. Development Status & Next Steps

* **Current Stage:** Project Initiation & Baseline Setup — Domain analysis, stakeholder discovery, architecture modeling, evaluation benchmarking design, and workspace setup.
* **Upcoming Milestones:**
  1. ETL parser implementation for AITU PDF regulations with hierarchical structural chunking.
  2. Qdrant vector database initialization with dense embeddings (`BGE-M3`) and payload filtering.
  3. FastAPI backend endpoint implementation with streaming WebSocket and citation generation.
  4. React web platform buildout (student chat, citation drawer, GPA/attendance calculators, moderator portal).
  5. Quantitative evaluation run over the 75-question ground truth benchmark using Ragas.

## 8. Installation and Setup

> **Note on Current Stage:** This baseline repository focuses on project initiation, architectural design, domain analysis, empirical evidence gathering, and delivery governance setup.

Once the implementation milestone starts, the platform will be executable using Docker Compose:

```bash
# Clone the repository
git clone https://github.com/Baknur1/capstone-project.git
cd capstone-project
```