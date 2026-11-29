# Lead Software Engineer - AI/ML - AI Agent Platform — JPMorganChase

> Source: https://builtin.com/job/lead-software-engineer-ai-ml-ai-agent-platform/12377486 · Captured: 2026-11-27 · Location: Hybrid, at Jersey City NJ, New York NY, Palo Alto CA, **Plano TX**, or Seattle WA · Level: Lead Software Engineer (JPMC's level above SWE III; Built In: "Senior level") · Comp: not listed on the page (ask; JPMC usually publishes ranges for NY/CA postings on its own careers site) · Posted 2026-11-20, listing valid through 2026-12-20

> PERM ad check: **Not PERM**. No PERM signals: the posting has a team (Enterprise Technology, AI and Machine Learning & Data Platforms), a selling pitch, a preferred-qualifications section, an ATS application, five locations, and no dollar-exact salary.

## 1. Role snapshot

- **What the team does:** It builds JPMC's **enterprise AI Agent Platform**: "the SDK, orchestration frameworks, and reusable components that power agentic AI experiences across the organization." This fits JPMC's public direction. **LLM Suite** (the firm's internal GenAI platform, model-agnostic across OpenAI and Anthropic, used by 200K+ employees) is moving into agentic AI, and the Global CIO has said JPMC will "start with one core agent-building platform" with controls applied at scale. This role is plausibly a lead on that core platform's **SDK layer**. The link is inferred, not confirmed.
- **What this hire will actually do day to day:**
  - Design and ship the **Python agent SDK** that other JPMC engineering teams build on: orchestration, tool/function calling, RAG, model-serving integration.
  - Own three **agent modalities**: **voice** (STT, TTS, streaming, turn-taking), **document extraction** (OCR, layout, field and table extraction), and **agentic memory** (short- and long-term, cross-session).
  - **Hill-climb** hard capabilities (**NL2SQL**, RAG, extraction, voice, tool use): build eval datasets and benchmarks, then iterate on prompts, retrieval, and orchestration with measured gains.
  - Build eval harnesses, regression suites, tracing, and latency/cost telemetry. Implement guardrails, prompt-injection defenses, access controls, and audit-ready operations with security and risk partners.
  - Set engineering standards (design, code review, mentoring) and enablement (SDK reference docs, reference implementations).
- **What they're really hiring for:** (1) **An SDK/platform builder** who designs reusable, well-documented libraries that many teams consume. API design, versioning, and developer experience matter as much as AI knowledge. (2) **An eval-driven capability improver** who can take NL2SQL or RAG accuracy from X to Y with rigorous benchmarks.
- **Red flags / open questions:**
  - Five locations: ask which one the team's core sits in. Plano exists, but leads often cluster in NYC or Palo Alto.
  - The scope is very broad (SDK + three modalities + hill-climbing + safety). Ask which area this lead owns first and how big the team is.
  - "About the Team" mentions Corporate Functions (finance, risk, HR, marketing). Ask whether the first internal customers are corporate functions or lines of business.
  - Ask about the relationship to LLM Suite and to the model-serving platform: who owns model hosting, gateways, and safety classifiers?
  - Comp isn't on this page. JPMC Lead SWE comp varies a lot by location. Get the range early.

## 2. Requirements matrix

_No `profile.md` / `resume.md` was found, so "Your level" and "Gap" are left for you to fill in. Add a `profile.md` at the repo root and re-run to get a tailored analysis._

| # | Requirement | Type | Priority | Your level (fill in) | Gap | Proof to show |
|---|-------------|------|----------|------------|-----|---------------|
| 1 | Formal training in applied AI/ML + 5+ yrs applied experience | credential | Must | | | Resume; ML coursework, certification, or equivalent |
| 2 | **Advanced Python** + SWE fundamentals (testing, design patterns, VCS, code review) | hard | Must (core) | | | A typed, tested, packaged Python library with CI and a clean public API |
| 3 | Built, evaluated, deployed ML/LLM systems to production, **ideally reusable libraries/SDKs/platform services** | system | Must (core) | | | An SDK or platform other teams consumed: adoption numbers, versioning story |
| 4 | **Prompt engineering + RAG**, with eval methods and benchmarks to **systematically improve NL2SQL and RAG** | hard | Must (core) | | | A hill-climb log: baseline → experiments → measured accuracy gains |
| 5 | Reliable services: incident readiness, performance tuning, operational stability for data-intensive systems | system | Must | | | SLOs, on-call, a latency or throughput tuning story |
| 6 | Lead technical decisions through ambiguity (speed vs. risk vs. maintainability) | soft | Must | | | An ADR / decision you drove under uncertainty |
| 7 | Explain trade-offs to technical and non-technical stakeholders | soft | Must | | | Design review or exec-briefing story |
| 8 | Agent orchestration + tool/function calling (LangGraph, LlamaIndex, Google ADK, custom) | hard | Must (resp.) / Strong (pref.) | | | SDK orchestration layer with checkpointing, tool registry, structured outputs |
| 9 | Eval, testing, observability: offline harnesses, regression suites, tracing, latency/cost telemetry | system | Must (resp.) | | | Eval harness gating CI; OTel traces with token/cost/latency |
| 10 | Safety and governance: guardrails, content filtering, prompt-injection defenses, access controls, audit | system | Must (resp.) | | | Guardrail middleware; injection test suite; per-tool authZ; audit log |
| 11 | Roadmap and success metrics with PMs (accuracy, adoption, task completion) | soft | Must (resp.) | | | A metrics framework you defined for a platform |
| 12 | Cross-functional alignment: engineering, data, security, risk | soft | Must (resp.) | | | Shipping something through model-risk / security review |
| 13 | Docs, SDK references, reference implementations, enablement | soft | Must (resp.) | | | mkdocs site with API reference + tutorials + example apps |
| 14 | **Voice agents**: STT, TTS, streaming audio, turn-taking | hard | Strong (resp. + pref.) | | | Streaming voice agent with VAD, barge-in, measured end-of-turn → first-audio latency |
| 15 | **Document extraction / IDP**: OCR, layout parsing, field and table extraction | hard | Strong (resp. + pref.) | | | Extraction pipeline with field-level F1 on a labeled set |
| 16 | **Agentic memory**: short/long-term, persistence, cross-session retrieval | hard | Strong (resp. + pref.) | | | Memory module with write policy, retrieval, decay; evaluated on a memory benchmark |
| 17 | Vector DBs, embedding pipelines, graph-based memory | hard | Strong | | | pgvector/hybrid retrieval; optional graph memory |
| 18 | CI/CD + Docker/Kubernetes | hard | Strong | | | Containerized reference service + CI |
| 19 | AWS / Databricks or comparable ML platforms | hard | Nice/Strong | | | Deploy a reference app on AWS; know Bedrock/SageMaker basics |
| 20* | SDK design: semver, deprecation policy, backward compatibility, extension points/plugins, typed APIs | system | Must (inferred: "SDK consumed by many teams") | | | Public API surface review, changelog, compatibility tests |
| 21* | Model-agnostic provider abstraction (OpenAI/Anthropic via internal gateway) | hard | Strong (inferred: LLM Suite is multi-model) | | | Provider interface + contract tests across ≥2 providers |
| 22* | NL2SQL specifics: schema linking, few-shot retrieval, self-correction, execution-based eval, read-only SQL safety | domain | Must (inferred) | | | BIRD/Spider-style execution-accuracy results; SQL AST allow-listing |
| 23* | Data entitlements in retrieval and SQL (row/column-level access) in a bank | domain | Must (inferred) | | | Permission-aware retrieval + SQL policies tested |
| 24* | Model risk management expectations (SR 11-7-style documentation, monitoring) | domain | Strong (inferred) | | | Model card / eval report written for a risk reviewer |

_Inferred (not stated) requirements are marked with *._

## 3. Company & team research

- **Product / tech context:** **LLM Suite** is JPMC's internal GenAI platform, launched in 2024. It provides secure access to multiple LLMs (OpenAI and Anthropic models reported) and is used by 200K–230K+ employees. It won an American Banker innovation award. JPMC leadership has described the next phase as **agentic AI that executes multi-step tasks**, starting with "one core agent-building platform" with centralized controls. Reporting also says engineers can call model functions from their own programs through LLM Suite, which is the closest public hint of an SDK surface. No public name or docs exist for the agent SDK. Technology context: 50,000+ technologists and a technology budget reported in the $12B+ range.
- **Stack evidence:** This posting: Python; LangGraph / LlamaIndex / Google ADK "or custom orchestration"; vector DBs, embeddings, graph memory; Docker/Kubernetes; CI/CD; AWS, Databricks. The emphasis on **"custom orchestration"** and owning an SDK suggests JPMC wraps or replaces open-source frameworks behind its own APIs, so be ready to argue build vs. wrap.
- **Interview process (reported):** From candidate reports (anecdotal, 2017–2026): an online screen (HackerRank or HireVue) and/or recruiter call → technical rounds, which for leads have included a panel of 3 lead engineers with LeetCode easy/medium questions plus a domain topic → system design (reported at some lead loops, not all) → a "Power Day" / final with team members and the hiring manager. Expect **Python coding (easy/medium), LLM/agent system design, an eval-methodology deep dive, and behavioral rounds** (JPMC values leadership, risk awareness, collaboration).
- **Recent news worth mentioning:** The LLM Suite rollout and award. The agentic-AI push, including reports of operations headcount reductions as agents are deployed. Public statements by JPMC technology leadership on AI security.
- Sources: [JPMC: LLM Suite award](https://www.jpmorganchase.com/about/technology/news/llmsuite-ab-award) · [Fortune: LLM Suite](https://fortune.com/2024/07/26/jpmorgan-chatbot-llm-suite-chatgpt-ai-machine-learning-wall-street-banking-finance/) · [NBC News](https://www.nbcnews.com/business/business-news/jpmorgan-chase-giving-employees-ai-assistant-powered-chatgpt-maker-ope-rcna166045) · [Bernard Marr: JPMC AI strategy](https://bernardmarr.com/how-jpmorgan-chase-is-building-the-ai-powered-bank-of-the-future/) · [AI News: JPMC AI strategy 2025](https://www.artificialintelligence-news.com/news/jpmorgan-chase-ai-strategy-2025/) · [CIO Dive: JPMC & Goldman on AI security](https://www.ciodive.com/news/jpmorgan-chase-goldman-sachs-AI-security/833764/) · [Interview Query: JPMC SWE guide](https://www.interviewquery.com/interview-guides/jp-morgan-chase-software-engineer) · Glassdoor JPMC interview reviews ([1](https://www.glassdoor.com/Interview/JPMorganChase-Interview-E5224839-RVW101902616.htm), [2](https://www.glassdoor.com/Interview/JPMorganChase-Interview-E5224839-RVW79381270.htm)) · related guides in this repo: [AT&T Principal AI Agent Engineer](../att-principal-ai-agent-engineer/guide.md), [HPE Agentic AI](../hpe-principal-agentic-ai-offensive-security-engineer/guide.md)

## 4. Proposed project

### 4.1 Flagship: **Keel**, a model-agnostic Python agent SDK with eval-driven hill-climbing for NL2SQL and RAG

**Pitch:** A small version of JPMC's AI Agent Platform SDK. Keel is a **pip-installable, typed Python SDK** that gives teams composable building blocks: orchestration, a tool registry with function calling, a RAG pipeline, agentic memory, document extraction, provider-agnostic model clients, guardrails, tracing, and an **eval harness as a first-class SDK feature**. Two **reference agents** are built on it over a synthetic retail-banking dataset: a **banking-ops analyst** (NL2SQL over transactions and accounts + RAG over policy docs) and a **document intake agent** (bank statements, loan forms → structured fields). The centerpiece is a published **hill-climb log**: NL2SQL execution accuracy from baseline X% → Y% and RAG faithfulness from A → B, with every experiment reproducible from a CLI. Headline claims: **+N points NL2SQL execution accuracy, a new agent in under 50 lines of code, 100% of write/DDL SQL blocked, p95 latency and $ per task tracked per release.**

**Requirement coverage**

| Requirement | Where the project proves it |
|-------------|-----------------------------|
| #2, #3, #20 Python SDK quality, reusable library | `keel/` package: typed public API (Pydantic models, Protocols), plugin entry points for providers/tools/vector stores, semver + CHANGELOG + deprecation decorator, API-compatibility tests, 90%+ unit coverage, `uv`/`hatch` build, published to TestPyPI |
| #8 Orchestration + tool calling | `keel.agents`: graph/state-machine runner (native, or a LangGraph adapter behind Keel's own interface) with checkpointing and human-in-the-loop interrupts. `keel.tools`: decorator-based registry generating JSON schemas, argument validation, retries, per-tool permissions |
| #21 Model-agnostic serving integration | `keel.models`: `ChatModel` protocol with OpenAI, Anthropic, and an OpenAI-compatible local (vLLM/Ollama) adapter; structured-output normalization; fallback and timeouts; contract tests run against every provider |
| #4, #22 NL2SQL + RAG hill-climbing | `keel.capabilities.nl2sql`: schema linking (embedding + keyword over table/column descriptions), few-shot example retrieval, generation, **execution-guided self-correction**, candidate voting. Evaluated on a **BIRD dev subset** + a custom banking set (~150 questions with gold SQL). `keel.capabilities.rag`: hybrid BM25+vector, re-ranker, citation-enforced answers, evaluated with recall@k and faithfulness. **`HILLCLIMB.md`** logs each experiment: hypothesis → change → metrics → keep/revert |
| #9 Eval, regression, observability | `keel.eval`: dataset versioning, runners (execution accuracy, exact match, recall@k, faithfulness via LLM judge with human spot checks, task completion), `keel eval run --suite nl2sql` CLI, a **CI regression gate** (fail if accuracy drops more than 1 point). `keel.tracing`: OpenTelemetry GenAI spans (model, tokens, cost, latency, tool calls) → Jaeger/Phoenix locally |
| #10, #23 Safety & governance | `keel.guardrails` middleware: input/output filters, prompt-injection heuristics + classifier hook, PII redaction. NL2SQL safety via a **sqlglot AST allow-list** (SELECT only, permitted tables/columns per caller role, LIMIT injection, timeout). Retrieval entitlement filters. An audit log of every tool call |
| #16, #17 Agentic memory, vector/graph | `keel.memory`: short-term (windowed + summarization) and long-term (episodic + semantic facts in pgvector, with optional graph memory), explicit write policy (what gets remembered, TTL/decay, user-scoped isolation), retrieval into context with a token budget. Evaluated on a LongMemEval subset or a custom cross-session QA set |
| #15 Document extraction | `keel.capabilities.extract`: layout-aware parsing (Docling or similar) + OCR fallback (Tesseract/PaddleOCR) → schema-driven field and table extraction with an LLM + validators (totals reconcile, dates parse). Field-level F1 on ~50 synthetic statements/forms with ground truth |
| #5, #18, #19 Reliable services, CI/CD, containers, cloud | Reference agents served via FastAPI in Docker, with Helm for kind/EKS; load test (Locust) with p95 latency and concurrency limits; runbook + SLOs in `docs/ops/`; GitHub Actions: lint, type-check (mypy/pyright), tests, eval gate, build, publish |
| #13 Docs & enablement | mkdocs-material site: quickstart ("first agent in 10 minutes"), concepts, API reference (mkdocstrings), cookbook, migration guide between SDK versions |
| #11 Success metrics | `docs/metrics.md`: capability accuracy, task completion, p95 latency, $/task, SDK adoption proxies (time-to-first-agent, lines of code for the reference agent) |
| #14 Voice | Side project 1 (plugs into Keel as `keel.voice`) |
| #1, #6, #7, #12, #24 | Covered elsewhere: resume, behavioral stories, ADRs; a model-card-style eval report in `docs/` for #24 |

**Architecture**

```
                     ┌──────────────────────────── keel (Python SDK) ────────────────────────────┐
  app team code ───▶ │ Agent / Graph runner  (checkpoints · HITL interrupts · retries)            │
  (≈50 LOC agent)    │   │                                                                       │
                     │   ├── tools: @tool registry → JSON schema · validation · per-tool authZ   │
                     │   ├── capabilities:                                                       │
                     │   │     nl2sql: schema-link → few-shot retrieve → generate → sqlglot      │
                     │   │             safety → execute → self-correct → vote                    │
                     │   │     rag: hybrid BM25+vector → rerank → cited answer                    │
                     │   │     extract: layout parse/OCR → schema extraction → validators        │
                     │   ├── memory: short-term window+summary · long-term episodic/semantic     │
                     │   │           (pgvector, optional graph) · write policy · token budget    │
                     │   ├── models: ChatModel protocol → OpenAI | Anthropic | vLLM/Ollama       │
                     │   ├── guardrails: injection · PII · content filter · audit log            │
                     │   ├── tracing: OTel GenAI spans (tokens, $, latency, tool calls)          │
                     │   └── eval: datasets · runners · metrics · `keel eval` CLI · CI gate      │
                     └───────────────────────────────────────────────────────────────────────────┘
                                │                         │                         │
            reference agents:  banking-ops analyst   document intake agent   (voice front end: side proj.)
                                │                         │
          Postgres (synthetic accounts/txns, read-only role) · pgvector (policy docs, memory) · object store (docs)
          FastAPI + Docker + Helm (kind/EKS) · Jaeger/Phoenix · GitHub Actions (tests + eval gate + publish)
```

**Tech choices**

| Choice | Why (tied to posting) |
|--------|----------------------|
| Python 3.12, Pydantic v2, Protocol-based interfaces, entry-point plugins | "Advanced proficiency in Python … design patterns"; an SDK consumed by many teams |
| Own orchestration core + LangGraph adapter | "LangGraph, LlamaIndex, Google ADK, or custom orchestration". Shows you can do both and argue the trade-off |
| Provider-agnostic `ChatModel` | JPMC's LLM Suite is multi-model (OpenAI + Anthropic) |
| sqlglot (parse, validate, transpile SQL) | NL2SQL safety and dialect handling; deterministic checks around LLM output |
| BIRD dev subset + custom banking gold set | Public, respected NL2SQL benchmark plus domain realism for "hill-climbing" |
| Postgres + pgvector | "vector databases, embedding pipelines"; one store for data, memory, and retrieval |
| Docling (or similar) + Tesseract/PaddleOCR | "OCR, layout parsing, structured field and table extraction" |
| OpenTelemetry GenAI conventions + Phoenix/Jaeger | "tracing, latency and cost telemetry" |
| mkdocs-material + mkdocstrings | "SDK references, reference implementations, and enablement content" |
| FastAPI, Docker, Helm, GitHub Actions | "CI/CD … Docker and Kubernetes"; AWS/EKS as stretch |

**Repo structure**

```
keel/
├── src/keel/
│   ├── agents/          # graph runner, state, checkpoints, interrupts, langgraph adapter
│   ├── tools/           # registry, schemas, authz
│   ├── models/          # ChatModel protocol + openai/anthropic/local adapters
│   ├── capabilities/
│   │   ├── nl2sql/      # schema linking, few-shot store, generator, sql_safety, corrector
│   │   ├── rag/         # chunking, hybrid retriever, reranker, cited answerer
│   │   └── extract/     # parsers, OCR, schema extraction, validators
│   ├── memory/          # short_term, long_term, policies, stores
│   ├── guardrails/      # injection, pii, filters, audit
│   ├── tracing/         # otel helpers
│   └── eval/            # datasets, runners, metrics, cli
├── examples/
│   ├── banking_ops_analyst/
│   └── document_intake/
├── evals/               # versioned datasets (BIRD subset, banking gold SQL, RAG QA, extraction labels, memory QA)
├── HILLCLIMB.md         # experiment log with metrics per change
├── tests/               # unit, contract (providers), api-compat, safety
├── deploy/              # Dockerfiles, helm, docker-compose (postgres, jaeger/phoenix)
├── docs/                # mkdocs: quickstart, concepts, API ref, cookbook, ADRs, metrics, ops runbook, eval report
└── .github/workflows/   # ci.yml (lint/type/test/eval-gate), release.yml
```

**Milestones**

| # | Milestone | Deliverable | Est. |
|---|-----------|-------------|------|
| M1 | SDK core | `ChatModel` (2 providers), tool registry, agent runner with checkpointing, OTel tracing, typed API, tests + CI, mkdocs quickstart | 4 evenings |
| M2 | NL2SQL + eval harness | Synthetic banking DB; BIRD dev subset loader; baseline NL2SQL; execution-accuracy runner; sqlglot safety; `keel eval` CLI; **baseline number recorded** | 4 evenings |
| M3 | Hill-climb + RAG | 4–6 logged NL2SQL experiments (schema linking, few-shot retrieval, self-correction, voting); RAG over policy docs with recall@k + faithfulness; CI regression gate; `HILLCLIMB.md` | 4 evenings |
| M4 | Guardrails + reference agent + service | Injection/PII middleware, entitlement filters, audit log; banking-ops analyst agent in under 50 lines of code; FastAPI + Docker; load test; runbook | 3 evenings |
| S1 | Memory | Short- and long-term memory module with write policy; cross-session eval | stretch |
| S2 | Document extraction | Extraction capability + document intake agent; field-level F1 on a labeled set | stretch |
| S3 | Release engineering | v0.1 → v0.2 with a deliberate breaking change handled via deprecation + migration guide; API-compat test; TestPyPI publish; Helm on kind/EKS | stretch |

**Metrics to publish:**
- NL2SQL execution accuracy (BIRD subset + banking set): baseline → each experiment → final, with cost/latency per query
- RAG: recall@5, faithfulness, answer correctness; before/after re-ranking and hybrid retrieval
- Extraction field-level F1 (S2); memory cross-session QA accuracy (S1)
- Safety: % of write/DDL/out-of-entitlement SQL blocked (target 100%); injection test-suite block rate
- p50/p95 latency and $ per task for reference agents; throughput under load
- SDK DX: lines of code for the reference agent, time-to-first-agent from the quickstart, test coverage, API-compat checks

**Design decisions to be ready to defend**
1. **Own SDK interfaces over a raw framework.** Keel wraps or optionally uses LangGraph behind stable Keel APIs so app teams aren't exposed to upstream churn. Trade-off: maintenance and feature lag vs. stability, governance hooks, and freedom to swap. Show where you'd *not* wrap.
2. **Evals as an SDK feature, not a separate tool.** Every capability ships with datasets and runners so consuming teams can hill-climb their own variants. Discuss dataset governance, judge reliability, and preventing overfitting to the benchmark (held-out sets, fresh samples from production).
3. **Deterministic guards around probabilistic components.** SQL AST allow-listing and entitlements outside the LLM, validators on extraction, schema-validated tool args. "The model proposes, code verifies."
4. **NL2SQL strategy choices.** Schema linking vs. full schema in context (token cost, accuracy on wide schemas), few-shot retrieval, self-correction loop cost, candidate voting. Show the per-change accuracy and cost from `HILLCLIMB.md`.
5. **Memory write policy.** What is stored, who can read it, how it decays, how you prevent memory poisoning or cross-user leakage, and how memory is evaluated. Critical in a bank.

### 4.2 Side projects

- **Keel Voice** (weekend+), covering #14: a streaming voice front end for the banking-ops agent. Microphone → WebSocket → VAD (Silero) → streaming STT (faster-whisper or a hosted streaming API) → Keel agent → streaming TTS (Piper/Kokoro or hosted) → speaker, with **barge-in** (cancel TTS when the user speaks) and endpointing. Consider building on Pipecat or LiveKit Agents and documenting why. Publish **end-of-user-turn → first-audio p50/p95** and interruption-handling behavior. Deliverable: demo video + latency table.
- **NL2SQL hill-climb write-up** (weekend), covering #4 depth: turn `HILLCLIMB.md` into a blog-style post on what moved execution accuracy on wide banking schemas and what didn't, with cost per point gained. It doubles as the main interview story.

### 4.3 Presenting it

- README outline: problem (teams rebuild the same agent plumbing; hard capabilities need measurable improvement) → 50-line agent example → architecture → **hill-climb chart** → safety guarantees → observability screenshot → design decisions (ADRs) → roadmap
- Demo: a 3-minute video. `pip install keel` → quickstart agent → banking-ops question answered via NL2SQL with a citation from policy RAG → trace view → an injected "DROP TABLE" attempt blocked → `keel eval run` showing the regression gate.
- Draft resume bullets:
  - Designed and shipped a model-agnostic Python agent SDK (orchestration, tool calling, RAG, memory, guardrails, tracing, built-in evals) that cut a production agent to **[N] lines of code** and was adopted by **[M] teams**.
  - Hill-climbed NL2SQL execution accuracy from **[X]% to [Y]%** on a banking schema benchmark through schema linking, few-shot retrieval, and execution-guided self-correction, with a CI regression gate preventing backslides.
  - Built safety controls (SQL AST allow-listing, entitlement-aware retrieval, prompt-injection filters, audit logging) that blocked **100%** of write and out-of-scope queries in adversarial tests.

## 5. Study plan

Evenings and weekends alongside full-time work, about 4 weeks.

| Week | Focus (gap) | Resources | Output / checkpoint |
|------|-------------|-----------|---------------------|
| 1 | SDK design + Python depth (#2, #3, #20) | *Fluent Python* (2nd ed.), protocols, typing, descriptors; *Architecture Patterns with Python* (Percival & Gregory); Python Packaging User Guide; semver.org; study the public APIs of the OpenAI/Anthropic Python SDKs and LangGraph for patterns | M1 |
| 2 | NL2SQL + eval methodology (#4, #22) | BIRD benchmark paper + site; Spider 2.0 paper; DIN-SQL and CHESS papers (schema linking, self-correction); sqlglot docs; Hamel Husain's writing on LLM evals; Chip Huyen, *AI Engineering* (evaluation chapters) | M2 baseline |
| 3 | RAG + orchestration + safety (#8, #9, #10) | LangGraph docs (persistence, interrupts); Google ADK docs (for comparison); LlamaIndex docs (retrieval); OWASP Top 10 for LLM Applications; OpenTelemetry GenAI semantic conventions; Anthropic "Building effective agents" | M3 + M4 |
| 4 | Modalities: memory, extraction, voice (#14–17) | LongMemEval paper; MemGPT/Letta paper (hierarchical memory); Docling docs; Tesseract/PaddleOCR docs; Pipecat and LiveKit Agents docs (turn-taking, VAD, interruption) | S1/S2 or Voice side project |
| — | Lead behaviors + JPMC context (#6, #7, #11, #12, #24) | Fed SR 11-7 (model risk management guidance), to speak the risk partners' language; *Staff Engineer* (Will Larson); prepare 6 STAR stories | Story bank |

## 6. Interview prep

### Likely rounds
Recruiter screen → possible HireVue/HackerRank → technical round(s) with lead engineers (Python coding, easy/medium, plus LLM/agent topics) → system design (agent platform/SDK) → eval and ML deep dive on your past work → behavioral/leadership with the hiring manager → final "Power Day" with team members and stakeholders.

### Technical questions (derived from responsibilities)
- **SDK / platform design**
  - Q: Design the public API for an agent SDK used by 100 teams. How do you evolve it without breaking them?
  - What a strong answer covers: small stable core + plugin extension points; typed interfaces; semver; deprecation windows with warnings and codemods; compatibility test suites; telemetry on API usage; reference implementations; office hours and docs.
  - Q: Wrap LangGraph, use it directly, or build custom orchestration?
  - What a strong answer covers: stability, governance hooks (tracing, guardrails, auth) and upstream churn; how much framework leaks through; escape hatches; migration cost; a decision tied to the firm's control requirements.
- **NL2SQL hill-climbing**
  - Q: NL2SQL accuracy is 62% on our data warehouse questions. Get it to 80%.
  - What a strong answer covers: error analysis first (bucket the failures: schema linking, joins, aggregations, business definitions, ambiguous questions); a semantic layer / table and column descriptions; retrieved few-shot examples; self-correction on execution errors; candidate generation + voting; asking clarifying questions; evaluate by execution accuracy on held-out sets; track cost per point.
  - Q: How do you stop NL2SQL from leaking data or running dangerous queries?
  - What a strong answer covers: read-only roles; AST allow-listing; row/column entitlements applied in the DB (views/RLS), not the prompt; query cost limits and timeouts; result-size limits; audit; prompt injection via data values.
- **RAG**
  - Q: Users say answers are confidently wrong. How do you diagnose retrieval vs. generation?
  - What a strong answer covers: trace inspection; retrieval recall against labeled relevant docs; faithfulness/groundedness scoring; chunking and metadata issues; hybrid retrieval + re-ranking; citation enforcement; abstention when evidence is weak.
- **Voice**
  - Q: Design a voice agent with sub-second response. Where does latency go?
  - What a strong answer covers: a latency budget across VAD/endpointing, streaming STT, LLM time-to-first-token, streaming TTS, and network; barge-in handling; partial transcripts; speculative generation; telephony vs. WebRTC; measuring end-of-turn → first audio.
- **Document extraction**
  - Q: Extract fields and tables from 10K varied loan documents per day reliably.
  - What a strong answer covers: classify document type; layout parsing + OCR; schema-driven extraction; validators and cross-field checks; confidence scores and a human-review queue; field-level F1 eval per document type; cost per page; drift monitoring.
- **Memory**
  - Q: Design long-term memory for an assistant used by thousands of employees.
  - What a strong answer covers: memory types (episodic, semantic, procedural); write policy and consent; per-user isolation; retrieval and summarization; staleness and conflict resolution; poisoning and PII risks; evaluating memory usefulness.
- **Reliability / ops**
  - Q: p95 latency of the agent service doubled after a release. Walk me through it.
  - What a strong answer covers: traces by span (model, tool, retrieval); provider latency vs. our code; prompt length growth; retry storms; connection pools; rollback; adding a latency regression check to the eval gate.
- **Coding warm-ups (Python):** LeetCode easy/medium (hash maps, intervals, BFS/DFS, heaps); implement an LRU cache; a rate-limited async fetcher with retries; parse and validate JSON tool calls against a schema; a simple BM25 scorer; recall@k / MRR functions.

### System design prompts
- **"Design JPMC's enterprise AI Agent Platform SDK and the services behind it."** Key points: SDK layers (orchestration, tools, retrieval, memory, modalities); model gateway integration (LLM Suite-style); tool registry with entitlements; eval-as-a-service + regression gates; tracing and cost attribution per team; guardrails; multi-tenancy; versioning and adoption; risk/governance hooks (model inventory, audit).
- **"Design an NL2SQL service over the firm's data warehouse for non-technical analysts."** Key points: semantic layer; schema linking at scale (thousands of tables); entitlements; clarification dialogs; query validation and cost control; caching; evaluation and continuous hill-climbing from user feedback; audit.
- **"Design a voice agent for internal service desks."** Key points: telephony/WebRTC; streaming pipeline; turn-taking; tool calls mid-conversation; authentication; latency budget; fallback to a human; transcript storage and PII.

### Behavioral (mapped to posting's values/responsibilities)
| Theme from posting | Question | Story to prepare (STAR) |
|--------------------|----------|-------------------------|
| Lead decisions through ambiguity | A technical bet you made with incomplete information. | Options, risk, reversal plan, outcome |
| Establish engineering standards / code review / mentorship | How you raised the engineering bar on a team. | Standards, reviews, mentees' growth |
| Hill-climbing / measurable outcomes | A metric you moved through systematic iteration. | Baseline → experiments → result |
| Partner with security and risk | Shipping an AI or data system through risk/compliance review. | Concerns, controls added, timeline |
| Explain trade-offs to non-technical stakeholders | Convincing a business stakeholder to accept a trade-off. | Framing, data, decision |
| Platform adoption / developer experience | Getting other teams to adopt your library or platform. | Feedback loops, docs, migration help |
| Incident response readiness | An outage you led the response for. | Detection, mitigation, postmortem |

### Questions to ask them
- Which modality or capability would I own first, and what's the current accuracy baseline on NL2SQL/RAG?
- How does the agent platform relate to LLM Suite and the model-serving/gateway teams?
- Who are the first internal customers (corporate functions? lines of business?) and how is adoption measured?
- How do model risk management and security reviews work for agentic systems here?
- Build vs. wrap: how much of the orchestration is custom vs. open source today?
- Team size and distribution across the five locations; where is the team's center of gravity?

## 7. Resume & application tailoring

- **Keywords to mirror (from posting):** AI Agent Platform, SDK, orchestration frameworks, reusable components, agentic AI, agent orchestration, tool/function calling, retrieval-augmented generation (RAG), grounding, model-serving integration, voice agents, speech-to-text, text-to-speech, low-latency streaming, turn-taking, document extraction, OCR, layout parsing, table extraction, agentic memory, short- and long-term memory, context management, hill-climbing, NL2SQL, evaluation datasets, benchmarks, quality metrics, offline eval harness, regression suites, tracing, latency and cost telemetry, guardrails, content filtering, prompt-injection defenses, access controls, audit-ready, Python, testing, design patterns, code review, production, reliability, incident response, performance tuning, LangGraph, LlamaIndex, Google ADK, vector databases, embeddings, graph-based memory, CI/CD, Docker, Kubernetes, AWS, Databricks, mentorship, engineering standards.
- **Bullets to rewrite / emphasize:** Lead with **SDKs/platforms other teams consumed** (adoption, versioning, docs). Quantify **capability improvements with eval numbers** (accuracy deltas, not "improved quality"). Show reliability ownership (SLOs, incidents). Mention any voice, OCR/IDP, or memory work explicitly, since each is a named preferred skill.
- **Cover note angle:** "I build the reusable layer under agents (orchestration, tools, retrieval, memory, guardrails, and evals) and improve hard capabilities by measurement, not intuition. Keel (link) is a small agent SDK with a published NL2SQL hill-climb log from X% to Y% execution accuracy, with safety controls a bank's risk team would accept."

## 8. Timeline & checklist

- [ ] Add `profile.md` and fill in "Your level / Gap" in §2
- [ ] Apply early (listing valid through 2026-12-20); state a location preference (Plano is in the list)
- [ ] Project M1–M2: SDK core + NL2SQL baseline with eval harness (weeks 1–2)
- [ ] M3–M4: hill-climb log + RAG + guardrails + reference agent; README + demo video (weeks 3–4)
- [ ] Side project: Keel Voice (latency table + demo), or the NL2SQL hill-climb write-up
- [ ] Resume tailored with keywords + measured bullets
- [ ] Referral outreach (JPMC Enterprise Technology, AI/ML & Data Platforms)
- [ ] Mock interviews: Python coding ×2 (LeetCode easy/medium), agent-platform system design ×1, eval/hill-climb deep dive ×1, behavioral ×1
