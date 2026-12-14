# Engineering Governance & QA Verification Checklist (Track B)

This checklist defines the **automated** and **manual** quality gates required before any Pull Request may be merged into the protected `main` branch.

---

## 1. Automated Quality Gates (GitHub Actions — `governance-ci.yml`)

Every Pull Request targeting `main` automatically executes two CI jobs:

| Job | Automated Verification | Pass Criteria |
|---|---|---|
| **PR Traceability Check** | Verifies that the PR title or description links an active GitHub Issue (`#N` / `Closes #N`) and includes the PR template QA checklist. | Exit code `0` (required status check) |
| **Automated Governance & Unit Tests** | Executes `pytest -v tests/` to verify required repository layout, valid local Markdown links, absence of tracked secrets/env files, and passing application unit tests. | 100% of test cases pass |

---

## 2. Manual Peer-Review QA Checklist

The assigned peer reviewer (teammate) must manually verify every item below before submitting an **Approve** review:

### A. Traceability & Git Hygiene (CLO3)
- [ ] **Zero Direct Pushes:** Work is submitted exclusively from a dedicated feature/docs/chore branch (`<type>/<issue-id>-<short-slug>`).
- [ ] **Commit Naming:** Commit messages clearly describe the change and reference the linked issue ID (e.g., `docs: add Project Charter (#2)`).
- [ ] **Board Alignment:** The corresponding GitHub Projects card has `Assignee`, `Priority`, `CLO Tag`, and `Due Date`, is in `Review / QA`, and respects the WIP limit (`<= 2` active `In Progress` items per team member).

### B. Scope & Charter Compliance (CLO1)
- [ ] **In-Scope Only:** Changes align strictly with the linked Issue Acceptance Criteria and Agreed MVP scope (no unapproved v2 scope creep).
- [ ] **Consistency:** Numbers, domain terms (e.g., AITU 70% attendance rule, 3-trimester model, 5 core pilot regulations, Ragas target thresholds), and links match across documents.

### C. Security, Cleanliness & Verification
- [ ] **No Secrets:** No `.env`, API keys, credentials, or personal tokens committed.
- [ ] **No Broken Assets:** All referenced local files, diagrams, and wireframe screenshots exist at their linked paths.
- [ ] **Verification Evidence:** Reviewer leaves at least one substantive review comment confirming verification before clicking **Approve**.

---

## 3. Release & Merge Rules

1. Direct pushes and force pushes to `main` are blocked by GitHub Branch Protection (including administrators).
2. Merging requires **at least 1 peer approval** from the other team member and **all required CI status checks green**.
3. Upon merge, the linked Issue closes automatically (`Closes #N`) and moves to `Done` on the delivery board.
