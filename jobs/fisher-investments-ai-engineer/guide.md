# AI Engineer — Fisher Investments

> Source: https://builtin.com/job/ai-engineer/11972248 · Captured: 2026-11-26 (posted ~29 days earlier) · Location: Plano, TX, in-office (hybrid program possible later based on role, tenure, and performance) · Level: Senior · Comp: not listed (estimates in §3)

> PERM ad check: **Not PERM**. The posting sells the role ("exciting time to join"), names the reporting line, accepts "equivalent professional experience", and uses an ATS. There is no street address, no to-the-dollar salary, and no all-caps DUTIES/REQUIREMENTS labels.

## 1. Role snapshot

- **What the team does:** Technology Innovation's AI team at Fisher Investments, the Plano-headquartered private wealth manager (~$362B AUM, 190K+ clients). The team is "expanding Generative AI capabilities to support international growth". It builds production GenAI systems on **Azure + Databricks**, works with a separate AI Infrastructure team, and has graph databases in the mix.
- **What this hire will actually do day to day:**
  - Build FastAPI microservices that expose LLM, RAG, and agent capabilities to internal enterprise apps (advisor tools, client service, operations).
  - Run Databricks pipelines (Auto Loader → Delta Lake → Workflows) that ingest documents and data into retrieval indexes.
  - Build **graph-enhanced RAG**: model clients, accounts, securities, and documents in Neo4j or Cosmos DB Gremlin, and combine graph traversal with vector and keyword retrieval.
  - Fine-tune, evaluate, and deploy models on Azure (AI Foundry / Azure ML), self-hosting with **vLLM on GPUs** where latency or cost demands it.
  - Make it pass a regulated firm's bar: explainability (citations, provenance), evals, observability, permissions on agent tools, and governance sign-off.
- **What they're really hiring for:** (1) **A full-stack GenAI engineer who can take an LLM feature from data pipeline to production service on Azure/Databricks**. (2) **Retrieval depth, specifically graph + hybrid RAG**, delivered with the explainability and compliance a regulated wealth manager needs.
- **Red flags / open questions:**
  - The qualifications list is very broad, spanning app-level RAG/agents through distributed training, CUDA, and RAPIDS. Ask how much of the role is model training and GPU work vs. application engineering. Fisher posts separate MLE, MLOps, and "Senior AI Engineer – Data and AI" roles, so the split matters.
  - "Technology Innovation" vs. the "Data and AI" org: which one owns this role, and how do they divide work?
  - Which graph DB is actually in use: Neo4j, Stardog, or Cosmos Gremlin? Each implies a different query language and tooling.
  - The role is in-office with only a possible future hybrid program. Ask what the actual norm is for the team.
  - Comp isn't listed. Fisher's Washington AI Engineer posting shows $130K–$185K base; ask for the Plano band early.
  - "International growth": does the work include multilingual or non-US regulatory needs (UK/EU)?
  - The posting has been up about 29 days. Ask whether it's still open and where the pipeline stands.

## 2. Requirements matrix

_No `profile.md` or `resume.md` was found, so "Your level" and "Gap" are left for you to fill in. Add a `profile.md` at the repo root and re-run to get a tailored analysis._

| # | Requirement | Type | Priority | Your level (fill in) | Gap | Proof to show |
|---|-------------|------|----------|------------|-----|---------------|
| 1 | 6+ yrs building data-driven software; 3+ yrs hands-on AI | credential | Must | | | Resume with dated AI projects in production |
| 2 | Python + LLM apps: embeddings, vector DBs, RAG architecture | hard | Must | | | A RAG system with measured retrieval quality (recall@k, nDCG) and answer faithfulness |
| 3 | Generative AI incl. **multimodal** models | hard | Must | | | Ingest PDFs, tables, and scanned images with a vision-language model; answer over charts or tables |
| 4 | Azure AI Foundry + Docker + Kubernetes + GPU compute | hard | Must | | | App deployed to AKS calling Foundry models, plus a GPU node pool running a self-hosted model |
| 5 | Fine-tune, evaluate, deploy models on Azure-managed AI services | hard | Must | | | LoRA fine-tune (Foundry or Azure ML) with a before/after eval table |
| 6 | Agent frameworks, with tool integration, permissions, and safeguards | system | Must | | | Agent with role-scoped tools, read-only defaults, human approval for writes, audit log |
| 7 | **Graph-enhanced RAG / hybrid retrieval** (Neo4j, Stardog, Cosmos Gremlin) | system | Must | | | Knowledge graph built from documents; vector + BM25 + graph traversal compared against vector-only |
| 8 | Low-latency, high-throughput serving (**vLLM**, GPU deployment) | system | Must | | | vLLM benchmark: tokens/s, TTFT, p95 under concurrency; quantization tradeoffs |
| 9 | CI/CD + automated testing for GenAI apps | system | Must | | | Pipeline with unit tests and eval gates (regression thresholds) that block merges |
| 10 | Distributed training, GPU optimization, CUDA, RAPIDS | hard | Must | | | Multi-GPU fine-tune (FSDP/DeepSpeed) with throughput numbers; cuDF vs. pandas benchmark |
| 11 | FastAPI APIs and microservices exposing AI enterprise-wide | hard | Must (duty) | | | Async FastAPI service with streaming, auth, rate limits, OpenAPI |
| 12 | Databricks: Delta Lake, Auto Loader, Workflows | hard | Must (duty) | | | Bronze/silver/gold pipeline feeding a retrieval index, scheduled as a Workflow |
| 13 | Explainability, reliability, regulatory and governance compliance | domain | Must (duty) | | | Citations with provenance, model card, risk register, PII handling |
| 14 | Evaluation frameworks + observability; iterating on prompts, retrieval, context | system | Must (duty) | | | Eval dashboard; traces per request; a write-up of an iteration that moved a metric |
| 15 | Collaboration with AI leads, ML engineers, platform/infra teams | soft | Strong | | | Stories of cross-team delivery |
| 16* | Financial-services domain: RIA regulation (SEC Marketing Rule, recordkeeping), client data privacy | domain | Strong (inferred) | | | Compliance-aware design: retention, audit trail, no PII to external models without controls |
| 17* | Context engineering: chunking, reranking, context budget, query rewriting | hard | Must (inferred; "context engineering" is named) | | | Ablation table showing which retrieval and context changes helped |
| 18* | Security for LLM apps: prompt injection, data exfiltration, Entra ID / managed identity | system | Strong (inferred) | | | Red-team eval set; managed-identity auth; Key Vault |
| 19* | Cost control: model routing, caching, self-hosted vs. API | system | Strong (inferred) | | | Cost per query compared across routing strategies |
| 20* | Multilingual support for international clients | domain | Nice (inferred) | | | Multilingual retrieval eval (e.g. English + German/Japanese queries) |

_Inferred (not stated) requirements are marked with *._

## 3. Company & team research

- **Product / tech context:** Fisher Investments is a fee-based investment adviser for private clients and institutions. It manages about $362B AUM for 190K+ clients (2025). It moved its HQ from Camas, WA to Plano in 2023. Its business is advisor- and client-service-heavy, which suggests GenAI use cases in client-communication drafting, call or meeting summarization, document Q&A over statements and research, compliance review of client-facing content, and service-operations automation. These use cases are inferred from the business, not confirmed.
- **Stack evidence:** This posting names Azure AI Foundry, Databricks (Delta Lake, Auto Loader, Workflows), FastAPI, Docker/Kubernetes, vLLM, CUDA/RAPIDS, and Neo4j/Stardog/Cosmos Gremlin. Fisher is hiring a cluster of AI roles at once: AI Engineering Manager, Senior AI Engineer – Data and AI, Machine Learning Engineer, MLOps Engineer, AI Solution Architect, Data Scientist – AI, and Enterprise Architect – Data, AI. That points to an AI org being built out now. The AI Engineering Manager posting stresses LLMs, RAG, agents, MLOps/LLMOps, and responsible AI.
- **Interview process (reported):** The data is thin, mostly generic SWE, across years and offices. The reported pattern is a conversational technical phone screen (background and stack comfort) → a coding challenge → interviews with a team lead → several technical rounds → an in-person loop. Indeed reports about a month end to end and medium difficulty. Interview Query lists DSA and SQL as common topics, and a 2024 review mentions SQL inside the coding round. **Expect Python coding + SQL**, plus GenAI system design and project deep dives.
- **Comp signals:** The Plano band isn't posted. Fisher's AI Engineer posting in Camas, WA lists **$130K–$185K base**. Third-party (Salary.com) estimates for Plano "Senior AI Engineer" run about $124K–$159K. Treat these as rough figures.
- **Recent news worth mentioning:** Ken Fisher's public commentary on AI and markets (useful for showing you've engaged with the firm's own voice). Also the multi-role AI hiring push and the "international growth" framing in this posting. No specific 2026 GenAI product announcement was found.
- Sources:
  - [Built In posting](https://builtin.com/job/ai-engineer/11972248)
  - Sibling AI roles: [AI Engineering Manager (Fisher Careers)](https://jobs-fishercareers.icims.com/jobs/17927/ai-engineering-manager/job) · [Machine Learning Engineer – Data and AI](https://jobs-fishercareers.icims.com/jobs/16282/machine-learning-engineer-%e2%80%93-data-and-ai/job) · [Data Scientist – AI](https://jobs-fishercareers.icims.com/jobs/16283/data-scientist-%e2%80%93-ai/job) · [Senior AI Engineer – Data and AI (The Muse)](https://www.themuse.com/jobs/fisherinvestments/senior-ai-engineer-data-and-ai) · [Enterprise Architect – Data, AI (Dice)](https://www.dice.com/job-detail/d40edc41-39dd-4b66-b42a-6a5328aa1ac7) · [AI Engineering Manager (eFinancialCareers)](https://www.efinancialcareers.com/jobs-USA-TX-Plano-AI_Engineering_Manager.id24635897)
  - Comp: [AI Engineer, Camas WA (eFinancialCareers)](https://www.efinancialcareers.com/jobs-United_States-Camas-AI_Engineer.id24951813) · [Career.com Senior AI Engineer estimate](https://www.career.com/job/fisher-investments/senior-ai-engineer-data-and-ai/j202602271849424796611)
  - Interviews: [Interview Query guide](https://www.interviewquery.com/interview-guides/fisher-investments-software-engineer) · [Indeed interviews](https://www.indeed.com/cmp/Fisher-Investments/interviews) · Glassdoor: [1](https://www.glassdoor.com/Interview/Fisher-Investments-Interview-E38954-RVW22821432.htm) · [2](https://www.glassdoor.com/Interview/Fisher-Investments-Interview-E38954-RVW69899592.htm) · [3](https://www.glassdoor.com/Interview/Fisher-Investments-Interview-E38954-RVW19210219.htm)
  - Company: [InvestmentNews: Fisher Investments](https://www.investmentnews.com/companies/fisher-investments/263072) · [Ken Fisher on AI and the next investment wave](https://www.fisherinvestments.com/en-us/insights/videos/ken-fisher-on-whether-ai-will-lead-the-next-investment-wave)

## 4. Proposed project

### 4.1 Flagship: **LedgerGraph** — a compliance-aware advisor assistant with graph-enhanced, multimodal RAG

**Pitch:** An internal assistant for a wealth-management firm. Advisors ask questions like "Which of my clients hold energy funds and received the Q3 rebalancing letter?" or "Summarize this client's statement and flag anything our Marketing Rule check would block". It answers from a Neo4j knowledge graph plus vector and keyword indexes, built by a Databricks pipeline over synthetic statements, letters, call transcripts, and market commentary. Every claim carries a citation. It is served through FastAPI on AKS, using Azure AI Foundry models plus a vLLM-hosted fine-tuned model for compliance classification.

**Requirement coverage**

| Requirement | Where the project proves it |
|-------------|-----------------------------|
| #2 Python, embeddings, vector DB, RAG | Embedding pipeline → Azure AI Search (or pgvector) index; RAG answerer with citations |
| #3 Multimodal | Statements as PDFs and scanned images, with charts/tables extracted via a vision-language model (Foundry GPT-4o-class, or Qwen2.5-VL on vLLM) into structured holdings |
| #4 Foundry + Docker + K8s + GPU | Containerized services on AKS; frontier model via Azure AI Foundry; GPU node pool for vLLM (scale-to-zero when idle) |
| #5 Fine-tune / eval / deploy on Azure | LoRA fine-tune of a small open model (e.g. Llama 3.x 8B / Qwen 7B) as a **Marketing-Rule compliance classifier** for client-facing text, trained on Azure ML GPU compute; eval vs. a zero-shot frontier baseline |
| #6 Agents with tools, permissions, safeguards | LangGraph or Semantic Kernel agent with tools (`graph_query`, `search_docs`, `get_holdings`, `draft_client_email`). Tools are scoped by caller role (advisor sees only their own clients). Drafting returns for human approval and never sends. Every tool call goes to an audit log |
| #7 Graph-enhanced / hybrid RAG | Entities and relations (Client–Account–Holding–Security–Sector–Document–Advisor) extracted into **Neo4j**. The retriever fuses vector, BM25, and Cypher traversal (reciprocal rank fusion), with an ablation table comparing vector-only, hybrid, and hybrid+graph |
| #8 vLLM low-latency serving | vLLM serves the fine-tuned classifier and VLM; benchmark of TTFT, tokens/s, and p95 at 1/8/32 concurrent users; AWQ/FP8 quantization comparison |
| #9 CI/CD + automated tests for GenAI | GitHub Actions or Azure DevOps: pytest units, contract tests, **eval gate** (faithfulness, retrieval recall, classifier F1 thresholds), image build, Helm deploy |
| #10 Distributed training, CUDA, RAPIDS | Partly here (GPU fine-tune). Fully in side project 1 (multi-GPU FSDP + RAPIDS) |
| #11 FastAPI microservices | `ingest-api`, `rag-api` (streaming SSE), `compliance-api`; Entra ID JWT auth; rate limits |
| #12 Databricks Delta / Auto Loader / Workflows | Auto Loader picks up new docs from ADLS → bronze (raw) → silver (parsed, chunked, PII-tagged) → gold (embeddings + graph triples) → a Workflow job that pushes to indexes and Neo4j. Runnable on Databricks Free Edition or a trial workspace |
| #13 Explainability and compliance | Answers cite chunk and graph-path provenance; "why this answer" panel shows the Cypher path; PII redaction before external model calls; model card + risk register in `docs/` |
| #14 Evals + observability | Golden Q&A set (~150 questions across lookup, multi-hop graph, multimodal, and refusal); RAGAS-style metrics plus an LLM judge with human spot checks; OpenTelemetry traces → Azure Monitor / App Insights or Langfuse |
| #1, #15 Experience, collaboration | Covered elsewhere (resume, behavioral stories) |

**Architecture**

```
 Synthetic corpus (statements PDF/scans, letters, call transcripts, market commentary)
        │  upload
        ▼
   ADLS Gen2 ──Auto Loader──▶ Databricks (Delta Lake)
                               bronze: raw files + metadata
                               silver: OCR/VLM parse, chunk, PII tag, entity extraction
                               gold:   embeddings | (s,p,o) triples | holdings tables
                               └── Workflows job (scheduled / on arrival)
                                      │                 │
                         upsert vectors│                 │MERGE nodes/edges
                                      ▼                 ▼
                           Azure AI Search /        Neo4j (AuraDB free
                           pgvector (hybrid)        or container)
                                      ▲                 ▲
 ┌────────────── AKS ─────────────────┼─────────────────┼─────────────────────┐
 │                                    │                 │                     │
 │  rag-api (FastAPI, SSE) ── hybrid retriever: vector + BM25 + Cypher → RRF  │
 │      │        └── reranker ── context builder (budget, citations)          │
 │      ▼                                                                     │
 │  agent (LangGraph/SK) ── tools: graph_query · search_docs · get_holdings   │
 │      │                         draft_client_email (→ human approval)       │
 │      │  role-scoped tool auth (Entra ID claims) · audit log                │
 │      ├──▶ Azure AI Foundry (frontier LLM / VLM)                            │
 │      └──▶ compliance-api ──▶ vLLM on GPU node pool                         │
 │                               (LoRA-tuned Marketing-Rule classifier, VLM)  │
 └────────────────────────────────────────────────────────────────────────────┘
   CI/CD: GitHub Actions → pytest + eval gate → ACR → Helm → AKS
   Observability: OpenTelemetry → App Insights / Langfuse · eval dashboard
```

**Tech choices**

| Choice | Why (tied to posting) |
|--------|----------------------|
| Databricks + Delta + Auto Loader + Workflows | Named word for word in the day-to-day |
| Neo4j | First graph DB the posting lists, with the best GraphRAG tooling (LLM Graph Builder, `neo4j-graphrag`). Note in the README how Cosmos Gremlin would differ |
| Azure AI Foundry + Azure ML GPU compute | "Azure Foundry… Azure-managed AI services and compute" |
| vLLM on AKS GPU pool | "vLLM and other GPU model deployment tools" |
| FastAPI | Named for enterprise-wide AI APIs |
| LangGraph (or Semantic Kernel) | "Agent frameworks". Semantic Kernel is Microsoft-native, which may matter on an Azure-first team; mention both |
| Fine-tuned compliance classifier | A realistic regulated-firm use case that justifies fine-tuning over prompting, and gives a clean F1 metric |
| Synthetic data only | No real client data, ever. Generate it with an LLM plus Faker; say so in the README |

**Repo structure**

```
ledgergraph/
├── data/synth/                 # generator scripts (no real PII)
├── databricks/
│   ├── bundles/databricks.yml  # Databricks Asset Bundle: jobs/workflows
│   ├── notebooks/{bronze,silver,gold}.py
│   └── lib/                    # parsing, chunking, entity extraction
├── services/
│   ├── rag_api/                # FastAPI, retriever, context builder
│   ├── agent/                  # graph + tools + authz
│   ├── compliance_api/
│   └── common/                 # auth, telemetry, schemas
├── serving/vllm/               # Helm values, quantization configs, bench/
├── training/
│   ├── lora_finetune.py        # Azure ML job
│   └── azureml/job.yml
├── evals/
│   ├── golden/*.jsonl
│   ├── run_evals.py
│   └── thresholds.yaml         # CI gate
├── deploy/
│   ├── helm/
│   └── infra/                  # Bicep or Terraform: AKS, ACR, AI Search, Key Vault
├── docs/
│   ├── adr/
│   ├── model-card.md
│   ├── risk-register.md
│   └── benchmarks.md
├── .github/workflows/ci.yml
└── README.md
```

**Milestones**

| # | Milestone | Deliverable | Est. |
|---|-----------|-------------|------|
| M1 | Data + baseline RAG | Synthetic corpus; Databricks bronze/silver/gold with Auto Loader; vector index; FastAPI `rag-api` with citations; 50-question golden set | 4–5 evenings |
| M2 | Graph + hybrid | Entity extraction → Neo4j; hybrid retriever with RRF and reranker; ablation table (vector vs. hybrid vs. +graph) on 150 questions | 3–4 evenings |
| M3 | Agent + safeguards + CI | Agent with role-scoped tools, approval step, audit log; GitHub Actions with eval gate; OpenTelemetry tracing | 3 evenings |
| M4 | Multimodal + deploy | VLM statement parsing (tables/charts); AKS deploy calling Foundry; README with demo GIF | 3 evenings |
| S1 | Fine-tune + vLLM | LoRA compliance classifier on Azure ML GPU; vLLM on AKS GPU pool; latency/throughput and quantization benchmarks | 1 weekend |
| S2 | Hardening | Prompt-injection red-team set (malicious instructions planted in a client letter); PII redaction; cost-per-query model routing | 1 weekend |
| S3 | International | Multilingual queries and docs; eval per language | 2 evenings |

**Metrics to publish:**
- Retrieval: recall@10 and nDCG@10 for vector-only, hybrid, and hybrid+graph, especially on **multi-hop** questions where the graph should win.
- Answers: faithfulness / groundedness, citation accuracy, and correct refusal rate on out-of-scope or unauthorized questions.
- Multimodal: table-extraction accuracy on statement holdings (cell-level F1).
- Compliance classifier: F1 for the LoRA 7–8B model vs. a zero-shot frontier model, plus cost and latency per call.
- Serving: vLLM TTFT, tokens/s, and p95 latency at 1/8/32 concurrency; FP16 vs. AWQ/FP8.
- Agent safety: share of red-team injection attempts blocked; zero unauthorized tool calls in the authz test suite.
- Cost: $ per 1K queries by routing strategy.

**Design decisions to be ready to defend**
1. **When the graph actually helps.** Graphs help on multi-hop and relationship questions ("clients holding X who got letter Y"), and add little on single-document lookups. How you route queries (classifier vs. letting the LLM call a tool) and how you keep the graph in sync with Delta (MERGE on gold, idempotent).
2. **LLM entity extraction vs. a fixed schema.** A fixed ontology (Client/Account/Security…) with LLM extraction constrained to it, vs. open schema-free extraction. Cost, drift, and entity resolution (deduping "Apple Inc." and "AAPL").
3. **Fine-tune vs. prompt for compliance classification.** Fine-tuning gives consistency, cost, latency, and keeps data in-house on vLLM. A frontier model gives zero training and better edge-case reasoning. Show the numbers, and explain how you'd keep a human reviewer in the loop for a regulated decision.
4. **Self-host on vLLM vs. Foundry managed endpoints.** Weigh GPU utilization, scale-to-zero cold starts, data residency, quantization quality loss, and ops burden.
5. **Agent safeguards.** Authorization enforced in the *tool* layer from identity claims, never trusted from the prompt. Read-only by default; human approval for anything client-facing; audit log retained for SEC recordkeeping.

### 4.2 Side projects

- **Multi-GPU fine-tune + RAPIDS benchmark** (weekend). Covers #10: run the LoRA/QLoRA job single-GPU, then 2–4 GPUs with **PyTorch FSDP or DeepSpeed ZeRO** via `torchrun` on a rented node (Azure ND/NC spot or a short cloud GPU rental). Report tokens/s, scaling efficiency, memory per GPU, and the effect of gradient checkpointing, FlashAttention, and bf16. Add a **cuDF / cuML** notebook that speeds up a pandas/scikit-learn feature pipeline on synthetic transaction data, with a timing table. Profile one training step with Nsight Systems or the PyTorch profiler and explain the bottleneck.
- **Cosmos DB Gremlin port** (weekend, optional). Covers #7's alternative stack: re-implement LedgerGraph's graph retriever on Azure Cosmos DB for Apache Gremlin. Compare Gremlin traversals with Cypher, RU cost, and latency. Useful if the team turns out to be Azure-native for graphs.

### 4.3 Presenting it

- README outline: problem ("advisors drown in statements, letters, and research; compliance must see every client-facing word") → demo GIF (a multi-hop question answered with a graph path and citations, then a drafted email blocked by the compliance check) → architecture → retrieval ablation and serving benchmarks → safeguards and governance → ADRs → what's next.
- Demo: a 2-minute video plus a hosted read-only instance if cost allows (scale GPU to zero; fall back to a recorded demo).
- Draft resume bullets (replace bracketed numbers once measured):
  - Built a graph-enhanced RAG platform (Databricks Auto Loader → Delta → Neo4j + hybrid vector search, FastAPI on AKS) that improved multi-hop answer recall from **[X]% to [Y]%** over vector-only retrieval, with citation-level provenance.
  - Fine-tuned a 7B model with LoRA on Azure ML for compliance classification of client-facing text, reaching **[F1]** at **[N]× lower cost** than a frontier-model baseline, served with vLLM at **p95 [Z] ms** under 32 concurrent users.
  - Shipped a permission-scoped AI agent with human-in-the-loop approval and audit logging, gated in CI by an eval suite of **[N]** cases (faithfulness, refusal, prompt-injection), blocking **[P]%** of red-team attacks.

## 5. Study plan

Order is (priority × likely gap). Adjust once you fill in §2. Assumes ~8–10 hrs/week alongside a full-time job.

| Week | Focus (gap) | Resources | Output / checkpoint |
|------|-------------|-----------|---------------------|
| 1 | Databricks lakehouse: Delta, Auto Loader, Workflows, Asset Bundles | Databricks docs (Auto Loader, Delta Lake, Jobs/Workflows, Asset Bundles); Databricks Academy free "Data Engineering with Databricks" course; Databricks Free Edition | M1 pipeline running |
| 2 | RAG depth: chunking, hybrid search, reranking, eval | Azure AI Search hybrid + semantic ranker docs; Anthropic "Contextual Retrieval" post; RAGAS docs; Chip Huyen, *AI Engineering* (ch. 6–7) | Baseline vs. hybrid numbers |
| 3 | GraphRAG + Neo4j | Neo4j GraphAcademy (free: Neo4j fundamentals, Cypher, "Building Knowledge Graphs with LLMs"); `neo4j-graphrag` Python docs; Microsoft GraphRAG paper and repo (Edge et al., 2024) | M2 ablation table |
| 4 | Agents + safeguards on Azure | LangGraph docs (interrupts, checkpointing); Semantic Kernel agent docs; Azure AI Foundry Agent Service docs; OWASP Top 10 for LLM Applications | M3 with authz tests |
| 5 | Fine-tuning + Azure ML / Foundry | Hugging Face PEFT + TRL docs; Azure AI Foundry fine-tuning docs; Azure ML command jobs docs | S1 classifier + eval |
| 6 | Serving: vLLM, quantization, GPU on AKS | vLLM docs (PagedAttention, continuous batching, quantization, benchmarks); vLLM paper (Kwon et al., SOSP 2023); AKS GPU node pool docs; NVIDIA device plugin / GPU Operator docs | vLLM benchmark table |
| 7 | Distributed training, CUDA basics, RAPIDS | PyTorch FSDP tutorial; DeepSpeed ZeRO docs; Hugging Face "Ultra-Scale Playbook"; NVIDIA CUDA C++ Programming Guide (execution and memory model chapters); RAPIDS cuDF/cuML docs | Side project 1 |
| 8 | Interview loop prep: Python coding, SQL, GenAI system design, finance domain | LeetCode Python mediums; SQL window functions; SEC Marketing Rule (Rule 206(4)-1) overview on sec.gov; NIST AI RMF 1.0 | 2 mock system designs, 1 coding mock |

## 6. Interview prep

### Likely rounds
Recruiter screen → conversational technical phone screen (background, comfort with the stack) → coding challenge (Python; SQL likely included) → team-lead video interview / project deep dive → several technical rounds (GenAI system design, RAG/agents, MLOps and serving) → in-person loop in Plano with behavioral and culture questions. About a month end to end.

### Technical questions (derived from responsibilities)
- **RAG and context engineering**
  - Q: Your RAG answers are fluent but wrong about 15% of the time. How do you find out why? *Covers: separate retrieval and generation failures; recall@k on a golden set; inspect chunks; chunking, reranking, query rewriting; faithfulness metric; context ordering and budget.*
  - Q: When would you choose hybrid (BM25 + vector) over pure vector search? *Covers: exact tokens such as tickers, account IDs, and fund names; RRF; semantic reranker.*
- **Graph-enhanced RAG**
  - Q: How do you build and maintain a knowledge graph from unstructured documents? *Covers: schema/ontology, constrained LLM extraction, entity resolution, provenance edges back to chunks, incremental MERGE from Delta, quality checks.*
  - Q: Write a Cypher query for "clients whose accounts hold securities in sector X and who received document type Y in the last 90 days".
  - Q: Neo4j vs. Cosmos Gremlin vs. Stardog (RDF/SPARQL, reasoning): when does each fit?
- **Multimodal**
  - Q: How would you extract holdings tables from scanned statements reliably? *Covers: layout models (Azure Document Intelligence) vs. VLM, structured-output schemas, validation (totals reconcile), human review on low confidence.*
- **Fine-tuning and evaluation**
  - Q: When do you fine-tune vs. prompt vs. RAG? Walk through a LoRA run end to end on Azure. *Covers: data prep, train/val split, hyperparameters (rank, alpha, LR), catastrophic forgetting, eval before and after, registering and deploying.*
- **Serving**
  - Q: Explain why vLLM gets high throughput. *Covers: PagedAttention, continuous batching, prefix caching, tensor parallelism, quantization; TTFT vs. throughput tradeoffs; max-num-seqs tuning.*
  - Q: Your GPU endpoint's p95 latency spikes at 9:30am ET (market open). What do you do? *Covers: autoscaling with GPU cold starts, request queueing, prefix caching, routing overflow to a managed endpoint, KEDA on queue depth.*
- **Distributed training / GPU**
  - Q: DDP vs. FSDP vs. ZeRO-3: what's sharded, and what does it cost? *Covers: params/grads/optimizer state, communication overhead, activation checkpointing.*
  - Q: A training job's GPU utilization sits at 40%. Where do you look? *Covers: dataloader bottleneck, small batch, CPU preprocessing (RAPIDS/DALI), sync points, profiler.*
- **Agents and safety**
  - Q: How do you stop an agent reading a client email from following instructions embedded in it? *Covers: treat retrieved content as data, tool authz from identity rather than the prompt, output filtering, allow-lists, human approval, red-team evals.*
- **Pipelines and MLOps**
  - Q: How does Auto Loader detect new files, and how do you handle schema evolution? *Covers: directory listing vs. file notification mode, checkpoints, `cloudFiles.schemaEvolutionMode`, rescued data column.*
  - Q: What goes in a CI pipeline for a GenAI app? *Covers: deterministic unit tests with mocked LLM, eval suite with thresholds, prompt/version tracking, canary, online monitoring.*
- **Coding / SQL:** Python mediums (dicts/heaps/strings, writing a chunker or a top-k merge such as RRF); SQL with window functions (e.g. latest holding per account, month-over-month AUM change per client).

### System design prompts
- **Design an enterprise GenAI platform serving 10 internal apps at Fisher** (advisor assistant, client-service bot, compliance review, research summarizer). Hit: shared FastAPI gateway, model routing (Foundry vs. vLLM), tenancy and authz by Entra ID group, central retrieval service, eval and observability platform, cost attribution, governance workflow before launch.
- **Design a compliance-review system for all client-facing communications** (emails, letters, marketing). Hit: classifier + rules + LLM rationale, human reviewer queue, audit trail and retention, false-negative cost asymmetry, drift monitoring, explaining *why* something was flagged.
- **Design graph-enhanced RAG over 10 years of client documents** with nightly updates. Hit: Databricks incremental ingestion, entity resolution at scale, graph + vector index sync, permission-aware retrieval (advisor sees only their own clients), multi-hop query planning, evaluation.

### Behavioral (mapped to posting's values/responsibilities)
| Theme from posting | Question | Story to prepare (STAR) |
|--------------------|----------|-------------------------|
| "Production-ready generative AI systems" | Tell me about a GenAI system you took from prototype to production. What broke? | Concrete launch: users, metrics, the incident or quality issue and the fix |
| "Explainable, reliable, compliant" | When did you push back on shipping an AI feature because of risk? | Governance or safety concern, how you quantified it, the outcome |
| "Working closely with AI leads, ML engineers, and platform teams" | Describe a disagreement with an infrastructure or platform team. | Interface negotiation, compromise, result |
| "Monitor and improve… iterative improvements" | Tell me about an iteration that significantly moved a quality metric. | Baseline → hypothesis → experiment → numbers |
| "Expanding… to support international growth" | When did you build something that had to scale to new users or regions? | Scaling, localization, or new-market story |
| Fisher culture ("bettering the investment universe", learning framework) | Why Fisher? Why financial services? | Genuine interest in the client-outcome mission; something you learned from Fisher's market commentary |

### Questions to ask them
- Which GenAI use cases are in production today, and which is this hire's first?
- How is the work split between this team, the AI Infrastructure team, and the Data and AI org?
- Which graph DB is in use, and what problem made the team add graphs to RAG?
- How much fine-tuning and self-hosting (vLLM/GPU) happens vs. managed Foundry models?
- What does the AI governance process look like: who signs off, and what evidence do they want?
- What does "international growth" mean for the AI roadmap: languages, regions, regulations?
- What's the Plano comp band, and what does the in-office/hybrid norm look like for this team?

## 7. Resume & application tailoring

- **Keywords to mirror (from posting):** generative AI, LLMs, RAG, retrieval-augmented generation, context engineering, embeddings, vector databases, multimodal, fine-tuning, evaluation frameworks, observability, Azure AI Foundry, Azure-managed AI services, Databricks, Delta Lake, Auto Loader, Workflows, FastAPI, microservices, APIs, Docker, Kubernetes, GPU, vLLM, CUDA, RAPIDS, distributed training, GPU optimization, graph databases, Neo4j, Stardog, Azure Cosmos DB for Apache Gremlin, graph-enhanced RAG, hybrid retrieval, AI agents, agent frameworks, tool integration, permissions, operational safeguards, CI/CD, automated testing, explainable, compliant, governance, Python.
- **Bullets to rewrite / emphasize:** Lead with *production* AI: users, latency, quality metrics, and cost. Name the retrieval technique (hybrid, graph, reranking) and the gain. Add a governance or safety bullet (evals, guardrails, audit). If you have Azure or Databricks experience, make it explicit in both bullets and the skills list. Put any GPU work (serving, training, profiling) in its own bullet with numbers.
- **Cover note angle:** "I build production GenAI systems end to end: Databricks pipelines feeding graph-enhanced retrieval, FastAPI services on Kubernetes, and self-hosted models on vLLM, all with the evals and audit trail a regulated firm needs. LedgerGraph [link] is a small version of the advisor assistant I'd want to help Fisher build as it grows internationally."

## 8. Timeline & checklist

- [ ] Confirm the role is still open (posted ~29 days before capture) and ask for the Plano comp band
- [ ] Fill in §2 "Your level" (or add `profile.md` and re-run)
- [ ] LedgerGraph M1–M2 done and pushed (week 2)
- [ ] M3–M4 with ablation and benchmark numbers in README (week 4)
- [ ] S1 fine-tune + vLLM benchmark (week 5–6)
- [ ] Resume tailored with measured numbers
- [ ] Applied (date: …)
- [ ] Referral outreach (Fisher Plano AI and Data engineers on LinkedIn)
- [ ] Mock interviews: Python + SQL coding ×2, GenAI system design ×1, behavioral ×1
