# Project Charter — Multilingual Academic Policy RAG Assistant (AITU Handbook Platform)

- **Course Learning Outcomes:** CLO1 (Project Planning & Chartering) & CLO3 (Collaboration, Tooling & Execution Governance)
- **Competition Track:** Track B — Engineering Governance & Zero-Defect Challenge
- **Repository:** https://github.com/Baknur1/capstone-project
- **Baseline Commit:** `5818c01` (`main` branch — initial prior-work baseline)
- **Team:** Baknur Aitimbet & Asylkhan Toilybekov (Astana IT University, School of Software Engineering)

---

## 1. Problem Statement

At Astana IT University (AITU), official academic regulations, grading policies, attendance thresholds (70% minimum attendance / 30% maximum absence rule), FX retake procedures, and scholarship criteria are published primarily in English across lengthy, fragmented PDF documents, while students predominantly seek guidance in Kazakh and Russian.

As documented in our empirical stakeholder interviews ([evidence_of_relevance.md](./evidence_of_relevance.md)), this creates three operational problems:

1. **Search Friction & Misinformation:** Keyword search in **LMS Moodle AITU** and static university portals fails on natural-language and cross-lingual queries (KZ/RU -> EN). Students rely on informal peer group chats, frequently leading to missed grade appeal deadlines or miscalculated attendance limits.
2. **Advisor & Staff Overload:** Academic advisors and Dean's Office staff spend 35–40% of their working hours answering repetitive procedural questions during midterm, registration, and final examination windows.
3. **Unreliable General-Purpose AI:** Public LLMs (e.g., ChatGPT, Claude) lack access to private, version-controlled AITU documents and hallucinate rules from external universities (such as 80% attendance cutoffs or 2-semester calendars instead of AITU's 3-trimester model).

Without a unified, version-grounded, cross-lingual retrieval system backed by disciplined engineering governance, students lack a single source of truth for academic compliance.

---

## 2. Stakeholders

| Stakeholder | Role / Interest | Influence | Engagement Strategy |
|---|---|---|---|
| **Course Instructor / Product Owner** | Evaluates alignment with CLO1/CLO3, Charter & MVP clarity, Track B governance rigor, and sprint delivery quality | High | Milestone demos, artifact reviews, and live defense Q&A |
| **Core Engineering Team** (Baknur Aitimbet — Full-Stack/DevOps; Asylkhan Toilybekov — AI/NLP/QA) | Design, implement, review, test, and govern the repository, RAG pipeline, web interface, and delivery board | High | Daily async syncs, GitHub Projects board updates, mandatory cross-reviews on every PR |
| **Target End Users** (AITU Undergraduate & Graduate Students) | Need fast, accurate, cited answers in KZ/RU/EN and reliable 70% attendance / trimester GPA calculators without complexity | Medium | Empirical interviews (completed in prior work) and MVP usability walkthroughs |
| **Academic Advisors & Dean's Office Staff** (Document Moderators) | Benefit from reduced repetitive inquiries and require version-controlled PDF ingestion with audit logs | Medium | Policy scope validation and administrative workflow walkthroughs |

---

## 3. Objectives

- **Academic Objective (CLO1 & CLO3 — Track B):** Demonstrate disciplined software project initiation, clear MVP scoping, verifiable prior-work baselining, and zero-defect engineering governance — enforcing protected `main`, PR templates, issue-linked commits, automated/manual QA checklists, WIP limits on the task board, and balanced individual accountability across both team members.
- **Product Objective:** Deliver an architecture-validated, cross-lingual (RU/KZ/EN) Academic Policy RAG web platform grounded in 5 core AITU regulatory PDFs, providing verifiable clause-level citations (`[Doc, Art. X.Y]`), strict anti-hallucination guardrails (`temperature=0.0` + refusal fallback), interactive academic calculators (70% attendance & trimester GPA), and quantitative Ragas benchmark evaluation.

---

## 4. Scope (In-Scope vs. Out-of-Scope)

### In-Scope (Included in Project & v1 MVP)
- **Project Initiation & Governance Package (CLO1 & CLO3):** Unified repository containing `README.md`, `docs/CHARTER.md`, `docs/MVP.md`, `docs/PRIOR_WORK.md`, `docs/RACI.md`, `docs/QA_CHECKLIST.md`, `.github/pull_request_template.md`, `.github/workflows/governance-ci.yml`, `src/`, `tests/`, and configured GitHub Projects board.
- **Core Pilot Knowledge Base (5 Approved AITU Regulations):**
  1. AITU Academic Policy
  2. Student Handbook
  3. Midterm & Final Examination Regulations
  4. Credit Technology & GPA Calculation Regulations
  5. Scholarship & Tuition Discount Rules
- **Cross-Lingual RAG Pipeline & Verified Scaffold:** Hierarchical legal chunking, Qdrant vector storage with `BGE-M3` + BM25 hybrid retrieval and `bge-reranker-v2-m3`, FastAPI async API gateway with Gemini 2.5 Flash guardrails and clause-level citations, and automated `pytest` verification suite.
- **Web Platform UX & Academic Tools:** React streaming chat UI (KZ/RU/EN), interactive Citation Drawer displaying verbatim excerpts, and client-side 70% attendance & trimester GPA calculators.
- **Quantitative Verification:** 75-question tri-lingual benchmark (25 KZ / 25 RU / 25 EN) evaluated via Ragas against a BM25 baseline ([verification_and_risks.md](./verification_and_risks.md)).

### Out-of-Scope (Excluded from Current v1 Version)
- **Direct LMS Moodle AITU / Enterprise SIS Integration:** Real-time read/write integration with personal student grades or **LMS Moodle AITU** internal databases is excluded in v1 due to institutional privacy and API access governance; GPA and attendance calculators operate client-side using user-supplied inputs.
- **Telegram Bot & Native Mobile Applications:** Standalone Telegram bots and native iOS/Android apps are deferred to v2+ to keep engineering depth focused on the responsive web platform.
- **Unmoderated Autonomous Web Crawling:** Automatic scraping and indexing of external or unverified university web pages without human-in-the-loop moderator validation is excluded to prevent stale or conflicting legal chunks.
- **Non-Academic Campus Services:** Dormitory allocation, cafeteria menus, and general campus events outside the 5 approved regulatory PDFs are excluded from v1.
- **Production On-Premise GPU Hosting (Llama-3-8B):** Only the abstract `BaseLLMClient` interface is included in v1; dedicated on-premise GPU cluster deployment is deferred to v2+.

---

## 5. Measurable Success Criteria

1. **Charter & MVP Approval (CLO1):** `docs/CHARTER.md` and `docs/MVP.md` cover all mandatory sections, clearly separate v1 `Must Have` deliverables from deferred v2 features with concrete Definition of Done criteria, and are accepted with zero unresolved scope ambiguities.
2. **Track B Governance & Traceability Compliance (CLO3):**
   - **Zero (`0`) direct pushes** to `main` after baseline commit `5818c01` (enforced via GitHub Branch Protection with `Require approvals = 1` and administrator enforcement).
   - **100% end-to-end traceability** from Charter/MVP -> GitHub Issue (`#N`) -> Feature Branch -> Issue-linked Commits -> Reviewed PR -> Merged `main` -> `Done` column.
   - **100% CI pass rate** on automated governance and unit test workflows (`governance-ci.yml`) and WIP limit compliance (`<= 2` active `In Progress` tasks per member).
3. **Baseline Integrity & Individual Accountability (CLO3):** `docs/PRIOR_WORK.md` accurately documents baseline commit `5818c01`, all pre-existing design/research assets, and kickoff risks; `docs/RACI.md` assigns clear ownership and both Baknur Aitimbet and Asylkhan Toilybekov contribute verified commits, Pull Requests, and peer review approvals.
4. **Functional & Quantitative Quality Gates (MVP):**
   - Automated API scaffold and governance test suite (`tests/`) passes 100% in CI without blocking defects.
   - Full RAG pipeline meets quantitative benchmark gates defined in [requirements_specification.md](./requirements_specification.md) and [verification_and_risks.md](./verification_and_risks.md): Faithfulness `>= 0.94` (min `0.88`), Answer Relevance `>= 0.90` (min `0.82`), Context Recall `>= 0.92` (min `0.85`), Citation Attribution `>= 98.5%` (min `95.0%`), and P95 latency `<= 2.2s`.
