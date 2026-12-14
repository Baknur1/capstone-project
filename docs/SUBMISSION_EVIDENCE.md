# CLO1 & CLO3 Submission Evidence & Traceability Audit (Track B)

- **Project:** Multilingual Academic Policy RAG Assistant (AITU Handbook Platform)
- **Competition Track:** Track B — Engineering Governance & Zero-Defect Challenge
- **Repository:** https://github.com/Baknur1/capstone-project
- **Task Board:** https://github.com/Baknur1/capstone-project/projects
- **Baseline Commit:** `5818c01` (`5818c01b20e01804ee7b250bf225c51232e60376`) — `2026-12-14`

---

## 1. End-to-End Traceability Matrix (`Charter -> Issue -> Branch -> Commit -> PR -> Merge`)

Every deliverable created after baseline `5818c01` follows strict Track B governance with zero direct pushes to `main`:

| Charter / MVP Ref | GitHub Issue | Branch | Commit Hash | Pull Request | Primary Owner | Peer Reviewer | Status |
|---|---|---|---|---|---|---|---|
| Baseline Prior Work | — | `main` (initial) | `5818c01` | Initial Baseline | `@Baknur1` | — | Baseline Locked |
| Governance Setup (`MVP-1`) | `#1` | `chore/1-repo-governance-ci` | `9d2afd1` | PR `#6` (merge `155c361`) | `@Baknur1` / `@Asyk0405` | `@Baknur1` | Merged & Done |
| Project Charter & MVP (`MVP-1`) | `#2` | `docs/2-charter-and-mvp` | `9cbe487` | PR `#7` (merge `60f0f7c`) | `@Baknur1` | `@Asyk0405` | Merged & Done |
| Prior-Work & RACI (`MVP-1`) | `#3` | `docs/3-prior-work-and-raci` | `de753b6` | PR `#8` (merge `20d2bbe`) | `@Asyk0405` | `@Baknur1` | Merged & Done |
| Backend Scaffold & Tests (`MVP-2`) | `#4` | `feat/4-backend-scaffold-tests` | `5fba745` | PR `#9` | `@Baknur1` | `@Asyk0405` | Open / Review |
| README & Evidence (`MVP-1`) | `#5` | `docs/5-readme-and-evidence` | *(this PR)* | PR `#10` | `@Asyk0405` | `@Baknur1` | Open / Review |
| MVP Backlog (`MVP-3`–`MVP-7`) | `#6`–`#10` *(Board Backlog)* | — | — | Planned Sprint Items | `@Asyk0405` / `@Baknur1` | Mutual | `To Do (MVP)` |

---

## 2. Pre-Submission Self-Check Verification (Section 4 of Specification)

| Self-Check Criterion | Verification Result | Direct Evidence |
|---|---|---|
| **Project Charter** explicitly defines Problem Statement, Stakeholders, Objectives, In/Out-of-Scope, and Measurable Success Criteria | **PASS** | [docs/CHARTER.md](./CHARTER.md) |
| **Agreed MVP** clearly separates v1 `Must Have` from deferred v2 features with concrete Definition of Done criteria | **PASS** | [docs/MVP.md](./MVP.md) |
| **Prior-Work Snapshot** reflects the actual starting baseline (existing assets, links/files, commit hash, risks) rather than a finished product | **PASS** | [docs/PRIOR_WORK.md](./PRIOR_WORK.md) (`5818c01`) |
| **Repository & Task Board Setup** enforces protected `main`, PR template, CI checks, WIP limits (`<= 2`/person), custom fields, and populated backlog | **PASS** | [.github/pull_request_template.md](../.github/pull_request_template.md), [.github/workflows/governance-ci.yml](../.github/workflows/governance-ci.yml), [docs/QA_CHECKLIST.md](./QA_CHECKLIST.md) |
| **Individual Responsibilities** assign clear deliverables, RACI roles, mutual peer review, and handoff continuity | **PASS** | [docs/RACI.md](./RACI.md) |

---

## 3. Live Peer Audit Verification Commands

Inspectors and peer auditors can independently verify Track B compliance in under 10 seconds:

```bash
# 1. Confirm ZERO direct pushes to main after baseline 5818c01
#    (Every commit on first-parent history must be a Merge pull request commit)
git log --first-parent --oneline 5818c01..main

# 2. Confirm exact pre-sprint baseline state (no src code or governance files yet)
git ls-tree -r --name-only 5818c01

# 3. Run automated governance & API unit tests
pytest -v tests/
```

---

## 4. Visual Evidence Checklist for Live Demo

During the live defense demo, present the following live views in GitHub:
1. **Branch Protection Settings:** `Settings -> Branches` showing `main` protected (`Require a pull request`, `Require approvals = 1`, `Dismiss stale approvals`, `Do not allow bypassing`).
2. **GitHub Projects Delivery Board:** 5 workflow columns (`Charter & Setup`, `To Do (MVP)`, `In Progress` with WIP limit, `Review / QA`, `Done`), custom fields (`Priority`, `CLO Tag`, `Due Date`), and PR badges linked directly on Issue cards.
3. **Closed Pull Requests (`#6`, `#7`, `#8`, `#9`, `#10`):** Completed PR template checklists, green `Governance & QA CI` (`PR Traceability Check` + `Automated Governance & Unit Tests`), and mutual peer approvals between `@Baknur1` and `@Asyk0405`.
