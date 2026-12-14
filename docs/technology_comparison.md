# Technology Comparison & Architecture Trade-Off Analysis

---

## 1. Overview & Evaluation Principles

The architecture of the **Multilingual Academic Policy RAG Assistant** requires balancing engineering feasibility, strict regulatory grounding, low inference latency, and multilingual accuracy across three languages (English, Kazakh, Russian). 

In accordance with engineering evaluation guidelines, this document conducts an objective comparative analysis across key structural layers of the system:
1. **Frontend Client Layer:** Web UI for streaming chat, interactive citations, and academic tools.
2. **Backend API & Orchestration Layer:** Gateway, session management, and asynchronous RAG pipeline execution.
3. **Vector Database & Search Layer:** Storage, HNSW indexing, and payload metadata filtering.
4. **Multilingual Embedding & Cross-Lingual Retrieval:** Semantic representation bridging Kazakh/Russian questions to English regulations.
5. **Generative LLM Engine:** Answer formulation with strict grounded context constraints.
6. **State & Caching Layer:** High-speed retrieval caching and rate limiting.

---

## 2. Layer 1: Frontend Client Framework

The frontend must support real-time token streaming (via WebSocket or SSE), responsive citation drawers with highlighted policy clauses, embedded interactive calculators (GPA and 70% attendance limit), and localization (KZ/RU/EN).

### Candidates Evaluated:
1. **React (with Next.js / Vite):** Declarative component model, rich ecosystem for AI streaming hooks (`@ai-sdk/react`), wide community support.
2. **Vue.js 3 (Composition API / Nuxt):** Lightweight, reactive proxy system, clean single-file component structure.
3. **Angular 17+:** Comprehensive enterprise framework with built-in dependency injection and RxJS observables.

### Comparative Evaluation Matrix:

| Evaluation Criteria | React (Vite / Next.js) | Vue.js 3 (Nuxt 3) | Angular 17+ |
|---|---|---|---|
| **Streaming UI Ecosystem** | **Excellent** (Native AI streaming hooks, Vercel AI SDK, headless drawer primitives) | **Good** (Requires custom SSE wrappers or community adapters) | **Moderate** (Heavy RxJS boilerplate for WebSocket streams) |
| **Component Reusability** | **High** (Modular drawer components, stateful calculator widgets) | **High** (SFC scoped CSS, reusable composables) | **High** (Strict modular architecture, heavier footprint) |
| **Localization (i18n)** | **Excellent** (`i18next` / `next-intl` seamless namespace switching) | **Good** (`vue-i18n` with composition API) | **Good** (Angular built-in localize compiler) |
| **Bundle Size & Startup** | **Very Fast** (Vite esbuild bundle < 150KB initial gzip) | **Very Fast** (Vite-based build, small runtime) | **Moderate to Heavy** (Higher initial vendor bundle) |
| **Team Velocity** | **Highest** (Existing team proficiency, rapid prototyping) | **Moderate** (Secondary learning curve for team) | **Lower** (Steep learning curve, strict structure) |

> **Decision:** **React (with Vite / Next.js) + TailwindCSS + Lucide Icons.**  
> *Justification:* React provides the fastest rendering cycle for chunked text streaming, headless drawer integration for citation viewing, and the highest team familiarity, reducing development overhead.

---

## 3. Layer 2: Backend API & Service Layer

The backend serves as the central API Gateway and orchestrator: it validates client requests, authenticates users (Google OAuth for `@astanait.edu.kz` and JWT for staff), interfaces with the vector database, manages caching, and coordinates token streams from the LLM.

### Candidates Evaluated:
1. **Python FastAPI:** Modern, high-performance asynchronous web framework based on Starlette and Pydantic.
2. **Node.js (NestJS / Express):** Event-driven JavaScript/TypeScript server runtime with asynchronous non-blocking I/O.
3. **Django REST Framework (DRF):** Mature, batteries-included Python web framework with powerful ORM.

### Comparative Evaluation Matrix:

| Evaluation Criteria | Python FastAPI | Node.js (NestJS / Express) | Django REST Framework |
|---|---|---|---|
| **Native AI/NLP Interoperability** | **Native** (Direct execution of LangChain, LlamaIndex, PyTorch, HuggingFace) | **Poor / External** (Requires HTTP bridges or microservice RPC to Python worker) | **Native** (Runs in Python ecosystem) |
| **Concurrency & Async Performance** | **High** (ASGI event loop, native async/await for I/O-bound LLM streams) | **Very High** (Node event loop excels at high-concurrency WebSockets) | **Moderate** (WSGI-bound traditionally; ASGI support is verbose) |
| **Schema Validation & Typing** | **Built-in** (Pydantic v2 with C-extension speed, auto OpenAPI docs) | **High** (TypeScript interfaces + class-validator in NestJS) | **Moderate** (DRF Serializers have higher serialization overhead) |
| **Architectural Simplicity** | **High** (Single-service backend encapsulates both API and RAG logic) | **Low** (Requires 2 services: Node API Gateway + Python AI microservice) | **Moderate** (Overkill boilerplate for a service without relational DB) |

> **Decision:** **Python FastAPI.**  
> *Justification:* Eliminates the operational and latency overhead of maintaining a two-tier backend (Node.js Gateway + Python AI worker). FastAPI executes asynchronous I/O natively while interfacing directly with Python-based embedding models, vector store clients, and Ragas evaluation suites in a single unified codebase.

---

## 4. Layer 3: Vector Database & Retrieval Engine

The vector database must store dense document embeddings, perform approximate nearest neighbor (ANN) search, and execute strict metadata filtering (e.g., filter by `document_id`, `section_number`, `status: active`, `effective_date`).

### Candidates Evaluated:
1. **Qdrant:** Rust-based specialized vector search engine with payload-based filtering and HNSW indexing.
2. **ChromaDB:** Lightweight embedded vector database written in Python/C++.
3. **pgvector (PostgreSQL extension):** Relational database extension enabling vector similarity search alongside standard tables.

### Comparative Evaluation Matrix:

| Evaluation Criteria | Qdrant | ChromaDB | pgvector (PostgreSQL) |
|---|---|---|---|
| **Underlying Engine** | **Rust** (Engineered for high-concurrency, memory-efficient vector operations) | **Python / C++** (Good for local development, resource-heavy at scale) | **C / PostgreSQL** (Runs inside PostgreSQL relational engine) |
| **Payload Metadata Filtering** | **Strict & Highly Optimized** (Payload indexing allows immediate pre-filtering before HNSW) | **Basic** (Filtering on large document sets degrades query latency) | **High** (Full SQL WHERE clauses combined with IVFFlat / HNSW indexes) |
| **Horizontal Scalability** | **Built-in Distributed Clustering** (Native gRPC/REST APIs, raft consensus) | **Single-node primarily** (Distributed edition in early stages) | **Standard DB Replication** (Connection pooling, read replicas) |
| **Deployment Footprint** | **Lightweight Docker Container** (< 50MB image, very low idle RAM) | **Very Lightweight** (Can run in-memory or embedded) | **Heavier** (Requires running full PostgreSQL relational instance) |
| **Production Readiness** | **High** (Production deployments in enterprise RAG pipelines) | **Moderate** (Rapidly evolving API, breaking changes between versions) | **High** (Battle-tested relational reliability) |

> **Decision:** **Qdrant.**  
> *Justification:* Qdrant's payload-based filtering is essential for university regulations: when querying academic status or retakes, search must strictly filter out superseded historical policies and restrict searches to the relevant document category before ranking, ensuring sub-50ms retrieval latency.

---

## 5. Layer 4: Multilingual Embedding & Cross-Lingual Retrieval

Official AITU academic regulations and policies are published primarily in English, whereas students formulate queries in Kazakh and Russian. The embedding model must create an aligned semantic vector space where a Kazakh query (e.g., *«FX бағасын қайта тапсыру ережелері»*) is located adjacent to the corresponding English clause (*«Article 4.2: Retake procedures for course grade FX»*).

### Candidates Evaluated:
1. **BAAI/bge-m3:** State-of-the-art multilingual model supporting Dense retrieval, Multi-Vector (ColBERT), and Sparse lexical search across 100+ languages with 8192-token context.
2. **Cohere Multilingual Embed (v3.0):** Commercial embedding API tuned specifically for cross-lingual enterprise search and legal terminology.
3. **OpenAI text-embedding-3-small:** Cost-effective general embedding model with 1536 dimensions.

### Comparative Evaluation Matrix:

| Evaluation Criteria | BAAI/bge-m3 | Cohere Multilingual v3 | OpenAI text-embedding-3-small |
|---|---|---|---|
| **Cross-Lingual Alignment (KZ/RU $\rightarrow$ EN)** | **Superior** (Extensive pre-training on low-resource Turkic languages) | **Superior** (Specifically optimized for cross-lingual enterprise matching) | **Moderate** (Strong English/Russian, weaker semantic representation for Kazakh) |
| **Max Context Window** | **8192 tokens** (Enables embedding entire articles and subsections) | **512 tokens** (Requires fine-grained subclause chunking) | **8191 tokens** |
| **Execution Mode** | **Open-Weights / Self-Hostable** (Runs on local GPU/CPU or inference endpoint) | **Proprietary SaaS API** (Requires external cloud requests) | **Proprietary SaaS API** (External dependency) |
| **Hybrid Search Support** | **Native** (Generates dense, lexical sparse, and ColBERT vectors in one pass) | **Dense only** (Lexical search requires separate BM25 index) | **Dense only** |

> **Decision:** **BGE-M3 (with Cohere Multilingual fallback).**  
> *Justification:* BGE-M3 provides native support for Kazakh morphology and allows the project to run both in cloud demonstrations and within an isolated on-premise university network without sending internal regulations to third-party endpoints.

---

## 6. Layer 5: Generative LLM Engine & Guardrails

The generative engine must synthesize retrieved regulatory context into clean, conversational answers, strictly adhere to legal excerpts, enforce clause-level citations, and politely decline out-of-domain inquiries.

### Candidates Evaluated:
1. **Google Gemini 2.5 Flash:** Cloud API providing ultra-low first-token latency, native trilingual fluency, and strong reasoning over long context.
2. **OpenAI GPT-4o-mini:** Cost-efficient multimodal model with high instruction adherence.
3. **Meta Llama-3-8B-Instruct (Self-Hosted via vLLM):** Open-source 8B model run on a private GPU instance.

### Comparative Evaluation Matrix:

| Evaluation Criteria | Gemini 2.5 Flash | OpenAI GPT-4o-mini | Llama-3-8B-Instruct (vLLM) |
|---|---|---|---|
| **Inference Latency (TTFT)** | **Lowest (< 300ms)** | **Low (< 450ms)** | **Moderate (Dependent on local hardware)** |
| **Kazakh Language Fluency** | **High** (Strong Kazakh syntax and academic terminology) | **Moderate to High** | **Moderate** (Occasional Russian loanwords without fine-tuning) |
| **Strict Citation Grounding** | **High** (Excellent prompt adherence for verbatim citation brackets) | **High** | **Moderate** (Requires precise system prompt engineering) |
| **Data Privacy & Governance** | Cloud API (Subject to Google Cloud data processing terms) | Cloud API | **100% On-Premise** (Zero external data transit) |

> **Decision:** **Hybrid Dual-Provider Pattern (Gemini 2.5 Flash as Primary, Llama-3-8B as On-Premise Provider).**  
> *Justification:* The application implements an abstract `BaseLLMClient` interface. For live interactive demonstrations and benchmark evaluations, Gemini 2.5 Flash provides optimal streaming speed and natural Kazakh/Russian responses. The backend can switch to local Llama-3-8B via a single environment variable (`LLM_PROVIDER=vllm`) to satisfy institutional compliance requirements.

---

## 7. Architectural Alignment Summary

The selected technologies form a coherent, tightly coupled pipeline that directly addresses every functional and non-functional requirement defined for the project:

```
[Student / Advisor Web Browser]
          │
          ▼ HTTPS / WSS
[React + Tailwind Frontend] ──(Streaming WebSocket)──┐
          │                                           ▼
          │                            [FastAPI Backend Gateway]
          │                                 │              │
          │                   (Auth / Rate Limiting)   (Cache Check)
          │                                 │              │
          │                                 ▼              ▼
          │                         [Google OAuth]    [Redis Cache]
          │                                 │
          ▼                                 ▼
[Citation Drawer & UI] ◄────── [RAG Ingestion & Query Pipeline]
                                  │                  │
                         (Vector Search)     (Cross-Lingual LLM)
                                  │                  │
                                  ▼                  ▼
                         [Qdrant (BGE-M3)]   [Gemini 2.5 Flash / Llama-3]
```

### Key Architectural Benefits:
1. **End-to-End Type Safety:** Pydantic schemas in FastAPI ensure structured API outputs matching TypeScript interfaces on the React frontend.
2. **Sub-2-Second End-to-End Latency:** Redis vector caching + Qdrant HNSW search + Gemini Flash streaming guarantees the student sees the first token in under 1.5 seconds.
3. **Strict Auditability:** Every generated answer is mathematically bounded by the retrieved Qdrant payload, enabling the frontend Citation Drawer to display the exact clause title, article number, and PDF download link.
