# Project Proposal: Multilingual Academic Policy RAG Assistant (AITU Handbook Platform)

---

## 1. Project Title & Metadata

* **English Title:** *Development and evaluation of a multilingual (Russian/Kazakh/English) Retrieval-Augmented Generation assistant for answering student questions based on university regulations and academic policies*
* **Russian Title:** *Разработка и оценка трехязычного (русский/казахский/английский) RAG-ассистента для ответов на вопросы студентов на основе нормативных документов и академических регламентов университета*
* **Kazakh Title:** *Университеттің нормативтік құжаттары мен академиялық ережелері негізінде студенттердің сұрақтарына жауап беретін үш тілді (орыс/қазақ/ағылшын) RAG-көмекшіні әзірлеу және бағалау*
* **Institution:** Astana IT University (AITU), School of Software Engineering.

---

## 2. Problem Statement

University regulations form the backbone of academic life, governing everything from grading and academic standing to retake policies, appeals, and scholarship criteria. However, at Astana IT University (AITU), official academic regulations and policies are published primarily in English, whereas the student body predominantly seeks guidance and submits inquiries in Kazakh and Russian. Furthermore, these critical rules are dispersed across dozens of lengthy official PDF documents.

This fragmentation creates three severe operational and educational bottlenecks:
1. **Student Search Friction & Misinformation:** When navigating unfamiliar situations (such as failing a course, appealing a grade, or calculating credit transfer thresholds), students struggle to locate specific regulatory clauses. They frequently rely on informal advice in student group chats, which often leads to misinterpretations, missed appeal deadlines, and academic delinquency.
2. **Heavy Operational Overhead on University Staff:** Academic advisors, curating faculty, and Dean's Office personnel spend up to 40% of their working hours answering repetitive, routine questions that are already answered in official documents. During high-stakes periods (e.g., midterm examinations, end-of-trimester finals, course registration), advisors face communication overload, delaying support for students with critical personal or academic challenges.
3. **Inadequacy of Traditional & General AI Tools:**
   * Traditional portal searches rely on rigid keyword matching and cannot parse complex, conversational queries or synthesize multi-document procedures.
   * General-purpose commercial Large Language Models (LLMs) lack access to private, versioned internal university documents, and produce plausible yet factually incorrect statements (hallucinations), which is unacceptable in legal and academic compliance contexts.

---

## 3. Target Users & Stakeholders

The proposed platform serves four primary stakeholder groups:

1. **Undergraduate and Graduate Students:**
   * *Needs:* 24/7 immediate access to unambiguous, verified answers in their language of preference (Kazakh, Russian, or English); exact citations to official clauses; built-in academic calculators (GPA estimation, attendance threshold tracking).
2. **Academic Advisors and Mentors:**
   * *Needs:* Reduction in repetitive inquiries; ability to refer students to an authoritative system; access to aggregate analytics regarding common student pain points and policy confusion.
3. **Dean's Office and Registrar Staff (Document Administrators):**
   * *Needs:* A secure, straightforward moderation interface to upload, update, and version university policies without requiring code changes or redeployments; a dedicated log of unanswered or ambiguous queries to identify gaps in official documentation.
4. **University IT and Compliance Officers:**
   * *Needs:* Strict role-based access control (RBAC), data governance, prevention of hallucinated legal claims, and the option to run models on private infrastructure.

---

## 4. Aim & Objectives

### 4.1. Project Aim
To design, implement, and quantitatively evaluate an end-to-end multilingual web platform utilizing a Retrieval-Augmented Generation (RAG) architecture that delivers grounded, cited, and hallucination-free answers to student inquiries regarding university regulations and academic policies.

### 4.2. Specific Objectives
To achieve this aim, the project is structured around the following concrete engineering and research objectives:

1. **Domain Requirements Formalization:** Conduct structured stakeholder discovery with students and advisors to distinguish verified empirical pain points from system assumptions; define functional and non-functional requirements.
2. **ETL & Hierarchical Chunking Pipeline:** Develop a specialized ingestion pipeline capable of parsing complex, structured academic PDF documents, preserving multi-tier legal hierarchy (Part $\rightarrow$ Chapter $\rightarrow$ Article $\rightarrow$ Clause $\rightarrow$ Subclause).
3. **Cross-Lingual Vector Retrieval Architecture:** Configure a high-performance vector search engine (Qdrant) using multilingual dense embeddings (`BGE-M3` / `Cohere Multilingual`) to enable robust cross-lingual retrieval (matching Kazakh or Russian student queries directly against English-language official regulations and policies, generating grounded answers in the query language).
4. **Generation & Anti-Hallucination Guardrails:** Design system prompts and algorithmic guardrails with `Gemini 2.5 Flash` (and an on-premise fallback to `Llama-3-8B-Instruct`) to enforce strict answer grounding, mandatory source citation, and polite refusal when information is absent.
5. **Full-Stack Web Platform Development:** Build a responsive, reactive web application (React, TailwindCSS, WebSocket/SSE streaming) featuring:
   * Interactive student chat with streaming text generation;
   * Interactive citation drawer displaying verbatim source snippets and PDF links;
   * Embedded academic tools (GPA calculation and 70% attendance threshold calculator);
   * Administrative moderation dashboard for PDF uploading, chunk validation, and unanswered query auditing.
6. **Quantitative Evaluation & Benchmarking:** Construct an empirical test dataset of 75 bilingual/trilingual academic queries and evaluate the pipeline using the Ragas framework across Faithfulness, Answer Relevance, and Context Recall against a classical keyword search baseline.

---

## 5. Expected Outcomes & Deliverables

### 5.1. Practical Engineering Deliverables
* **Production-Grade Web Application:** A responsive client interface allowing students to interactively query policies and utilize academic calculators.
* **Asynchronous Backend & API Gateway:** A FastAPI backend managing authentication (Google OAuth for `@astanait.edu.kz` + JWT RBAC), streaming WebSocket connections, rate limiting, and Redis caching.
* **Vector Knowledge Base:** An indexed Qdrant instance containing segmented, metadata-enriched clauses from official AITU regulations.
* **Administrative Moderation Panel:** A dedicated portal for university staff to manage document versions and review query logs.
* **Dockerized Deployment Setup:** Complete Docker Compose configuration for one-command deployment across development and staging environments.

### 5.2. Research & Analytical Deliverables
* **Empirical Evaluation Report:** Quantitative assessment demonstrating statistically significant improvements in retrieval precision and reduction of hallucination rates compared to baseline non-RAG search methods.
* **Comparative Technology Trade-Off Matrix:** Rigorous justification of frontend, backend, and vector database selections.
* **Complete Project Documentation:** Comprehensive repository encompassing requirements, architecture diagrams, literature review, verification protocols, and UX wireframes.

---

## 6. Project Scope & Ingestion Boundaries

To ensure feasibility and engineering depth, the project defines strict operational boundaries for the pilot stage (MVP):

### 6.1. In-Scope
* **Target Knowledge Base (5 Core Documents):**
  1. *AITU Academic Policy (Академическая политика AITU)*
  2. *AITU Student Handbook (Справочник-путеводитель студента)*
  3. *Midterm and Final Examination Regulations (Положение о промежуточной аттестации)*
  4. *Credit Technology & GPA Conversion Regulation (Положение о кредитной технологии)*
  5. *Scholarship and Tuition Discount Policy (Правила назначения академических стипендий и скидок)*
* **Language Support:** Full trilingual support (Kazakh, Russian, and English) for student queries and generated responses; cross-lingual semantic matching directly linking Kazakh/Russian questions to authoritative English-language regulations without intermediate machine translation errors.
* **Citation Mechanism:** Mandatory clause-level citation (`[Article X, Clause Y]`) with verbatim excerpt display and download link.
* **Academic Calculators:** Integrated trimester/cumulative GPA estimation and 70% attendance limit computation.

### 6.2. Out-of-Scope (Limitations for Current Stage)
* **Direct Integration with Enterprise SIS:** The assistant does not directly read or modify personal student grade records in the university's internal database due to institutional data privacy regulations. Instead, personal calculations (GPA, attendance) are computed client-side using student-provided inputs.
* **Autonomous Policy Modification:** The system will not automatically publish newly crawled web pages without human-in-the-loop validation through the moderator dashboard.
* **Non-Academic Administrative Inquiries:** Non-regulatory campus matters (e.g., student dormitory room allocation disputes, cafeteria menus) are outside the scope of the pilot knowledge base.

---

## 7. Engineering Complexity Justification

The project satisfies qualification requirements for the Software Engineering program by incorporating high-complexity engineering challenges:
* **Cross-Lingual Information Retrieval:** Managing asymmetric semantic density between Kazakh (an agglutinative language) and Russian/English within dense vector embeddings.
* **Hierarchical Context Preservation:** Engineering chunking algorithms that prevent loss of legal context when small clauses are retrieved out of order.
* **Asynchronous Streaming Architecture:** Coordinating real-time WebSocket communication, vector search latency, Redis caching, and LLM token streaming in a high-concurrency web environment.
* **Strict Evaluation Rigor:** Benchmarking against standardized industry frameworks (Ragas) using ground-truth validation datasets.
