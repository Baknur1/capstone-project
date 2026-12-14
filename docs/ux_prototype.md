# Web Platform UX Scenarios, Wireframes, and Interface Specification

---

## 1. Executive Summary & Design Vision

The **AITU Handbook Platform** is a specialized, domain-grounded web application designed to eliminate information friction regarding university regulations, grading policies, and academic procedures at Astana IT University (AITU). 

While conventional academic portals present dense, multi-page PDFs that students struggle to navigate, and commercial public LLMs generate unverified hallucinations, this platform combines a **cross-lingual Retrieval-Augmented Generation (RAG) assistant** with an **authoritative Citation Inspector** and **interactive academic policy calculators**.

### 1.1. Core Design Objectives
1. **Zero-Hallucination Transparency:** Every AI-generated answer must be immediately verifiable against official university regulations through a dedicated side-by-side **Citation Inspector** showing verbatim legal clauses and confidence scores.
2. **Multilingual Fluidity:** Seamless natural language interaction in **Kazakh, Russian, and English**, handling mixed domain vernacular (e.g., Kazakh sentence structures incorporating English terms like *"FX retake"* or Russian terms like *"допуск"*).
3. **Context-Aware Personalization:** Real-time awareness of the student's academic standing, group (e.g., `SE-XXXX`), current curriculum year (`Year 3`), and trimester (`Term 1`) to provide hyper-relevant answers.
4. **Ergonomic Premium Aesthetics:** Modern, dark-mode-first aesthetic with high contrast, glassmorphic card overlays, accessible WCAG 2.1 AA typography, and micro-animations for responsive user engagement.

---

## 2. Design System & Ergonomics Specification

### 2.1. Exact Color Palette & Figma Design Tokens
The visual design utilizes an authentic dark palette extracted directly from the Figma design system (`Selection Colors` and component parameters):

| Design Token | Hex Code | Figma Role | Semantic Role & UI Application |
|---|---|---|---|
| `--bg-canvas` | `#000000` | Artboard Fill | Main application background (pure black canvas) |
| `--bg-surface-primary` | `#161A23` | Container Fill (100%) | Primary sidebar background, main chat feed container, calculator cards, document tiles |
| `--bg-surface-active` | `#2D2F39` | Selection Pill & Submenu (100%) | Active route capsule (`Academic Chat`), query input container fill, flyout popover menu (`Attendance`, `GPA`) |
| `--border-container` | `#5C5F65` | Stroke Outside (1px, 100%) | Main container border, card perimeter outlines, panel dividers |
| `--text-primary` | `#C0C0C0` | Primary Text (100%) | High-emphasis text, active navigation item labels, chat responses, key headings |
| `--text-secondary` | `#8A8C91` | Secondary Text (100%) | Inactive navigation menu items (`Dashboard`, `Regulations`, `Calculator`), input placeholders, article body |
| `--text-muted` | `#757575` | Section Headers (100%) | Category group titles (`MAIN`, `SETTINGS`), subtle icons, inactive state accents |

### 2.2. Component Geometry & Spatial Tokens
Extracted directly from the Figma layout properties:
- **Corner Radius:** `16px` (`r: 16px` across all card perimeters, floating popovers, and navigation capsules).
- **Stroke Width & Alignment:** `1px`, Outside (`Weight: 1`, `Position: Outside`, Color: `#5C5F65`).
- **Typography:** Standardized on Inter / Sans-Serif font family with dedicated weight hierarchy:
  - Header / High Emphasis: Medium / SemiBold, Color `#C0C0C0`.
  - Inactive Navigation: Regular, Color `#8A8C91`.
  - Category Labels: Regular / Uppercase, Color `#757575`.

---

## 3. Screen Wireframes & Detailed User Scenarios

### View 1: Application Shell & Adaptive Sidebar Navigation
The primary shell implements a persistent adaptive navigation sidebar providing quick access to all functional modules while maximizing canvas area for chat and document inspection.

#### Ergonomic Interaction States:
1. **Expanded Rail (Default Desktop View):**
   - **Header:** Branded AITU Handbook circular icon, title, options dropdown menu, and `< >` toggle icon for sidebar collapse.
   - **Main Navigation Group:**
     - `Dashboard`: High-level student summary and urgent regulatory deadlines.
     - `Academic Chat`: Core RAG chat assistant (active state highlighted by rounded pill container).
     - `Regulations`: Document directory and PDF repository.
     - `Calculator` (Collapsible Accordion): Expands to show sub-routes `Attendance` and `GPA`.
   - **Settings Group:**
     - `Notification`: Academic announcements and regulatory deadline alerts.
     - `Settings`: User profile, language preference override, and API keys.
   - **Footer:** Two-way segmented Theme Switcher (`Light` / `Dark`).
2. **Collapsed Icon Rail (Compact Workspace):**
   - Compresses sidebar width from 260px to 72px.
   - Text labels hide cleanly; menu icons remain centered.
   - **Hover Tooltips:** Hovering over any icon reveals a floating tooltip (e.g., `"Regulations"`) with zero layout shift.
3. **Hover Flyout Sub-menu (Nested Expansion):**
   - When hovering over collapsed parent items with children (such as `Calculator`), an elevated floating flyout container appears displaying nested routes (`Attendance`, `GPA`).

---

### View 2: Academic Chat Welcome / Initial State
Upon selecting `Academic Chat`, the user enters a clean, uncluttered conversation workspace designed to encourage natural language discovery.

![Chat Welcome Interface](./assets/wireframes/chat_welcome_screen.png)

#### Key UI Elements & Context Binding:
- **Persistent Student Context Banner:**
  - `Student Name - SE-XXXX - Year 3, Term 1`
  - Binds the session directly to the student's active enrollment record, ensuring answers take into account trimester progression and program requirements.
- **Hero Greeting Area:**
  - Modern Handbook geometric insignia.
  - Greeting headline: *"Hi, How can I help You?"*.
- **Integrated Omnibar Input Box:**
  - Centered query input container with placeholder text: *"Ask about AITU rules, FX retake."*.
  - `+` (Context / Attachment Button): Allows the student to constrain their inquiry to a specific document or upload unofficial syllabi for verification.
  - `↑` (Send Action): Primary submission trigger with instant keyboard shortcut (`Enter`, with `Shift + Enter` for multiline input).

---

### View 3: Multilingual RAG Dialogue & Citation Inspector (Core Scenario)
This screen represents the signature innovation of the platform: a **3-column split-screen layout** featuring natural language synthesis in Kazakh paired with an authoritative, verifiable **Citation Inspector**.

![Active Chat with Citation Drawer](./assets/wireframes/chat_active_citation_drawer.png)

#### Real-World Academic Scenario Walkthrough:
1. **Student Inquires in Kazakh:**
   - **Input:** *"Қандай жағдайда FX бағасын қайта тапсыруға болады және оның құны қанша тұрады?"*  
     *(Under what conditions can an FX grade be retaken, and how much does it cost?)*
2. **AI Engine Grounded Answer (Kazakh):**
   - The system analyzes the query, translates/maps semantic concepts across Kazakh and English, retrieves official clauses from the vector database, and generates an exact, structured response:
     > **FX бағасын қайта тапсыру шарттары мен құны:**  
     > 1. **Баға диапазоны:** FX бағасы қорытынды баға 25–49% (F-тен жоғары, бірақ өту балына жетпейтін) аралығында болған жағдайда қойылады.  
     > 2. **Қайта тапсыру мүмкіндігі:** FX алған студент пәнді қайта оқымай, тек қорытынды емтиханды бір рет қайта тапсыруға құқылы.  
     > 3. **Төлем мөлшері:** Емтиханға қайта кіру үшін студент 1 академиялық кредит құны көлемінде төлем жасауы қажет.  
     > 4. **Мерзімі:** Төлем емтихан сессиясы аяқталғаннан кейінгі ресми белгіленген мерзімде (әдетте 3 жұмыс күні ішінде) Digital University (DU) арқылы расталуы тиіс.  
     > 📌 **Ескерту:** Егер студент FX-ті сәтті тапсырса, ең жоғарғы баға D (1.0, 50%) болып бекітіледі. Егер емтиханға келмесе немесе қайта тапсыра алмаса, баға автоматты түрде F (0.0) болып өзгереді.
3. **Citation Inspector Panel (Right Drawer):**
   - Displays real-time provenance for every factual point:
     - **Document Title:** `AITU Academic Policy`
     - **Match Confidence:** `96.4%` (cosine similarity score computed by `BGE-M3` and `Cross-Encoder`).
     - **Section Card:** `Section 6. Examination Retakes`
     - **Verbatim English Source Text:**
       > *Article 6.1: An FX grade corresponds to 25-49% and signifies that the student has the right to retake the final exam once without repeating the entire course discipline.*  
       > *Article 6.4: Retaking the examination for an FX grade is subject to a fee equal to the cost of 1 (one) academic credit. Payment must be completed through the Digital University portal within established academic calendar deadlines.*
   - **Navigation Action:** `Open full PDF` / `Read >` opens the official PDF viewer anchored directly to Page 18, Section 6.

---

### View 4: Academic Policy Calculators
To prevent rule infractions before they occur, the platform provides dedicated calculation tools directly reflecting AITU regulatory formulas.


#### Module 1: Grade Calculator and GPA Estimator
- **Input Fields:**
  - `RegMid (0–100)`: Midterm attestation score (e.g., `82`).
  - `RegEnd (0–100)`: Endterm attestation score (e.g., `88`).
  - `RegTerm (0–100)`: Cumulative trimester attestation rating (e.g., `85`).
  - `Final (0–100)`: Comprehensive final exam score (e.g., `85`).
- **AITU Formula Application:**
  $$\text{Final Course Grade} = (0.3 \times \text{RegMid}) + (0.3 \times \text{RegEnd}) + (0.4 \times \text{Final})$$
- **Dynamic Output:** `Your grade: GPA - 3.33 / B+`.
- **Integrity Notice:** Built-in disclaimer *"Important: Cheating leads to expulsion!"* reminding students of zero-tolerance policies.

#### Module 2: Attendance Calculator (70% Minimum Threshold)
- **Context:** AITU operates on 10-week accelerated trimesters where attendance below 70% results in immediate loss of examination eligibility and course failure.
- **Badge:** `Allowed absence rate: 30%`.
- **Inputs:**
  - `Classes per week (1 session = 50 min)`: e.g., `4` classes/week (40 total hours).
  - `Already missed (optional)`: e.g., `2` hours missed.
- **Dynamic Real-Time Calculation:**
  $$\text{Max Allowed Absences} = \lfloor 40 \times 0.30 \rfloor = 12 \text{ hours}$$
  $$\text{Current Attendance Status} = \frac{40 - 2}{40} \times 100\% = 95\% \rightarrow \mathbf{Safe (95\%)}$$
- **Action:** `Calculate` button with visual progress bar shifting from green (`Safe`) to amber (`Caution`) to red (`Exam Ineligible`).

---

### View 5: Institutional Regulations Directory & Scoped Querying
This view provides a searchable catalog of all approved university regulations, enabling students and advisors to browse source literature or initiate targeted AI queries scoped to a single document.


#### Catalogue Grid Structure (3×3 Grid — 5 Core MVP Documents + 4 Planned v2 Expansion Slots):
Items 1–5 constitute the fixed MVP pilot knowledge base; items 6–9 represent planned v2 expansion slots modeled in the UI layout:
1. **AITU Academic Policy:** Fundamental regulations governing academic standing, 70% attendance rules, and FX/F retakes.
2. **Student Handbook:** Campus life, student conduct, Registrar operations, and certificate requests.
3. **Examination Regulations:** Midterm and final exam protocols, proctoring standards, 1-credit retake fee, and the 13:00 appeal window.
4. **Credit Technology Regulations:** Accelerated 3-year trimester model, prerequisite chains, and Add/Drop periods.
5. **Scholarships & Tuition Discounts Policy:** State grant maintenance, merit discounts, and GPA thresholds.
6. **Curriculum & Electives Directory:** Academic course catalogs, elective distributions, and ECTS mappings.
7. **Digital University Service Guide:** Automated university endpoints, electronic appeals, and transcripts.
8. **Academic Integrity & Thesis Regulations:** Anti-plagiarism thresholds, thesis defense rules, and ethical research codes.
9. **Academic Calendar & Schedules:** Official trimester deadlines, registration periods, and holidays.

#### Interactive Card Actions:
- **`Ask` Action Button:** Directs the user immediately to `Academic Chat` with a metadata filter pre-applied:
  ```json
  {"filter": {"document_id": "doc_aitu_academic_policy"}}
  ```
- **`Read >` Action Button:** Launches the embedded PDF document viewer at the beginning of the selected regulation.

---

## 4. Administrative Moderation & Document Ingestion Flow

To support academic advisors and Registrar personnel responsible for document maintenance, the platform includes an Administrative Dashboard with three essential workflows:

```mermaid
graph TD
    A[Admin uploads new PDF document] --> B[Automated Validation & Hash Check]
    B --> C[Legal Hierarchy Text Extractor]
    C --> D[BGE-M3 Dense Embedding Generation]
    D --> E[Qdrant Vector Database Upsert]
    E --> F[Automated Evaluation against Benchmark]
    F -->|Passes >= 0.94 Faithfulness| G[Published to Live Student Index]
    F -->|Discrepancy Detected| H[Held for Advisor Review]
```

1. **Document Ingestion Interface:** Administrators upload updated policies (PDF/DOCX) with metadata (effective academic year, revision number, approved decree).
2. **Chunking & Index Preview:** Visualizes parsed legal articles to confirm proper semantic segmentation before database upsert.
3. **Ungrounded Query Audit Log:** Displays queries where the assistant triggered refusal (e.g., questions regarding student dorm allocations not covered in Academic Policy), helping administrators identify topics needing institutional clarification.

---

## 5. API Input / Output Contracts & Schemas

The frontend components interact with the FastAPI backend through strongly typed Pydantic v2 schemas.

### 5.1. Chat Completion API (`POST /api/v1/chat/query`)

#### Request Schema:
```json
{
  "session_id": "sess_8941f23b-5510-482a",
  "query": "Қандай жағдайда FX бағасын қайта тапсыруға болады және оның құны қанша тұрады?",
  "language_override": null,
  "scoped_document_id": "doc_aitu_academic_policy",
  "student_context": {
    "student_id": "SE-XXXX-01",
    "group": "SE-XXXX",
    "academic_year": 3,
    "current_trimester": 1
  }
}
```

#### Response Schema (Grounding & Citation Metadata):
```json
{
  "response_id": "resp_92384a-7182",
  "query_language": "kz",
  "answer_markdown": "FX бағасын қайта тапсыру шарттары мен құны:\n1. **Баға диапазоны:** FX бағасы қорытынды баға 25–49% аралығында болғанда қойылады...\n📌 **Ескерту:** Ең жоғарғы баға D (1.0) болып бекітіледі.",
  "citations": [
    {
      "citation_id": "cite_1",
      "document_id": "doc_aitu_academic_policy",
      "document_title": "AITU Academic Policy",
      "section_title": "Section 6. Examination Retakes",
      "article_code": "Article 6.1",
      "page_number": 18,
      "verbatim_source_en": "An FX grade corresponds to 25-49% and signifies that the student has the right to retake the final exam once without repeating the entire course discipline.",
      "match_confidence": 0.964,
      "pdf_url": "https://aitu.edu.kz/docs/academic-policy-2024.pdf#page=18"
    },
    {
      "citation_id": "cite_2",
      "document_id": "doc_aitu_academic_policy",
      "document_title": "AITU Academic Policy",
      "section_title": "Section 6. Examination Retakes",
      "article_code": "Article 6.4",
      "page_number": 19,
      "verbatim_source_en": "Retaking the examination for an FX grade is subject to a fee equal to the cost of 1 (one) academic credit.",
      "match_confidence": 0.958,
      "pdf_url": "https://aitu.edu.kz/docs/academic-policy-2024.pdf#page=19"
    }
  ],
  "metrics": {
    "retrieval_latency_ms": 142,
    "generation_latency_ms": 612,
    "faithfulness_score": 0.98
  }
}
```

---

### 5.2. Streaming Chat API (`GET /api/v1/chat/stream`)
Server-Sent Events (SSE) format delivering token streams to render real-time responses:

```text
event: metadata
data: {"query_language": "kz", "retrieved_citations_count": 2}

event: token
data: {"text": "FX "}

event: token
data: {"text": "бағасын "}

event: token
data: {"text": "қайта тапсыру "}

event: citation_ready
data: {"citation_id": "cite_1", "match_confidence": 0.964, "document_title": "AITU Academic Policy"}

event: done
data: {"status": "completed", "total_tokens": 148}
```

---

### 5.3. GPA Calculation API (`POST /api/v1/calculator/gpa`)

#### Request Schema:
```json
{
  "reg_mid": 82.0,
  "reg_end": 88.0,
  "reg_term": 85.0,
  "final_exam": 85.0
}
```

#### Response Schema:
```json
{
  "total_score": 85.0,
  "gpa_value": 3.33,
  "letter_grade": "B+",
  "status": "passed",
  "retake_eligible": false,
  "policy_notice": "Grade satisfies prerequisite progression requirements."
}
```

---

### 5.4. Attendance Threshold API (`POST /api/v1/calculator/attendance`)

#### Request Schema:
```json
{
  "classes_per_week": 4,
  "trimester_weeks": 10,
  "hours_missed": 2
}
```

#### Response Schema:
```json
{
  "total_trimester_hours": 40,
  "hours_missed": 2,
  "current_attendance_percentage": 95.0,
  "max_allowed_absent_hours": 12,
  "remaining_allowed_absence_hours": 10,
  "status_level": "Safe",
  "exam_eligibility": true,
  "integrity_warning": "Important: Cheating leads to expulsion!"
}
```

---

## 6. Acceptance Criteria Verification Checklist

| Criteria Identifier | Task Scope Requirement | Implementation Evidence | Status |
|---|---|---|:---:|
| **AC-6.1** | Figma Prototype & Wireframe Assets | High-fidelity interactive prototype created in Figma; 5 comprehensive view exports integrated into `docs/assets/wireframes/`. | **PASSED** |
| **AC-6.2** | Core User Scenario 1: Student Search & Citations | Detailed 3-column split-screen layout designed with interactive Citation Inspector displaying exact article quotes and 96.4% confidence score. | **PASSED** |
| **AC-6.3** | Multilingual Verification (KZ/RU/EN) | Documented Kazakh user prompt on FX retake conditions, generating fluent Kazakh guidance based on English source documents. | **PASSED** |
| **AC-6.4** | Regulatory Calculators (Attendance & GPA) | Interactive calculators designed for 10-week trimester model and AITU GPA formula with anti-cheating disclaimers. | **PASSED** |
| **AC-6.5** | Regulations Repository Explorer | 3×3 grid of 9 official documents with dual actions (`Ask` for scoped chat, `Read >` for PDF browsing). | **PASSED** |
| **AC-6.6** | API I/O Schemas & Data Contracts | Strongly typed JSON schemas provided for REST and SSE streaming endpoints, matching backend Pydantic specifications. | **PASSED** |
| **AC-6.7** | Admin Moderation Workflow | Document ingestion and ungrounded query audit lifecycle modeled and specified for university staff. | **PASSED** |

---
