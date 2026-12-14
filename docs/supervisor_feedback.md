# Architecture Review & Iteration Log

---

## Initial Concept Review Milestone

### 1. Initial Concept Checkpoint

* **Focus Area:** Concept formulation, problem scope, and preliminary architecture draft.  
* **Supervisor Comments:**
  1. *Platform Scope:* The initial proposal described an assistant delivered primarily as a Telegram bot. The review noted that for a Software Engineering capstone project, a Telegram bot client does not demonstrate sufficient full-stack complexity. The team was instructed to design and implement a comprehensive **multilingual web platform** incorporating dedicated student services, interactive citation verification, and a role-based administrative dashboard for university staff.
  2. *Citation Precision & Legal Grounding:* The supervisor stressed that in university regulation domains, answering without exact source attribution is unacceptable. The RAG architecture must enforce clause-level citations with verbatim document excerpts.
  3. *Multilingual Support:* Official AITU academic regulations and policies are published primarily in English, whereas students frequently submit queries in Kazakh or Russian. The search pipeline must support Cross-Lingual Retrieval (matching Kazakh/Russian student queries against English legal policy documents) without degrading retrieval recall or translation fidelity.
  4. *Quantitative Evaluation:* The evaluation plan must not rely on subjective user feedback alone. It must implement standardized quantitative metrics (Faithfulness, Answer Relevance, Context Recall) measured against an established baseline.

---

### 2. Team Action & Architectural Revisions

| Supervisor Feedback Item | Team Decision & Implementation | Status / Verification |
|---|---|---|
| **Pivot from TG Bot to Web Platform** | Transitioned system architecture to a reactive Single Page Application (React, TailwindCSS) with WebSocket streaming, interactive citation drawer, and dedicated moderator portal. | **Addressed** in `docs/project_proposal.md`, `docs/technology_comparison.md`, and `docs/ux_prototype.md`. |
| **Enforce Clause-Level Citations** | Designed hierarchical chunking algorithm capturing `[Document Title -> Section -> Article -> Clause]` in vector metadata. Developed interactive Citation Drawer UI. | **Addressed** in `docs/requirements_specification.md` and `docs/ux_prototype.md`. |
| **Multilingual Cross-Lingual Retrieval** | Configured dense multilingual embeddings (`BGE-M3` / `Cohere Multilingual`) in Qdrant to match Kazakh and Russian queries directly against English-language AITU regulations, generating grounded answers in the user's preferred language. | **Addressed** in `docs/technology_comparison.md` and `docs/literature_review.md`. |
| **Rigorous Quantitative Evaluation** | Constructed a 75-question ground truth benchmark (25 KZ, 25 RU, 25 EN) evaluated via the Ragas framework across 3 core metrics against a BM25 baseline. | **Addressed** in `docs/verification_and_risks.md`. |

---

### 3. Review Checkpoint Outcome

* **Evaluation:** The revisions comprehensively address all preliminary feedback. The project scope is well-defined, the engineering complexity is justified, and the documentation satisfies all baseline design criteria.  
* **Recommendation:** Approved to proceed to project initiation, chartering, and workspace setup.
