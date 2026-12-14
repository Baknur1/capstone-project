# Prior-Work Snapshot (Baseline State)

- **Snapshot Date:** 2026-12-14
- **Repository URL:** https://github.com/Baknur1/capstone-project
- **Branch:** `main`
- **Baseline Commit Hash:** `5818c01` (`5818c01b20e01804ee7b250bf225c51232e60376` — `chore: initial prior-work baseline`)
- **Competition Track:** Track B — Engineering Governance & Zero-Defect Challenge

> **Baseline Integrity Note:** This snapshot documents the exact starting state of the repository **prior to** project initiation governance work, Charter/MVP finalization, CI setup, and application coding. At commit `5818c01`, `src/` contains only `.gitkeep` (no runnable application code yet), ensuring honest separation between pre-existing research/design artifacts and new sprint deliverables.

---

## 1. How a Reviewer Can Verify the Exact Baseline State

Any instructor or peer auditor can reproduce the exact repository state prior to new sprint work using standard Git commands:

```bash
git clone https://github.com/Baknur1/capstone-project.git
cd capstone-project
git checkout 5818c01
git show --stat 5818c01
```

All subsequent changes on `main` after `5818c01` can be audited via `git log --first-parent --oneline 5818c01..main` to confirm **zero direct pushes to `main`** and 100% Pull Request merge history.

---

## 2. Work Completed Prior to Start (Baseline Inventory at `5818c01`)

Before starting this iteration, the team completed domain discovery, empirical interviews, academic literature review, architecture modeling, UX wireframing, and benchmark specification. All baseline files are preserved verbatim in commit `5818c01`:

| Category | Baseline File / Asset | Status at Kickoff | Summary of Prior Work |
|---|---|---|---|
| **Project Overview** | [README.md](../README.md) & [.gitignore](../.gitignore) | Baseline Draft | Initial project description, tech stack summary, 5-document scope, and standardized Python/Node/secret ignore rules. |
| **Problem & Discovery** | [docs/project_proposal.md](./project_proposal.md) | Complete Draft | Initial proposal framing the cross-lingual RU/KZ/EN AITU regulatory retrieval problem and web platform objectives. |
| **Stakeholder Interviews** | [docs/evidence_of_relevance.md](./evidence_of_relevance.md) | Complete | Field interviews across AITU undergraduate students, academic advisors, and Student Service Center staff validating pain points (70% attendance rule, FX retake rules, advisor overload). |
| **Requirements (SRS)** | [docs/requirements_specification.md](./requirements_specification.md) | Complete | 8 Functional Requirements (`FR-01`–`FR-08`), 6 Non-Functional Requirements (`NFR-01`–`NFR-06`), personas, and requirements traceability matrix. |
| **Literature & Benchmarks** | [docs/literature_review.md](./literature_review.md) & [docs/existing_system_comparison.md](./existing_system_comparison.md) | Complete | Synthesis of 14 peer-reviewed RAG papers and 10-criteria comparison of 4 system paradigms (Portal Search, Commercial LLMs, Monolingual RAG, Proposed Cross-Lingual Hybrid RAG). |
| **Architecture & Stack** | [docs/technology_comparison.md](./technology_comparison.md) & [docs/supervisor_feedback.md](./supervisor_feedback.md) | Complete | Trade-off analysis selecting React, FastAPI, Qdrant, `BGE-M3`, `bge-reranker-v2-m3`, Gemini 2.5 Flash (with `BaseLLMClient` fallback), Redis, and architecture review log (pivot from Telegram bot to Web Platform). |
| **System Diagrams** | [system_context.png](../diagrams/system_context.png), [use_case.png](../diagrams/use_case.png), [component_diagram.png](../diagrams/component_diagram.png) (+ `.drawio` sources) | Complete | C4 Level 1 System Context, UML Use Case (12 use cases), and 4-layer Component Architecture diagrams aligned to AITU's 70% attendance threshold. |
| **UX Wireframes & API Contracts** | [docs/ux_prototype.md](./ux_prototype.md) + 5 PNG screens in `docs/assets/wireframes/` | Complete | Dark-mode design tokens, 5 UI wireframe exports (sidebar states, chat welcome, active chat + Citation Inspector, 70% attendance & GPA calculators, regulations catalogue), and JSON REST/SSE schemas. |
| **Verification & Risk Baseline** | [docs/verification_and_risks.md](./verification_and_risks.md) | Complete | 75-question tri-lingual ground-truth benchmark (25 KZ / 25 RU / 25 EN), Ragas quality gates, and 10-item technical risk register. |
| **Source Code & Tests** | `src/.gitkeep` | Empty Scaffold | No implementation code, no `tests/` directory, no GitHub Actions CI, and no PR governance templates existed at baseline `5818c01`. |

---

## 3. Initial Risks Identified at Kickoff

| Risk ID | Kickoff Risk | Likelihood / Impact | Mitigation Plan for Current Iteration |
|---|---|---|---|
| **KR-01** | **Schedule Constraints Around Academic Deadlines:** Competing exam and coursework load limits parallel development hours for a 2-person team. | High / High | Enforce strict Track B WIP limits (`<= 2` active tasks per member), freeze v1 MVP scope in [docs/MVP.md](./MVP.md), and defer LMS Moodle AITU API / mobile / Telegram integrations to v2. |
| **KR-02** | **Kazakh Morphology & Cross-Lingual Retrieval Drift:** Agglutinative Kazakh queries may under-retrieve authoritative English AITU clauses. | High / High | Combine `BGE-M3` dense vectors with lexical BM25 via Reciprocal Rank Fusion and Cross-Encoder re-ranking; validate against the 25 Kazakh ground-truth triples. |
| **KR-03** | **PDF Table & Legal Hierarchy Corruption:** Multi-column grading scales and attendance tables in AITU PDFs can break under naive text splitters. | Medium / High | Use layout-aware PDF extraction (`PyMuPDF4LLM` / structured Markdown tables) with hierarchical `[Document -> Section -> Article -> Clause]` metadata headers. |
| **KR-04** | **External LLM Latency & Quota Limits:** Cloud inference spikes (Gemini 2.5 Flash) during peak exam periods or live demos could break responsiveness. | Medium / Medium | Implement deterministic mock/unit test suites for CI, Redis caching for frequent queries, SSE streaming, and graceful verbatim-chunk fallback. |
| **KR-05** | **Integration & Contract Drift Between Full-Stack and AI Modules:** Parallel work across frontend, backend API, and retrieval modules can introduce breaking payload mismatches. | Medium / High | Lock typed JSON API contracts in [docs/ux_prototype.md](./ux_prototype.md), enforce mandatory cross-reviews on every PR via [docs/QA_CHECKLIST.md](./QA_CHECKLIST.md), and run automated `pytest` checks in CI. |
