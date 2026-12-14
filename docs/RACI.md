# Individual Responsibilities & RACI Ownership Matrix

- **Parent Charter:** [docs/CHARTER.md](./CHARTER.md)
- **Agreed MVP:** [docs/MVP.md](./MVP.md)
- **QA & Governance Standard:** [docs/QA_CHECKLIST.md](./QA_CHECKLIST.md)
- **Competition Track:** Track B — Engineering Governance & Zero-Defect Challenge

---

## 1. Team Role Allocation & Accountability

| Team Member | GitHub Handle | Primary Area of Responsibility | Key Artifacts / Tasks | CLO |
|---|---|---|---|---|
| **Baknur Aitimbet** *(Team Lead / Full-Stack & DevOps)* | `@Baknur1` | Project Charter & MVP alignment, repository governance & CI setup, FastAPI backend scaffold & API gateway, React frontend UI & Citation Drawer, peer review of AI/docs PRs | `docs/CHARTER.md`, `docs/MVP.md`, `.github/pull_request_template.md`, `.github/workflows/governance-ci.yml`, `docs/QA_CHECKLIST.md`, `src/backend/`, `tests/`, Issues `#1`, `#2`, `#4`, `#8`, `#9` | CLO1, CLO3 |
| **Asylkhan Toilybekov** *(AI/NLP Lead / QA & Documentation)* | `@Asyk0405` | Prior-Work baseline audit, RACI & evidence assembly, PDF ETL & hierarchical chunking, Qdrant + `BGE-M3` cross-lingual hybrid retrieval, 75-question Ragas evaluation, peer review of Full-Stack/governance PRs | `docs/PRIOR_WORK.md`, `docs/RACI.md`, `README.md`, `docs/SUBMISSION_EVIDENCE.md`, ETL/Qdrant modules, Ragas benchmark, Issues `#3`, `#5`, `#6`, `#7`, `#10` | CLO1, CLO3 |
| **Course Instructor / Product Owner** | — | Scope & Charter sign-off, CLO1/CLO3 milestone review, live demo & defense evaluation | Charter/MVP approval, Track B audit scoring, defense Q&A | CLO1, CLO3 |

---

## 2. RACI Governance Matrix

Legend: **R** = Responsible (executes work), **A** = Accountable (final owner / sign-off), **C** = Consulted (provides review & technical input), **I** = Informed (kept updated on status).

| Deliverable / Governance Activity | Baknur Aitimbet (`@Baknur1`) | Asylkhan Toilybekov (`@Asyk0405`) | Course Instructor / PO |
|---|:---:|:---:|:---:|
| **Project Charter (`docs/CHARTER.md`)** | **R / A** | **C** (Peer Reviewer) | **I** (Approver) |
| **Agreed MVP & Scope Boundaries (`docs/MVP.md`)** | **R / A** | **C** (Peer Reviewer) | **I** (Approver) |
| **Prior-Work Snapshot (`docs/PRIOR_WORK.md`)** | **C** (Peer Reviewer) | **R / A** | **I** |
| **Individual Responsibilities (`docs/RACI.md`)** | **C** (Peer Reviewer) | **R / A** | **I** |
| **Branch Protection, PR Template & CI (`governance-ci.yml`)** | **R / A** | **C** (Peer Reviewer) | **I** |
| **Task Board Hygiene (Columns, WIP `<= 2`, CLO Tags)** | **R / A** | **R** | **I** |
| **Backend Scaffold, RAG Gateway & Frontend UI (`src/`)** | **R / A** | **C** (API & Retrieval Contract) | **I** |
| **PDF ETL, Qdrant Hybrid Search & Ragas Benchmark** | **C** (Integration & CI) | **R / A** | **I** |
| **Manual & Automated QA Verification (`QA_CHECKLIST.md`)** | **R** (Reviews Asylkhan's PRs) | **R / A** (Reviews Baknur's PRs) | **I** |
| **Submission Evidence & Live Demo Assembly** | **C** | **R / A** | **I** |

---

## 3. Verifiable Contribution & Peer-Review Rules

To satisfy CLO3 individual accountability and Track B zero-defect governance:
1. **Mutual Peer Review:** Neither team member may merge their own changes without an explicit **Approve** review from the other member (`Require approvals = 1` enforced on protected `main`).
2. **Traceable Ownership:** Every GitHub Issue has exactly one primary `Assignee`, linked to commits (`(#N)`) and a Pull Request (`Closes #N`).
3. **Balanced Contribution Evidence:** Both `@Baknur1` and `@Asyk0405` maintain verifiable GitHub activity across Pull Requests, issue updates, peer review comments/approvals, and commits.

---

## 4. Continuity & Handoff Protocol (Blocker / Unavailability Plan)

Because the core team consists of two engineers with complementary specializations, sudden unavailability (e.g., 24–48 hour freeze due to exams or illness) is mitigated through four concrete safeguards:

1. **Single Source of Truth on the Board:** Every active task in `In Progress` is capped by the WIP limit (`<= 2` items/person) and documented with explicit Acceptance Criteria and current branch name inside the GitHub Issue, preventing duplicate work.
2. **Pre-Locked Interface Contracts:** Request/response JSON schemas between the React client, FastAPI gateway, and RAG retrieval layer are frozen in [docs/ux_prototype.md](./ux_prototype.md). Either member can test against mocked endpoints or schemas without waiting on the other.
3. **Standardized Handoff Trigger:** If a team member is blocked for `> 12 hours` or unavailable for `>= 24 hours`:
   - The unavailable member pushes any work-in-progress to their feature branch and posts a handoff note on the GitHub Issue.
   - The available member reassigns only `P1` critical-path issues (deferring `P2` items if needed to keep WIP `<= 2`) and continues directly on the existing branch rather than starting a parallel duplicate branch.
4. **Automated Safety Net:** `governance-ci.yml` and `pytest` tests in `tests/` automatically validate links, layout, and API behavior during any handoff so quality never regresses under time pressure.
