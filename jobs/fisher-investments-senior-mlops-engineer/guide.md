# Senior MLOps Engineer — Fisher Investments

> Source: https://builtin.com/job/senior-mlops-engineer/11972254 · Captured: 2026-11-27 · Location: Plano, TX, in-office (hybrid WFH program possible later, based on role, tenure, and performance) · Level: Senior (10+ yrs) · Comp: not listed (see §3) · Posted 2026-10-29 · **Built In listing valid through 2026-11-28, so apply now**

> PERM ad check: **Not PERM**. No PERM signals: the posting has a team and reporting line ("AI Team Leader, Technology Innovation"), sells the role and benefits, has no dollar-exact salary, uses no "foreign equivalent" or "progressive experience" wording, and is distributed via ATS/Built In.

> 🔗 **Same team as the [AI Engineer guide](../fisher-investments-ai-engineer/guide.md)** in this repo: same reporting line, same stack, same posting batch (IDs 11972248 vs. 11972254). This guide reuses that research. Its flagship is the **platform that ships** that guide's LedgerGraph app, so the two projects stack into one portfolio rather than duplicating each other.

## 1. Role snapshot

- **What the team does:** Technology Innovation's AI team at Fisher Investments (a fee-based adviser with about $362B AUM) is building out ML and GenAI capability "to support our international growth". Fisher is hiring a cluster of AI roles at once (AI Engineering Manager, AI Engineer, Senior AI Engineer, ML Engineer, Data Scientist, AI Solution Architect, and this MLOps role), which means the **platform is being built now, not inherited**.
- **What this hire will actually do day to day:**
  - Turn notebooks and experiments from the AI lead and ML engineers into reproducible **Databricks** pipelines (ingest → validate → features → train/fine-tune → evaluate → deploy), packaged with **Databricks Asset Bundles**.
  - Own **CI/CD for everything that changes AI behavior**: code, model artifacts, **prompt templates, retrieval/context configs, eval datasets**, and infrastructure.
  - Operationalize **RAG** end to end (ingestion, chunking, embedding, indexing, retrieval, context assembly) with retrieval and response-quality evals as release gates.
  - Run inference: FastAPI services and model endpoints on **AKS** and **Azure AI Foundry**, plus **vLLM** on GPU nodes, scaled to workload and watched for latency, throughput, availability, and cost.
  - Operate a **graph database** behind knowledge-graph or relationship-based retrieval.
  - Provide versioning, experiment tracking, deployment traceability, access controls, and audit, working with security and governance teams in a regulated adviser.
- **What they're really hiring for:** (1) **Production MLOps/LLMOps on Azure + Databricks**: reproducible pipelines, multi-artifact CI/CD with quality gates, IaC, traceability. (2) **Serving GenAI reliably and cheaply**: GPU inference (vLLM), AKS scaling, RAG operations, monitoring.
- **Red flags / open questions:**
  - **The Built In listing expires 2026-11-28.** Apply today, then check the Fisher careers (iCIMS) site for the canonical listing.
  - 10+ years overall and 5+ years of hands-on ML engineering is a high bar for "Senior". Ask how flexible it is and how the role is leveled against the ML Engineer and AI Engineer roles.
  - The qualification list blends MLOps with ML-research items (distributed training, CUDA, RAPIDS). Ask which are day-one versus nice-to-have.
  - Ask about **IaC tooling** (Terraform vs. Bicep), **CI system** (Azure DevOps vs. GitHub Actions), and **graph DB** (Neo4j vs. Cosmos DB Gremlin vs. other). The posting names none of these.
  - Ask what's live in production today versus experimental, and what the data-residency constraints are for international growth.
  - In-office, with hybrid only after eligibility. Confirm expectations.

## 2. Requirements matrix

_No `profile.md` / `resume.md` was found, so "Your level" and "Gap" are left for you to fill in. Add a `profile.md` at the repo root and re-run to get a tailored analysis._

| # | Requirement | Type | Priority | Your level (fill in) | Gap | Proof to show |
|---|-------------|------|----------|------------|-----|---------------|
| 1 | 10+ yrs data-driven software; 5+ yrs hands-on ML engineering | credential | Must | | | Resume timeline with ML systems you owned |
| 2 | 8+ yrs Python: production services, APIs, data pipelines | hard | Must | | | Typed, tested, packaged Python services and pipelines |
| 3 | Deployed and operated ML / GenAI in production | system | Must (core) | | | A system with real traffic: SLOs, incidents, rollbacks, cost |
| 4 | **Databricks**: Delta Lake, Auto Loader, Workflows, Feature Engineering, **Asset Bundles** | hard | Must (core) | | | DAB-packaged project deployed to dev/staging/prod targets via CI |
| 5 | End-to-end data + ML pipelines on Azure/Databricks (ingest → validate → features → train/fine-tune → eval → deploy) | system | Must (resp.) | | | Medallion pipeline + training/fine-tune job + gated deployment |
| 6 | **CI/CD + automated testing** for data and ML systems | system | Must (core, repeated) | | | Pipeline with unit, data-quality, model, retrieval, and safety gates |
| 7 | CI/CD for **prompt templates, retrieval/context configs, eval datasets** as versioned artifacts | system | Must (resp.) | | | Config-as-code + registry; a prompt change triggers evals before promotion |
| 8 | **RAG / context engineering operations**: chunking, embeddings, indexing, retrieval, context assembly, quality evals | hard | Must (resp.) | | | Re-indexing pipeline with versioned indexes; recall@k / faithfulness gates |
| 9 | **Azure AI Foundry**, **AKS**, Docker, **GPU-backed workloads** | hard | Must | | | Services on AKS with a GPU node pool; Foundry model deployment |
| 10 | **Graph databases** for knowledge graphs / relationship-based retrieval | hard | Must | | | Operate Neo4j (or Cosmos Gremlin): graph build pipeline, backups, schema migrations, query latency |
| 11 | FastAPI microservices exposing inference | hard | Must (resp.) | | | Async FastAPI with streaming, auth, health probes, load-tested |
| 12 | Model-serving endpoints scaled to workload | system | Must (resp.) | | | HPA/KEDA autoscaling; scale-to-zero GPU; load-test curves |
| 13 | **Infrastructure as code**: consistent, repeatable, auditable environments | system | Must (resp.) | | | Terraform (or Bicep) for AKS, GPU pools, Key Vault, storage, Databricks workspace |
| 14 | Versioning, experiment tracking, deployment traceability | system | Must (resp.) | | | MLflow + Unity Catalog registry; every deployment traceable to git SHA, model version, data version |
| 15 | Monitoring: model quality, pipeline reliability, latency, throughput, availability, **cost** | system | Must (resp.) | | | Dashboards + alerts; drift and retrieval-quality monitors; $/1K requests |
| 16 | Access controls, auditability, safeguards with security/governance | system | Must (resp.) | | | Entra ID / managed identities, Unity Catalog grants, Key Vault, audit logs |
| 17 | Collaboration with AI lead, ML/data engineers, platform teams | soft | Must | | | Stories of productionizing someone else's experiment |
| 18 | BS in CS/AI or equivalent | credential | Must | | | Resume |
| 19 | **vLLM** / GPU serving for low latency, high throughput | hard | Strong (listed last) | | | Benchmark: TTFT, tokens/s, p95 vs. concurrency; quantization tradeoffs |
| 20 | Distributed training, GPU optimization, **CUDA, RAPIDS** | hard | Strong / Nice | | | Multi-GPU fine-tune (DDP/FSDP); cuDF vs. pandas benchmark |
| 21* | LLM fine-tuning ops (LoRA/QLoRA), eval-before-promote | system | Strong (inferred: "fine-tuning") | | | Reproducible fine-tune job registered with lineage and eval report |
| 22* | Regulated-industry ML governance (SEC/FINRA adviser): model inventory, approvals, PII handling, retention | domain | Strong (inferred) | | | Model cards, approval step in the release pipeline, PII redaction |
| 23* | Multi-region / data-residency awareness for "international growth" | system | Nice (inferred) | | | Environment per region via IaC; residency notes in the design doc |
| 24* | Release strategies for models: shadow, canary, A/B, rollback | system | Must (inferred) | | | Canary with automatic rollback on SLO or eval regression |

_Inferred (not stated) requirements are marked with *._

## 3. Company & team research

- **Product / tech context:** Fisher Investments is a fee-based investment adviser (about $362B AUM, 190K+ clients). It moved its HQ to Plano in 2023. GenAI use cases are likely advisor and client-service heavy: document Q&A over statements and research, communication drafting, compliance review, and operations automation. These are inferred from the business, not confirmed. See the [AI Engineer guide §3](../fisher-investments-ai-engineer/guide.md) for full sources.
- **Stack evidence:** This posting names Azure (AI Foundry, AKS), Databricks (Delta Lake, Auto Loader, Workflows, Feature Engineering, Asset Bundles), Python/FastAPI, Docker/Kubernetes, vLLM, CUDA/RAPIDS, and graph DBs. The sibling AI Engineer posting names Neo4j/Stardog/Cosmos Gremlin as graph options. Neither names an IaC tool or CI system, so ask. **Databricks MLOps Stacks** (Databricks' official DAB-based MLOps template) is the reference pattern to know, since it is DABs + CI + dev/staging/prod by design.
- **Interview process (reported):** Data is thin and generic to Fisher software roles: technical phone screen → coding challenge (Python, and **SQL comes up**) → team-lead interview → technical rounds → in-person loop, about a month end to end. For this role expect **MLOps system design** (training-to-serving platform, RAG ops) and a deep dive on a production ML system you ran.
- **Comp signals:** Not posted for Plano. The sibling AI Engineer role in Camas, WA listed **$130K–$185K base**. A senior MLOps role requiring 10+ years plausibly sits at or above that band, but this is unverified, so ask early.
- **Recent news worth mentioning:** The multi-role AI hiring push and the "international growth" framing (repeated in this posting). No specific 2026 GenAI launch was found.
- Sources: [AI Engineer guide (this repo)](../fisher-investments-ai-engineer/guide.md) with its linked sources: [Fisher careers sibling roles](https://jobs-fishercareers.icims.com/jobs/17927/ai-engineering-manager/job) · [Interview Query](https://www.interviewquery.com/interview-guides/fisher-investments-software-engineer) · [Indeed interviews](https://www.indeed.com/cmp/Fisher-Investments/interviews) · [Camas comp (eFinancialCareers)](https://www.efinancialcareers.com/jobs-United_States-Camas-AI_Engineer.id24951813) · [InvestmentNews profile](https://www.investmentnews.com/companies/fisher-investments/263072)

## 4. Proposed project

### 4.1 Flagship: **LedgerOps**, a governed Azure + Databricks MLOps/LLMOps platform for a wealth-management RAG and fine-tuned model stack

**Pitch:** The production platform behind an advisor-assistant GenAI app. If you build the AI Engineer guide's LedgerGraph, this is the platform that ships it. Otherwise LedgerOps includes a minimal RAG service. **Everything that changes AI behavior is a versioned artifact**: code, fine-tuned model, prompt templates, retrieval config, vector and graph index versions, and eval datasets. Each goes through one CI/CD path with **data, model, retrieval, and safety quality gates**, packaged as **Databricks Asset Bundles** and promoted dev → staging → prod. Serving runs on **AKS** (FastAPI + **vLLM** on a scale-to-zero GPU pool) and **Azure AI Foundry**. All of it is provisioned by IaC and traced from any response back to its git SHA, model version, index version, and data snapshot. Headline claims: **a bad prompt or chunking change is blocked before prod, p95 latency X ms at Y RPS, $Z per 1K requests, and 100% of deployments traceable.**

**Requirement coverage**

| Requirement | Where the project proves it |
|-------------|-----------------------------|
| #4, #5 Databricks + E2E pipelines | Auto Loader (ADLS → bronze) → expectations-validated silver → gold features/chunks in Delta. Databricks Feature Engineering table for a small tabular model (e.g. client-churn propensity on synthetic data). Workflows job DAG: ingest → validate → features → train → evaluate → register → deploy. All defined in `databricks.yml` (DAB) with `dev`/`staging`/`prod` targets |
| #6, #7 Multi-artifact CI/CD + tests | GitHub Actions (or Azure DevOps). PR: pytest units, `databricks bundle validate`, data-contract tests. Merge: deploy bundle to staging, run eval job, **gate**, then promote. Prompts (`prompts/*.yaml`), retrieval config (`retrieval.yaml`: chunker, size, overlap, embed model, top-k, reranker), and eval datasets are versioned. Changing any one of them triggers the eval gate |
| #8 RAG ops | Ingestion → chunking → embedding job writes a **versioned index** (`idx_v{n}`) to Azure AI Search (or Databricks Vector Search). Blue/green index swap via alias only after recall@k and faithfulness clear thresholds against the golden set. Context assembly is logged per request |
| #10 Graph DB ops | Gold-layer entity/relation triples → Neo4j (on AKS via Helm, or AuraDB) with an idempotent graph build job. Schema constraints as migrations. Nightly backup + restore drill. Graph-query latency in dashboards. Graph retrieval used as a RAG retriever |
| #9, #11, #12, #19 Serving | FastAPI `rag-api` (streaming SSE, Entra ID JWT) on AKS. vLLM serves a LoRA-fine-tuned small model on a **GPU node pool with KEDA scale-to-zero**. Frontier model via an Azure AI Foundry deployment, with fallback routing. Load test at 1/8/32/64 concurrency |
| #13 IaC | Terraform: resource group, VNet, AKS (+ GPU pool), ACR, Key Vault, ADLS, Azure AI Search, Foundry/OpenAI deployment, Databricks workspace + Unity Catalog grants. `terraform plan` on PR, apply on merge, per-env workspaces |
| #14, #21 Versioning, tracking, traceability, fine-tuning | MLflow experiments; models in **Unity Catalog registry** with aliases (`@champion`/`@challenger`). LoRA fine-tune as a Databricks GPU job, logged with dataset version (Delta time travel) + eval report. Each API response carries headers for `model_version`, `prompt_version`, `index_version`, and `git_sha` |
| #15, #24 Monitoring + release safety | OpenTelemetry → Azure Monitor / App Insights (or Prometheus/Grafana): latency, TTFT, tokens/s, error rate, GPU utilization, $/1K requests. Databricks Lakehouse Monitoring for feature drift. Sampled online RAG evals. **Canary** (10% traffic) with automatic rollback on SLO breach or eval regression |
| #16, #22 Access, audit, governance | Managed identities + workload identity (no secrets in code); Key Vault; UC grants per env; PII redaction before external model calls; **manual approval step** for prod promotion; model card + audit log of every promotion |
| #2, #3, #17 | Python throughout; production experience and collaboration covered elsewhere (resume, behavioral) |
| #20 Distributed training / CUDA / RAPIDS | Side project 1 |

**Architecture**

```
                            GitHub (code · prompts/ · retrieval.yaml · evals/ · databricks.yml · infra/)
                                   │ PR: unit + bundle validate + data contracts + tf plan
                                   │ merge: deploy→staging · eval gate · approval · promote→prod
                                   ▼
 ┌──────────────── Databricks (DAB targets: dev / staging / prod, Unity Catalog) ─────────────────┐
 │ ADLS docs + synthetic CRM ─Auto Loader─▶ bronze ─expectations─▶ silver ─▶ gold               │
 │                                                     │            │  chunks+embeddings ─▶ idx_v{n} (AI Search / Vector Search)
 │                                                     │            └─ triples ───────────▶ Neo4j graph build
 │                                     Feature Engineering table ─▶ train (MLflow) ─┐        │
 │                     LoRA fine-tune (GPU job, Delta time-travel dataset) ─────────┤        │
 │                                  eval job: model metrics · recall@k · faithfulness · safety│
 │                                  ── pass ──▶ UC registry alias @challenger → @champion     │
 └───────────────────────────────────────────────────────────────────────────────────────────┘
                                   │ (artifact pulled by version)
                                   ▼
 ┌──────────────────────────── AKS (Terraform-provisioned) ──────────────────────────────────┐
 │ ingress ─▶ rag-api (FastAPI, Entra JWT, SSE) ──▶ retriever: AI Search ⊕ Neo4j            │
 │              │  canary 10% ⇄ stable 90% (rollback on SLO / online-eval regression)       │
 │              ├──▶ vLLM (LoRA model) on GPU pool · KEDA scale-to-zero                     │
 │              └──▶ Azure AI Foundry deployment (frontier model, fallback)                 │
 └───────────────────────────────────────────────────────────────────────────────────────────┘
   OTel → App Insights / Grafana: p95, TTFT, tok/s, GPU util, $/1K req · Lakehouse Monitoring drift
   Key Vault · managed identities · UC grants · promotion audit log · response headers carry all versions
```

**Tech choices**

| Choice | Why (tied to posting) |
|--------|----------------------|
| Databricks Asset Bundles (start from **MLOps Stacks** template) | "deployment automation using Databricks Asset Bundles"; Workflows, Delta, Auto Loader, Feature Engineering all named |
| MLflow + Unity Catalog model registry (aliases) | "model and artifact versioning, experiment tracking, deployment traceability" |
| Prompts/retrieval config/eval sets as files in git + registered artifacts | "CI/CD … prompt templates, retrieval and context configurations, evaluation datasets" |
| Azure AI Search (or Databricks Vector Search) with versioned indexes | RAG "indexing, retrieval"; blue/green index promotion |
| Neo4j (Helm on AKS or AuraDB) | "integrating and operating graph databases" (Neo4j named in the sibling posting) |
| FastAPI + Docker on AKS; KEDA | "Python and FastAPI", "Docker, and Kubernetes", "AKS", "scale … to workload requirements" |
| vLLM on a GPU node pool | "vLLM and other GPU-based model-serving tools"; "GPU-backed workloads" |
| Azure AI Foundry deployment | "Azure Foundry", named explicitly |
| Terraform (have a Bicep comparison ready) | "infrastructure as code … repeatable, and auditable" |
| GitHub Actions (mirror one workflow in Azure DevOps) | CI/CD; covers either Fisher CI choice |
| OpenTelemetry + App Insights; Lakehouse Monitoring | "monitor … latency, throughput, availability, cost efficiency"; "model quality" |
| RAGAS-style metrics + LLM judge + golden set | "evaluation of retrieval and response quality"; "AI safety" gates |

**Repo structure**

```
ledgerops/
├── databricks.yml              # DAB: bundle, targets dev/staging/prod, jobs, permissions
├── resources/                  # job + pipeline YAML (ingest, features, train, finetune, eval, index, graph)
├── src/
│   ├── ingest/                 # Auto Loader, expectations, medallion transforms
│   ├── features/               # Feature Engineering tables
│   ├── training/               # tabular model + LoRA fine-tune (MLflow-logged)
│   ├── rag/                    # chunking, embedding, index build/swap, graph triples → Neo4j
│   └── evals/                  # model, retrieval, response, safety evaluators + thresholds
├── prompts/                    # versioned prompt templates
├── retrieval.yaml              # chunker, embed model, top-k, reranker, graph hops
├── eval_data/                  # golden Q&A, safety/red-team set, versioned
├── services/
│   ├── rag-api/                # FastAPI, retriever, routing, version headers
│   └── vllm/                   # serving config, LoRA adapter loading
├── deploy/helm/                # rag-api, vllm, neo4j, KEDA ScaledObjects, canary
├── infra/terraform/            # envs/{dev,staging,prod}, modules/{aks,gpu-pool,search,kv,dbx}
├── observability/              # OTel collector, dashboards, alerts
├── loadtest/                   # locust/k6 scripts + results
├── .github/workflows/          # pr.yml, deploy.yml, promote.yml (approval)
└── docs/                       # architecture, runbooks, model card, ADRs
```

**Milestones**

| # | Milestone | Deliverable | Est. |
|---|-----------|-------------|------|
| M1 | Bundle + pipelines | DAB with dev/staging targets; Auto Loader → medallion with expectations; tabular model trained, logged to MLflow, registered in UC (Databricks Free Edition or trial workspace) | 4 evenings |
| M2 | RAG ops + gates | Chunk/embed/index job writing versioned indexes; golden set; eval job (recall@k, faithfulness, safety); index alias swap only on pass | 4 evenings |
| M3 | Serving + CI/CD | FastAPI rag-api in Docker; GitHub Actions: PR checks → deploy staging → eval gate → manual approval → prod; version headers on responses; demo a **blocked bad prompt change** | 4 evenings |
| M4 | AKS + IaC + monitoring | Terraform for AKS/ACR/Key Vault/Search; Helm deploy; OTel dashboards (p95, error rate, $/1K requests); load-test report | 4 evenings |
| S1 | GPU + vLLM + fine-tune | LoRA fine-tune GPU job with lineage; vLLM on a GPU node pool with KEDA scale-to-zero; TTFT/tokens-per-second benchmark; Foundry fallback routing | stretch |
| S2 | Graph DB ops | Neo4j graph build job, constraints as migrations, backup/restore drill, graph retriever in RAG with an ablation | stretch |
| S3 | Release safety | Canary + automatic rollback on SLO or online-eval regression; drift monitor with alert | stretch |

**Metrics to publish:**
- Regressions caught by gates: e.g. chunk-size change dropped recall@5 from X to Y → blocked; prompt change raised unsafe-response rate → blocked
- Lead time from merge to prod; % of deployments with full lineage (target 100%)
- p50/p95 latency, TTFT, tokens/s at 1/8/32/64 concurrency; vLLM vs. Foundry endpoint
- GPU utilization and cost per 1K requests, with and without scale-to-zero; cold-start time
- Pipeline reliability: job success rate, mean time to recover from an injected failure
- Recall@k / faithfulness by index version (vector-only vs. hybrid vs. +graph, if S2)

**Design decisions to be ready to defend**
1. **Prompts, retrieval config, and eval data as first-class versioned artifacts** on the same promotion path as models. Alternative: a prompt-management SaaS or editing prompts in a UI. Tradeoff: slower iteration for non-engineers, in exchange for reproducibility and audit in a regulated firm.
2. **Deploy code, not models, across environments** (the Databricks MLOps Stacks recommendation): retrain in each environment from the same bundle, versus promoting a trained artifact across workspaces. Discuss when each fits (data access per environment, cost, reproducibility).
3. **Versioned indexes with alias swap** instead of in-place re-indexing. You get instant rollback and A/B on retrieval, at double the storage during the transition.
4. **vLLM on AKS vs. managed Foundry endpoints.** Cost at steady load, latency control, data residency, and fine-tuned-model support, versus ops burden and GPU capacity risk. Show the break-even point from your benchmark.
5. **Eval gate design.** Threshold choice, judge-model variance, golden-set drift. Use hard gates (safety) and soft gates (quality deltas need human approval) and say why.

### 4.2 Side projects

- **GPU training & RAPIDS bench** (weekend), covering #20: (a) the same LoRA fine-tune on 1 vs. 2+ GPUs with PyTorch DDP/FSDP (a Databricks GPU cluster or rented GPUs), reporting throughput, memory, and scaling efficiency; (b) a feature pipeline in pandas vs. **cuDF** (RAPIDS) on 50M+ synthetic rows. Deliverable: a benchmark table + short write-up on GPU optimization (mixed precision, batch size, gradient checkpointing).
- **Graph DB on Kubernetes runbook** (weekend), covering #10, if S2 is skipped: Neo4j on AKS/kind via Helm, with constraints as migrations, backup to blob storage, timed restore drill, query-latency metrics, and a written failure runbook.

### 4.3 Presenting it

- README outline: problem (GenAI changes come from prompts, data, and indexes, not just code) → demo GIF → architecture → **"the gate caught it" examples** → serving benchmarks + cost → traceability walkthrough → design decisions (ADRs) → what's next
- Demo: a 3-minute video. Open a PR that changes `retrieval.yaml` chunk size → CI deploys to staging → eval gate fails with a recall drop → revert → passes → approval → prod. Then curl the API and show the version headers, the trace, and the Grafana cost panel.
- Draft resume bullets:
  - Built an Azure + Databricks MLOps platform (Asset Bundles, MLflow/Unity Catalog, Terraform, AKS) that versions code, models, prompts, retrieval configs, and eval datasets through one gated CI/CD path, **catching [N] quality regressions before production** with 100% deployment traceability.
  - Operationalized a RAG service with versioned vector + graph (Neo4j) indexes and blue/green promotion on recall and faithfulness gates, improving **recall@5 from [X] to [Y]**.
  - Served a LoRA-fine-tuned model with vLLM on a scale-to-zero AKS GPU pool, achieving **p95 [A] ms at [B] RPS** and cutting cost per 1K requests by **[C]%** compared with an always-on managed endpoint.

## 5. Study plan

Evenings and weekends alongside full-time work, about 4 weeks. **Submit the application before starting (the listing expires 2026-11-28).**

| Week | Focus (gap) | Resources | Output / checkpoint |
|------|-------------|-----------|---------------------|
| 1 | Databricks MLOps (#4, #5, #14) | Databricks docs: Asset Bundles, MLOps Stacks, Auto Loader, Delta Live Tables / expectations, Feature Engineering in Unity Catalog, MLflow Model Registry in UC; Databricks Free Edition for hands-on | M1 |
| 2 | RAG ops + evals (#7, #8) | Azure AI Search docs (indexes, aliases, hybrid + semantic ranker) or Databricks Vector Search docs; RAGAS docs; Databricks / MLflow LLM evaluation docs; Chip Huyen, *AI Engineering* (evaluation + RAG chapters) | M2 + golden set |
| 3 | CI/CD + IaC + AKS (#6, #9, #13, #16) | Terraform AzureRM + Databricks provider docs; AKS docs (GPU node pools, workload identity, KEDA add-on); GitHub Actions OIDC to Azure docs; Azure AI Foundry deployment docs | M3 + M4 |
| 4 | Serving + monitoring + GPU (#12, #15, #19, #20) | vLLM docs (OpenAI-compatible server, LoRA adapters, quantization); OpenTelemetry Python + GenAI semantic conventions; Lakehouse Monitoring docs; PyTorch DDP/FSDP tutorials; RAPIDS cuDF docs; Chip Huyen, *Designing Machine Learning Systems* (deployment, monitoring chapters) | S1 + side project |
| — | Graph DB ops (#10) | Neo4j Operations Manual (backup/restore, Kubernetes Helm charts); Neo4j GraphAcademy (free courses) | S2 or side project 2 |

## 6. Interview prep

### Likely rounds
Recruiter screen → technical phone screen (background, Azure/Databricks depth) → coding (Python + SQL) → team lead / AI Team Leader interview → technical rounds (MLOps system design, project deep dive, possibly Databricks/K8s specifics) → in-person loop in Plano.

### Technical questions (derived from responsibilities)
- **Databricks / pipelines**
  - Q: Walk me through taking a data scientist's notebook to a scheduled, tested, multi-environment production job.
  - What a strong answer covers: refactor into modules + tests; DAB with targets; Workflows job; parameterization per environment; service principals; expectations for data quality; CI deploy via `databricks bundle deploy`; promotion and rollback.
  - Q: Auto Loader vs. a scheduled batch read: when and why? How do you handle schema evolution?
  - What a strong answer covers: incremental file discovery (notification vs. directory listing), checkpoints, `cloudFiles.schemaEvolutionMode`, rescued data column, exactly-once into Delta.
- **CI/CD for GenAI artifacts**
  - Q: An analyst edits a prompt template. How does that reach production safely?
  - What a strong answer covers: prompt in git/registry with a version; PR triggers an offline eval on the golden + safety sets; thresholds; staging; approval; canary; version logged per request; rollback by alias.
- **RAG operations**
  - Q: You want to change the embedding model. What's your rollout plan?
  - What a strong answer covers: full re-embed into a new index version; dual-run eval; cost and time to re-index; alias swap; keep the old index for rollback; query-time and index-time embeddings must match; monitor online metrics.
  - Q: Retrieval quality degraded in production but nothing was deployed. Why?
  - What a strong answer covers: corpus drift (new document types), ingestion/parsing failures, stale index, chunking edge cases, query-distribution shift; detection via online evals, coverage metrics, and ingestion data-quality checks.
- **Serving / GPU**
  - Q: Size and scale a vLLM deployment for 50 concurrent advisors with a p95 TTFT under 1 second.
  - What a strong answer covers: model size vs. GPU memory (weights + KV cache), quantization, continuous batching, `max_num_seqs`, tensor parallelism, autoscaling signal (queue depth or tokens, not CPU), cold-start mitigation, Foundry fallback.
  - Q: When would you fine-tune instead of improving RAG or prompts, and how do you operationalize it?
  - What a strong answer covers: format/style/classification tasks vs. knowledge tasks; LoRA; dataset versioning; eval vs. baseline; registry; adapter serving in vLLM.
- **IaC / security / governance**
  - Q: How do you make environments "consistent, repeatable, and auditable"?
  - What a strong answer covers: Terraform modules + per-env state; plan on PR; policy-as-code (Azure Policy); no click-ops; managed identities; Key Vault; drift detection; audit logs.
- **Graph DB**
  - Q: You operate Neo4j for a knowledge-graph retriever. What can go wrong and how do you run it?
  - What a strong answer covers: idempotent loads (MERGE + constraints), schema migrations, backup/restore, memory and page-cache sizing, query plans (PROFILE), supernodes, keeping the graph in sync with source data.
- **Coding warm-ups:** Python data transforms (dedupe, windowing), an async FastAPI endpoint with retries/timeouts to a downstream model, SQL window functions, a chunker with overlap and token limits, and a simple eval metric (recall@k / MRR).

### System design prompts
- **"Design Fisher's ML/GenAI platform from experiment to production on Azure + Databricks."** Key points: workspaces per environment + Unity Catalog; DAB/MLOps Stacks; feature store; registry; serving split (Foundry vs. AKS/vLLM); CI/CD with multi-artifact gates; monitoring and cost; governance and approvals; multi-region for international growth.
- **"Design the RAG ingestion and serving system for advisor document Q&A over millions of documents with entitlements."** Key points: incremental ingestion; parsing failures; chunking strategy; metadata + entitlement filters at retrieval; hybrid + graph retrieval; index versioning; caching; latency budget; evals; PII.
- **"GPU costs doubled last month. Investigate and fix."** Key points: utilization metrics, idle nodes, scale-to-zero, right-sizing, quantization, batching, routing cheap traffic to smaller models, reserved capacity, chargeback/tagging.

### Behavioral (mapped to posting's values/responsibilities)
| Theme from posting | Question | Story to prepare (STAR) |
|--------------------|----------|-------------------------|
| "Experimentation into reliable … production" | Tell me about productionizing a model someone else built. | What broke going from notebook to service, and what you standardized |
| Quality gates / deployment readiness | A time you blocked a release on quality or safety. | The evidence, the pushback, the outcome |
| Monitoring / reliability | An ML production incident you handled. | Detection, mitigation, root cause, prevention |
| Cost efficiency | When did you materially cut infra or GPU cost? | Measurement → change → savings |
| Partner with security/governance | Working with security or compliance on an ML system. | The controls you added without blocking delivery |
| Collaboration with AI lead / ML engineers | Disagreeing with a researcher on approach. | How you resolved it with data |

### Questions to ask them
- What's in production today, and what's the first system this hire would productionize?
- CI system, IaC tool, and graph DB in use (or still undecided)?
- How is MLOps split with the ML Engineer and platform/infrastructure teams?
- What does model governance look like here: approvals, model inventory, audit?
- What are the latency and cost targets for GenAI serving? Foundry vs. self-hosted today?
- How does international growth affect data residency and the platform?

## 7. Resume & application tailoring

- **Keywords to mirror (from posting):** MLOps, generative AI, production, Azure, Databricks, Delta Lake, Auto Loader, Workflows, Feature Engineering, Databricks Asset Bundles, ingestion, validation, feature engineering, training, fine-tuning, evaluation, deployment, CI/CD, prompt templates, retrieval and context configurations, evaluation datasets, RAG, context engineering, chunking, embeddings, indexing, retrieval quality, Python, FastAPI, microservices, model serving, Docker, Kubernetes, Azure Kubernetes Service (AKS), Azure AI Foundry, GPU, vLLM, CUDA, RAPIDS, distributed training, infrastructure as code, automated testing, quality gates, AI safety, versioning, experiment tracking, traceability, monitoring, latency, throughput, availability, cost efficiency, graph databases, knowledge graphs, access controls, auditability.
- **Bullets to rewrite / emphasize:** Lead with production ML/GenAI you **operated** (traffic, SLOs, incidents, cost). Name Databricks components explicitly (DABs especially). Quantify gates and regressions caught, deployment frequency, latency, and GPU cost savings. Make 10+ years and 5+ years of ML clearly visible in the timeline.
- **Cover note angle:** "I take ML and GenAI from notebook to governed production. Everything that changes model behavior (code, models, prompts, retrieval configs, eval data) is versioned and shipped through one gated pipeline on Databricks and Azure. LedgerOps (link) is that platform for an advisor-assistant RAG stack, with vLLM serving on AKS and full traceability from response to commit."

## 8. Timeline & checklist

- [ ] **Apply today**: the Built In listing expires 2026-11-28. Also find the Fisher careers (iCIMS) version
- [ ] Add `profile.md` and fill in "Your level / Gap" in §2
- [ ] If also applying for the AI Engineer role, coordinate: one recruiter conversation, and position LedgerGraph (app) + LedgerOps (platform) as one portfolio
- [ ] Project M1–M2 done and pushed (weeks 1–2)
- [ ] M3–M4: CI/CD gates + AKS/Terraform + dashboards; README with "gate caught it" demo (weeks 3–4)
- [ ] Side project: GPU training & RAPIDS bench
- [ ] Resume tailored with keywords + measured bullets
- [ ] Referral outreach (Fisher Technology Innovation / AI team in Plano)
- [ ] Mock interviews: coding (Python + SQL) ×1, MLOps system design ×2, behavioral ×1
