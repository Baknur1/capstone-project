# System Requirements Specification (SRS)

---

## 1. Introduction & Project Scope

### 1.1. Purpose
This System Requirements Specification establishes the complete functional and non-functional requirements for the Multilingual Academic Policy Retrieval-Augmented Generation (RAG) Assistant for Astana IT University. Requirements are derived directly from empirical field interviews and aligned with the university's 3-year trimester academic model.

### 1.2. Scope Boundaries
The system operates exclusively within the approved institutional domain of Astana IT University. For the pilot release, knowledge ingestion is strictly bounded to 5 core English regulatory documents:
1. **AITU Academic Policy** (attendance rules, grading, academic integrity, dismissals).
2. **Student Handbook** (university services, campus life, DU portal procedures).
3. **Examination Regulations** (midterm, endterm, FX retakes, appeals, proctoring).
4. **Credit Technology Regulations** (trimester structure, ECTS credits, Add/Drop, prerequisites).
5. **Scholarship and Tuition Discount Rules** (state grant retention, academic discount thresholds).

---

## 2. Functional Requirements (FR)

Requirements are prioritized according to the industry standard MoSCoW framework:
- **M (Must Have):** Mandatory core deliverables for the initial MVP release.
- **S (Should Have):** High-priority features for the next iteration.
- **C (Could Have):** Desirable enhancements for future releases.
- **W (Won't Have this release):** Explicitly excluded from current v1 project scope.

---

### FR-01: Multilingual Natural Language Query Processing [Must Have]
- **Description:** The system must accept free-form natural language queries in Kazakh, Russian, and English without requiring users to manually select their language.
- **Specifications:**
  - Automatic language detection using fast character/n-gram heuristics with >= 98% accuracy.
  - Query cleaning, stripping harmful symbols, normalizing Kazakh cyrillic characters.
  - Query expansion for domain-specific university abbreviations (e.g. "ЦОС", "DU", "FX", "Add/Drop", "ИУП").
- **Acceptance Criteria:**
  - User can submit queries in KZ, RU, or EN interchangeably.
  - Queries containing mixed terminology (e.g. Kazakh query with English terms "FX retake") are processed seamlessly.

---

### FR-02: Cross-Lingual Semantic Retrieval [Must Have]
- **Description:** The system must match Kazakh and Russian student queries against English source document chunks in the vector store.
- **Specifications:**
  - Hybrid retrieval combining dense semantic representations (BGE-M3, 1024 dimensions) with lexical keyword matching (BM25).
  - Reciprocal Rank Fusion (RRF with $k=60$) combining top candidates from both search channels.
  - Cross-Encoder re-ranking (`bge-reranker-v2-m3`) refining top-12 candidates down to top-3 highest-scoring chunks.
- **Acceptance Criteria:**
  - Retrieval recall on Kazakh and Russian queries achieves at least 85% on the 75-question ground-truth benchmark.
  - Irrelevant or non-matching chunks receive negative or low similarity scores.

---

### FR-03: Grounded Answer Synthesis & Anti-Hallucination Guardrails [Must Have]
- **Description:** The LLM reasoning engine must generate concise, factual answers strictly derived from retrieved context chunks.
- **Specifications:**
  - Deterministic generation using temperature $= 0.0$ and top-p $= 1.0$.
  - Strict system prompt instruction: if retrieved context does not contain sufficient facts, the system must trigger an explicit refusal: "Данная информация не регламентируется академической политикой AITU / Бұл ақпарат AITU академиялық саясатында көрсетілмеген".
  - Factual thresholds (e.g. 70% attendance, FX 1-credit fee, GPA 2.00) must strictly match retrieved context.
- **Acceptance Criteria:**
  - Faithfulness score $\ge 0.94$ measured via Ragas framework.
  - Zero out-of-domain hallucinations on ungrounded test queries.

---

### FR-04: Verifiable Inline Citation & Evidence Attribution [Must Have]
- **Description:** Every substantive claim in the answer must carry an interactive citation badge linking to the source document and specific article.
- **Specifications:**
  - Inline citation format: `[Doc Title, Art. X.Y]`.
  - Clicking a citation opens a dedicated Citation Drawer in the UI displaying:
    - Official Document Name and Version/Effective Date.
    - Specific Article / Clause Number.
    - Exact verbatim text snippet from the official English policy.
- **Acceptance Criteria:**
  - 100% of generated factual answers contain at least one verifiable citation.
  - Citation text corresponds exactly to the retrieved chunk payload.

---

### FR-05: Real-time Streaming UI with Citation Drawer [Must Have]
- **Description:** Modern, responsive web interface providing real-time token streaming and interactive policy inspection.
- **Specifications:**
  - Server-Sent Events (SSE) streaming delivery for instant token rendering.
  - Visual distinction between user messages, assistant answers, and system notifications.
  - Dedicated side drawer for citation preview on both desktop and mobile viewports.
  - Clear disclaimer: "Ответ сформирован на основе официальных регламентов AITU. Для спорных ситуаций обратитесь в Деканат".
- **Acceptance Criteria:**
  - First token visible on screen within 600ms of query submission.
  - UI renders properly on desktop (1920x1080) and mobile (375x812) viewports.

---

### FR-06: Integrated Academic Regulatory Calculators [Should Have]
- **Description:** Interactive client-side utility widgets enabling students to verify numeric academic standing against policy rules.
- **Specifications:**
  - **70% Attendance Limit Calculator:** Student inputs total scheduled classes and absences; calculator outputs current attendance rate, remaining allowed absences before reaching the 30% limit, and warning status.
  - **Trimester GPA Estimator:** Student selects courses, credits, and target grades; calculator outputs term GPA and cumulative GPA trajectory according to AITU ECTS grade scale.
- **Acceptance Criteria:**
  - Calculations match the official mathematical formulas in DOC-1 Art. 4.3 and DOC-4 Art. 5.1.
  - Warning alert triggers when absences reach 25% (approaching the 30% bar threshold).

---

### FR-07: Administrative Ingestion & Document Moderation Panel [Should Have]
- **Description:** Secure administrative interface for university coordinators to manage the regulatory knowledge base.
- **Specifications:**
  - Upload interface for institutional PDF regulations.
  - Automated layout-aware PDF parsing and hierarchical chunking.
  - Metadata attribution: `document_title`, `version`, `effective_date`, `expiration_date`, `sha256_hash`.
  - One-click purge and re-indexing capability when regulations are updated.
- **Acceptance Criteria:**
  - Uploaded PDF is converted into searchable Qdrant vector chunks within 60 seconds.
  - Superseded versions are automatically marked as inactive to prevent stale chunk retrieval.

---

### FR-08: Audit Logging & Safety Telemetry [Should Have]
- **Description:** System telemetric monitoring for query performance, retrieval quality, and safety compliance.
- **Specifications:**
  - Client-side and middleware PII regex scrubbing: national identity numbers (IIN), student ID numbers, and phone numbers are stripped prior to storage.
  - Telemetry logs capture: query timestamp, detected language, retrieval latency, LLM response latency, chunk IDs utilized.
  - Raw query text is not permanently retained; only anonymized vector embeddings and aggregate statistics are stored.
- **Acceptance Criteria:**
  - PII scrubbing successfully masks test strings matching Kazakhstan IIN (12 digits) and phone numbers.
  - Latency metrics accessible via administrative dashboard.

---

## 3. Non-Functional Requirements (NFR)

### NFR-01: Performance & Latency
- **Time-to-First-Token (TTFT):** $\le 600\text{ ms}$ via Server-Sent Events.
- **Median End-to-End Latency ($P_{50}$):** $\le 1.2\text{ seconds}$.
- **95th Percentile Latency ($P_{95}$):** $\le 2.2\text{ seconds}$ under standard network conditions.
- **Maximum Acceptable Latency:** Any query exceeding $4.0\text{ seconds}$ triggers an automated performance alert.

### NFR-02: Retrieval & Answer Quality Gates
- **Faithfulness (Anti-Hallucination):** $\ge 0.94$ measured over the 75-question ground-truth benchmark suite.
- **Answer Relevance:** $\ge 0.90$.
- **Context Recall:** $\ge 0.92$ (Target; minimum acceptable $\ge 0.85$ per FR-02).
- **Context Precision@3:** $\ge 0.88$.
- **Citation Precision:** $\ge 98.5\%$ of citations link to the correct document and clause (minimum acceptable $\ge 95.0\%$).

### NFR-03: Cross-Lingual Parity
- Retrieval recall on Kazakh and Russian queries must remain within $5\%$ of native English query recall when evaluated against the same underlying regulatory facts.

### NFR-04: Availability & Fault Tolerance
- **Service Uptime:** $\ge 99.5\%$ during academic term examination sessions and registration windows.
- **Graceful Fallback:** If the external LLM inference endpoint fails or exceeds timeout (3.5s), the system must deliver the top-3 retrieved verbatim text excerpts directly to the user with a notice: "ИИ-синтез временно недоступен. Ниже приведены официальные выдержки из регламента".

### NFR-05: Security, Guardrails & Privacy
- **Prompt Injection Defense:** Input classification filter blocks adversarial prompt injection attempts (e.g. jailbreak patterns attempting to override grading policies).
- **Data Privacy:** Full compliance with academic data protection guidelines; no student credentials or session tokens transmitted to third-party LLMs.

### NFR-06: Usability & Mobile Accessibility
- Fully responsive interface optimized for mobile viewports (minimum width: 320px).
- Adherence to WCAG 2.1 AA accessibility standards (contrast ratios, keyboard navigation).
- Seamless theme switching (Dark / Light mode).

---

## 4. User Personas & Core Interaction Scenarios

### Persona 1: First-Year Undergraduate Student (Kazakh Speaker)
- **Background:** First-year software engineering student, studying under the intensive trimester system.
- **Scenario:** Receives an FX grade in Calculus 1. Submits query in Kazakh: *"FX бағасын қалай қайта тапсыруға болады және ақылы ма?"*.
- **System Response:** Explains in Kazakh that an FX permits an examination retake on a paid basis equal to 1 credit fee, cites `[DOC-3 Examination Regulations, Art. 6.1]`, and displays the citation card with the official English text.

### Persona 2: Second-Year Undergraduate Student (Russian Speaker)
- **Background:** Second-year student planning Term 6 enrollment, concerned about attendance limits.
- **Scenario:** Queries in Russian: *"Сколько занятий можно пропустить, чтобы не получить недопуск к экзамену?"*.
- **System Response:** Explains the 70% minimum attendance policy (maximum 30% unexcused absences), notes that exceeding 30% absences leads to an automatic F (0) grade, cites `[DOC-1 Academic Policy, Art. 4.3]`, and offers the interactive Attendance Calculator widget.

### Persona 3: Senior Academic Advisor & Institutional Moderator
- **Background:** Faculty advisor mentoring over 100 students, monitoring recurring confusion points.
- **Scenario:** Accesses the administrative dashboard, reviews aggregate inquiry telemetry, and notices 45 inquiries in 3 days regarding prerequisite requirements for Software Architecture.
- **Outcome:** Publishes a targeted announcement in the university LMS addressing the exact confusion point, reducing individual email inquiries by 80%.

---

## 5. Traceability Matrix: Requirements to Verification Suite

| Requirement ID | Requirement Summary | Verification Method | Mapped Benchmark Test Suite |
|---|---|---|---|
| **FR-01** | Multilingual Query Processing | Automated unit tests (language detection, character normalization) | Test cases KZ-01..25, RU-01..25, EN-01..25 |
| **FR-02** | Cross-Lingual Semantic Retrieval | Retrieval evaluation on Qdrant + BM25 against ground-truth chunks | 75 benchmark cases in `docs/verification_and_risks.md` |
| **FR-03** | Grounded Answer Generation | Ragas Faithfulness metric computation | Faithfulness evaluation threshold >= 0.94 |
| **FR-04** | Citation Attribution | Automated regex and chunk ID payload validation | Citation accuracy check (target >= 98.5%, min >= 95.0%) |
| **FR-05** | Streaming UI & Citation Drawer | End-to-end browser latency and UI rendering tests | P95 latency <= 2.2s, TTFT <= 600ms |
| **FR-06** | Academic Calculators | Mathematical unit tests for attendance and GPA formulas | Verification against DOC-1 Art. 4.3 and DOC-4 Art. 5.1 |
| **FR-07** | Admin Document Moderation | Ingestion pipeline tests, SHA-256 hash tracking | Qdrant chunk lifecycle and re-indexing tests |
| **FR-08** | Audit Logging & PII Scrubbing | Regular expression sanitization tests on synthetic PII data | Security test suite with Kazakhstan IIN patterns |
| **NFR-01** | Performance & Latency | Automated load test with 50 concurrent simulated users | Percentile latency distribution (P50, P95, P99) |
| **NFR-02** | Factual Quality Thresholds | Full Ragas benchmark run on 75 ground-truth triples | Ragas score table in `docs/verification_and_risks.md` |
| **NFR-04** | Graceful Degraded Fallback | Fault-injection test simulating LLM endpoint timeout | Fallback verbatim excerpt verification |
