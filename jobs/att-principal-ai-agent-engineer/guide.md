# Principal AI Agent Engineer – Agentic AI & LLM Applications — AT&T

> Source: https://builtin.com/job/principal-ai-agent-engineer-agentic-ai-llm-applications/12374131 · Captured: 2026-11-26 · Location: Onsite 5 days/week in Alpharetta GA, Dallas TX, Plano TX, or Atlanta GA (no relocation) · Level: Principal Software Engineering band · Comp: $155.4K – $261.1K base

## 1. Role snapshot

- **What the team does:** The Business Agent Foundry inside AT&T Business builds production agentic workflows for business operations. Press coverage credits it with roughly 500 workflows in production, about 45B tokens/day, and a goal of tripling that by 2027. Reported use cases include customer provisioning, sales prospecting, and fiber installation orders.
- **What this hire will actually do day to day:**
  - Take a business process (for example order provisioning or a care escalation) from discovery with business leaders to a production agent with tools, retrieval, and human-in-the-loop approvals.
  - Own the agent's orchestration (LangGraph or similar), state, memory, and context engineering.
  - Wire agents into AT&T's enterprise APIs, databases, and vector stores, with auth and access control.
  - Build the evals (golden sets, regression gates in CI), observability, and guardrails that let a workflow run autonomously.
  - Turn what works into reusable patterns that other teams in the foundry use.
- **What they're really hiring for:** (1) **someone who has already shipped agents to production** (the posting says explicitly that this is not a traditional software role with AI added on top) and (2) **production discipline around non-deterministic systems**: evals, observability, guardrails, and governance at enterprise scale.
- **Red flags / open questions:**
  - The role is onsite 5 days a week with no relocation, so confirm which of the four sites the team sits at.
  - The posting lists five orchestration frameworks. Ask what the foundry actually standardizes on. Reporting mentions LangChain, Azure OpenAI, and Microsoft Foundry.
  - Ask whether "principal" here means an IC tech lead across teams or delivery on a single workflow, and how many direct reports or mentees the role has, if any.
  - The pay band is wide ($155K–$261K). Ask where principal-level offers typically land.
  - Ask who owns model hosting and serving (platform team vs. the foundry) and what the governance process looks like (reporting mentions a Generative AI Transformation Office review).

## 2. Requirements matrix

_No `profile.md` / `resume.md` was found, so "Your level" and "Gap" are left for you to fill in. Add a `profile.md` at the repo root and re-run to get a tailored analysis._

| # | Requirement | Type | Priority | Your level (fill in) | Gap | Proof to show |
|---|-------------|------|----------|------------|-----|---------------|
| 1 | Shipped AI agents / LLM apps / GenAI automation **in production** | domain | Must | | | A production system you can walk through: users, architecture, business outcome, incidents |
| 2 | Explain architecture, users, and business outcomes of past systems | soft | Must | | | A 5-minute "system story" per project, with metrics |
| 3 | Deep Python + FastAPI / Flask / Django backend | hard | Must | | | Async FastAPI service, typed, tested, containerized |
| 4 | LLM app architecture: prompt/context engineering, RAG, function calling, session state, response validation | hard | Must | | | Structured outputs with schema validation and retries; context-budget strategy |
| 5 | Agent orchestration framework (LangGraph, Semantic Kernel, AutoGen, CrewAI, Bedrock Agents) | hard | Must | | | LangGraph graph with checkpointing, interrupts, and subgraphs |
| 6 | APIs, service integrations, auth, databases | hard | Must | | | OAuth2/JWT-scoped tool calls; Postgres schema; idempotent integrations |
| 7 | Enterprise data + vector DBs | hard | Must | | | pgvector / hybrid search over a realistic corpus, with permission-aware retrieval |
| 8 | Testing, code review, CI/CD, logging, monitoring | hard | Must | | | CI with unit + eval gates; structured logs; dashboards |
| 9 | Evaluation frameworks: golden datasets, regression tests | system | Must | | | Eval harness running in CI with a pass/fail threshold; trajectory + outcome metrics |
| 10 | Observability across prompts, model calls, retrieval, tool execution | system | Must | | | OpenTelemetry GenAI traces; per-step latency, cost, and token metrics |
| 11 | Guardrails, escalation, HITL, secure access | system | Must | | | Approval interrupts, PII redaction, tool allow-lists per role, audit log |
| 12 | Model tradeoffs: accuracy / latency / cost / reliability / risk | system | Must | | | Benchmark table comparing models and routing strategies |
| 13 | Responsible AI, privacy, access control, auditability | domain | Must | | | Data-handling design and a governance write-up (model card / risk register) |
| 14 | 8+ years of software engineering | credential | Must | | | Resume |
| 15 | Strong communication; work with business leaders to find AI opportunities | soft | Must | | | Stories of scoping an AI use case with a non-technical stakeholder, including ROI |
| 16 | Reusable engineering patterns for other teams | system | Must (resp.) | | | A template, library, or SDK other people adopted |
| 17 | Technical leadership across multiple teams | soft | Strong | | | Architecture standards or RFCs you drove |
| 18 | Enterprise functions (care, ops, network, sales, finance, service delivery) | domain | Strong | | | A project in one of these domains, ideally telecom ops or provisioning |
| 19 | Advanced RAG, knowledge graphs, enterprise search, semantic modeling | hard | Strong | | | GraphRAG / hybrid retrieval with measured recall gains |
| 20 | Serving LLMs at scale (quality, latency, cost) | system | Strong | | | Caching, batching, model routing, rate-limit handling; cost per transaction |
| 21 | Front-end / data viz / rapid prototyping | hard | Nice | | | A small React or Streamlit ops console |
| 22 | OSS or reusable frameworks for agents / LLM apps / evals | credential | Nice | | | A published package or merged PRs |
| 23* | Azure OpenAI / Microsoft Foundry ecosystem | hard | Strong (inferred) | | | Deploy against Azure OpenAI; know Semantic Kernel basics |
| 24* | MCP / standardized tool interfaces for enterprise systems | hard | Strong (inferred) | | | Expose enterprise tools as MCP servers |
| 25* | Durable, long-running workflows (retries, idempotency, resumability) | system | Must (inferred) | | | Checkpointed graph state; replay a failed run from a checkpoint |
| 26* | Prompt-injection and tool-misuse defense | system | Must (inferred) | | | Red-team eval set; input/output filters; least-privilege tools |

_Inferred (not stated) requirements are marked with *._

## 3. Company & team research

- **Product / tech context:** AT&T runs agentic AI at very large scale. One report puts it at nearly 500 production workflows processing about 45B tokens/day and over 1M transactions/month, with a target of 3x by 2027. Reported use cases are customer provisioning, sales prospecting, and fiber install orders. Internally, the *Ask AT&T* platform (about 100K employees, about 10M API calls/day) added "Ask AT&T Workflows", which lets teams build their own agents in drag-and-drop sandboxes. Treat these figures as press-reported; most trace back to a single interview.
- **Stack evidence:** VentureBeat reports that AT&T uses LangChain as a core framework for its homegrown agentic tools, plus RAG and a close Microsoft partnership. Microsoft's customer story describes multi-agent orchestration on Microsoft Foundry and Azure OpenAI. Google Cloud also has an AT&T Gemini Enterprise CX story. **Takeaway:** the stack is multi-model and mostly Azure, and LangChain/LangGraph is the most likely orchestration layer. Know Semantic Kernel well enough to compare.
- **Governance:** Use cases go through a Generative AI Transformation Office that reviews business value, customer impact, and risk. Complex workflows require human checkpoints. Expect interview questions on this.
- **Cost focus:** VentureBeat's "8 billion tokens a day forced AT&T to rethink AI orchestration" piece is about cutting cost through orchestration and model choice. Read it before the interviews; it is the most interview-relevant article found.
- **Interview process (reported):** No principal-specific data was found. SWE reports describe a recruiter/HR screen, then sometimes a HackerRank-style online assessment, then 1–2 technical rounds (DSA, system design, APIs), then a behavioral/hiring-manager round. Some lead-level candidates reported technical conversations with no live coding. At principal level, expect deep project walkthroughs plus system design. Confirm the format with the recruiter.
- **Recent news worth mentioning:** Agent Foundry's scale and 3x target (Nov 2026); the AT&T "digital receptionist" agent against spam and fraud calls; a reported "superagent" effort (Fierce, 2026).
- Sources:
  - [SiliconANGLE](https://siliconangle.com/?p=854245) · [AI Weekly summary](https://aiweekly.co/alerts/att-runs-500-agentic-ai-workflows-processing-45b-tokens-a-day-targets-3x-by-2027) · [Let's Data Science](https://letsdatascience.com/news/att-runs-nearly-500-agentic-ai-workflows-in-production-c116a6a6)
  - [AT&T blog: agentic AI (Nov 2025)](https://about.att.com/blogs/2025/agentic-ai.html)
  - [VentureBeat: 8B tokens/day and orchestration](https://venturebeat.com/orchestration/8-billion-tokens-a-day-forced-at-and-t-to-rethink-ai-orchestration-and-cut)
  - [CIO: AT&T is all in on agentic AI](https://www.cio.com/article/4122884/att-is-all-in-on-agentic-ai.html) · [TelecomTV](https://www.telecomtv.com/content/ai/bringing-agentic-power-to-bear-across-at-t-s-entire-business-54310/)
  - [Fierce: learner's permits for internal AI rollout](https://www.fierce-network.com/cloud/learners-permits-are-secret-atts-internal-ai-rollout) · [Fierce: grounded AI strategy](https://fierce-network.com/cloud/atts-grounded-ai-strategy-defies-bubble-warnings)
  - [Microsoft customer story](https://www.microsoft.com/customers/story/25679-at-and-t-azure) · [Azure blog: trillion-token workloads](https://azure.microsoft.com/en-us/blog/att-and-microsoft-scale-trillion-token-workloads-with-microsoft-foundry-and-amd/) · [Google Cloud: Gemini Enterprise CX](https://cloud.google.com/customers/att-gemini-enterprise-cx)
  - [PYMNTS: autonomous agents vs fraud](https://www.pymnts.com/artificial-intelligence-2/2026/att-turns-to-autonomous-ai-agents-to-slash-fraud-and-customer-wait-times/)
  - Interview: [Interview Query AT&T SWE guide](https://www.interviewquery.com/guides/att-software-engineer) · [Glassdoor AT&T interviews](https://www.glassdoor.com/Interview/AT-and-T-Interview-E613-RVW93069074.htm)

## 4. Proposed project

### 4.1 Flagship: **FiberFlow**, an order-to-activation agent for business fiber provisioning

**Pitch:** A production-grade LangGraph agent that turns messy B2B fiber orders (email or form text) into validated work orders. It checks serviceability, catalog, and pricing policy through permission-scoped tools, retrieves from contract and policy documents, and pauses for human approval on exceptions. Every step is traced, evaluated in CI, and costed. It is a small version of the provisioning workflows the Business Agent Foundry runs.

**Requirement coverage**

| Requirement | Where the project proves it |
|-------------|-----------------------------|
| #1 production agent, #2 explain outcomes | A deployed service with a README that states the "business" metrics: auto-resolution rate, time-to-work-order, and cost per order |
| #3 Python / FastAPI | Async FastAPI gateway (`/orders`, `/runs/{id}`, `/approvals`), Pydantic v2, uv, mypy |
| #4 prompt/context, function calling, state, validation | Structured extraction into a Pydantic `OrderSpec`; a validator node with repair retries; a context-budget policy (summarize history, retrieve top-k) |
| #5 orchestration | LangGraph `StateGraph` with a supervisor plus subgraphs (intake → qualify → price → approve → submit), Postgres checkpointer |
| #6 APIs, auth, DB | Mock enterprise services (serviceability, inventory, CRM, billing) behind OAuth2 client-credentials; tools receive scoped tokens; idempotency keys on submit |
| #7 enterprise data + vector DB | pgvector hybrid search (BM25 + dense) over product catalog, tariff PDFs, and contract terms; per-document ACL filter applied at query time |
| #8 testing / CI/CD / logging | pytest (unit + tool contract tests with recorded fixtures); GitHub Actions runs lint, tests, and the eval gate; structured JSON logs |
| #9 evals | 150-case golden set (clean orders, ambiguous orders, policy violations, injection attempts); metrics are field-level extraction F1, trajectory correctness, outcome correctness, and an LLM-judge rubric calibrated against human labels; CI fails on regression |
| #10 observability | OpenTelemetry GenAI semantic conventions exported to Langfuse or Phoenix; spans per node, tool, and retrieval; Grafana panel for p50/p95 latency, tokens, and $ per run |
| #11, #13, #26 guardrails, HITL, Responsible AI | `interrupt()` before discount > X% or a non-serviceable override; PII redaction before logging; tool allow-list per caller role; append-only audit table; red-team eval slice; `GOVERNANCE.md` (risk register, data flows, model card) |
| #12, #20 model tradeoffs, serving | Model router (small model for extraction, large for exceptions); semantic cache; benchmark table of accuracy vs. p95 vs. $ per order across 3 configs |
| #16 reusable patterns | Tool, eval, and guardrail modules factored into `agentkit/` with a cookiecutter so a "second workflow" takes under a day (demonstrated by S2) |
| #23* Azure | Runs against Azure OpenAI or any provider through one model interface; deployment notes for Azure Container Apps |
| #24* MCP | Enterprise mock services also exposed as MCP servers; the agent consumes them via the LangChain MCP adapters |
| #25* durability | Kill the worker mid-run, resume from the checkpoint, and confirm no duplicate submit (shown in a test) |
| #14, #15, #17 | Covered elsewhere: resume and behavioral stories (§6) |

**Architecture**

```
           ┌──────────────┐     ┌──────────────────────────────────────────────┐
 email/ ──▶│ FastAPI      │────▶│ LangGraph supervisor  (Postgres checkpointer)│
 form      │ gateway      │     │                                              │
           │ authN/authZ  │     │  intake ─▶ qualify ─▶ price ─▶ approve? ─▶ submit
           └─────┬────────┘     │   │LLM      │tools    │RAG     │interrupt   │tool
                 │ /approvals   │   ▼         ▼         ▼        ▼            ▼
   ops console ◀─┘              │ validator  serviceability  pgvector  human  CRM/billing
   (approve/deny)               │ (Pydantic) inventory (MCP) hybrid    queue  (idempotent)
                                └───────┬─────────────────┬─────────────────────┘
                                        │ guardrails      │ model router + cache
                                        │ (PII, inj., ACL)│ (small ↔ large)
                                        ▼                 ▼
                              OTel traces ─▶ Langfuse/Phoenix ─▶ Grafana ($, p95, tokens)
                              audit log (append-only)      eval harness (CI gate)
```

**Tech choices**

| Choice | Why (tied to posting) |
|--------|----------------------|
| Python 3.12 + FastAPI + Pydantic v2 | Named in the posting; Pydantic covers "response validation" |
| LangGraph | First framework the posting lists; AT&T reportedly builds on LangChain; checkpointing and `interrupt` give durable HITL |
| Postgres + pgvector | One store for checkpoints, audit, app data, and vectors; enterprise-realistic and simple to operate |
| MCP servers for mock enterprise APIs | Reusable tool interface across teams (responsibility 12) |
| OpenTelemetry + Langfuse/Phoenix | Vendor-neutral tracing of "prompts, model calls, retrieval, tool execution" |
| Provider-agnostic model layer (Azure OpenAI and/or Claude) | Shows the accuracy/latency/cost tradeoffs from the requirements; Azure matches AT&T's stack |
| GitHub Actions + Docker Compose | CI/CD discipline; one-command local demo |
| Streamlit or small React ops console | "Rapid prototyping / front-end" nice-to-have, and makes HITL visible in the demo |

**Repo structure**

```
fiberflow/
├── app/                 # FastAPI gateway: routes, auth, approvals API
├── graph/               # LangGraph: state.py, nodes/, subgraphs/, supervisor.py
├── agentkit/            # reusable: model_router, guardrails, tracing, tool base, validators
├── tools/               # tool wrappers (scoped tokens, idempotency)
├── mcp_servers/         # mock serviceability / inventory / CRM / billing
├── retrieval/           # ingest, chunking, hybrid search, ACL filter
├── evals/
│   ├── golden/          # *.jsonl cases + expected trajectories
│   ├── judges/          # rubric prompts + calibration set
│   └── run_evals.py     # CI entrypoint, threshold gate
├── console/             # ops/approval UI
├── tests/               # unit, contract, durability
├── deploy/              # docker-compose, Azure Container Apps notes, Grafana dashboards
├── docs/                # ARCHITECTURE.md, GOVERNANCE.md, ADRs/
└── .github/workflows/ci.yml
```

**Milestones**

| # | Milestone | Deliverable | Est. |
|---|-----------|-------------|------|
| M1 | Walking skeleton | FastAPI + LangGraph intake→qualify→submit on mock APIs; Pydantic extraction with repair; Postgres checkpointer; docker-compose up | 3 evenings |
| M2 | Retrieval + HITL | Catalog/tariff ingest, hybrid pgvector search with ACL filter; `interrupt` approval flow + console | 3 evenings |
| M3 | Evals + CI gate | 150-case golden set, trajectory/outcome metrics, judge calibration, GitHub Actions gate | 3 evenings |
| M4 | Observability + guardrails | OTel → Langfuse, Grafana cost/latency panel, PII redaction, role allow-lists, audit log, injection slice | 3 evenings |
| M5 | Tradeoff benchmark + write-up | Model router + cache; benchmark table; README, ADRs, GOVERNANCE.md, demo video | 2 evenings |
| S1 | Stretch: MCP | Expose mock services as MCP servers; swap tools without changing the graph |
| S2 | Stretch: second workflow in under a day | Use `agentkit` to build a "sales prospecting" or "trouble ticket triage" agent; document the time it took |
| S3 | Stretch: load test | Locust at N concurrent runs; rate-limit/backoff; p95 under load; $ per 1K orders |

**Metrics to publish:** extraction field-F1; end-to-end outcome accuracy; trajectory accuracy; auto-resolution rate (no human needed) vs. escalation precision; red-team block rate; p50/p95 latency per order; tokens and $ per order across 3 model configs; cache hit rate; eval suite runtime in CI; test coverage.

**Design decisions to be ready to defend**
1. **Graph with explicit nodes vs. a single ReAct agent.** Explicit states make provisioning auditable and testable, and limit what the LLM decides. The tradeoff is less flexibility on odd orders, which the escalation path handles.
2. **Where humans sit in the loop.** Approvals are triggered by policy thresholds, not model confidence, because confidence is poorly calibrated. Discuss approval fatigue and how to tune the thresholds with eval data.
3. **Eval strategy.** Use deterministic checks where possible (schema, tool args, final state) and an LLM judge only for free text, calibrated against human labels. Golden-set drift and how new production failures get added to it.
4. **Model routing and cost.** Small model by default, escalate on validation failure or complexity. Show the accuracy/$ curve; relate it to AT&T's 8B→45B tokens/day story.
5. **Security model.** Tools hold scoped tokens rather than the LLM; ACL filtering happens at retrieval time; prompt-injection defense works by limiting what is possible, not by detecting attacks. What goes in the audit log, and what is kept out for PII reasons.

### 4.2 Side projects

- **`agent-evalkit`** (weekend): covers #22 OSS/reusable frameworks and deepens #9. Extract FiberFlow's eval harness into a small pip package: JSONL golden sets, trajectory matchers, judge calibration report, pytest plugin, and a GitHub Action. Publish it to PyPI with docs.
- **Telecom GraphRAG** (weekend): covers #19 knowledge graphs and advanced RAG. Build a small product/service knowledge graph (products → features → regions → tariffs) in Neo4j or Postgres, then compare vector-only, hybrid, and graph-augmented retrieval on 50 multi-hop questions. Publish the recall@k and answer-accuracy table.

### 4.3 Presenting it

- README outline: problem (manual B2B order handling) → demo GIF (order in → approval → work order) → architecture → eval and benchmark tables → design decisions/ADRs → governance → what's next
- Demo: a 3-minute Loom showing a normal order, an exception that triggers approval, a blocked injection attempt, and the trace view
- Draft resume bullets (replace Z with measured numbers):
  - Built a LangGraph + FastAPI provisioning agent with human-in-the-loop approvals and permission-scoped enterprise tools, auto-resolving **Z%** of orders at **$Z/order** and **Z s** p95
  - Designed an eval framework (150-case golden set, trajectory + outcome metrics, calibrated LLM judge) gated in CI, catching **Z** regressions before release
  - Cut LLM cost per transaction by **Z%** with no accuracy loss using model routing and semantic caching, validated in a published benchmark

## 5. Study plan

Timeline: about 6 weeks alongside a full-time job. Reorder the weeks by your actual gaps once you fill in §2.

| Week | Focus (gap) | Resources | Output / checkpoint |
|------|-------------|-----------|---------------------|
| 1 | LangGraph in depth: state, checkpointers, interrupts, subgraphs (#5, #25) | LangGraph docs + LangChain Academy "Intro to LangGraph"; Anthropic "Building effective agents" essay | FiberFlow M1 |
| 2 | RAG / retrieval engineering and permission-aware search (#7, #19) | pgvector docs; LlamaIndex/LangChain retrieval docs; Microsoft GraphRAG repo/paper | M2 |
| 3 | Evals (#9) | Hamel Husain's eval writing; OpenAI and Anthropic eval docs; *AI Engineering* by Chip Huyen (eval chapters) | M3 + golden set |
| 4 | Observability, guardrails, security (#10, #11, #26) | OpenTelemetry GenAI semantic conventions; OWASP Top 10 for LLM Applications; NIST AI RMF | M4 + GOVERNANCE.md |
| 5 | Cost, latency, serving at scale (#12, #20); Azure/SK familiarity (#23) | Azure OpenAI docs (quotas, PTUs, rate limits); Semantic Kernel docs; vLLM docs for serving concepts; VentureBeat AT&T article | M5 benchmark; side project (GraphRAG or evalkit) |
| 6 | Interview drills | §6 questions; mock system design ×2; write 6 STAR stories | Mock loop done; apply |

## 6. Interview prep

### Likely rounds
Recruiter screen → possible online coding assessment → hiring manager (deep dive on agents you have shipped) → technical (Python/backend + LLM architecture) → system design (agentic workflow at enterprise scale) → behavioral/leadership. At principal level, expect at least one session that is just "walk us through a production AI system you built."

### Technical questions (derived from responsibilities)
- **Production agents**
  - Q: Walk me through an agent you shipped: users, architecture, what broke in production, and the business outcome.
  - A strong answer covers: concrete metrics, a failure mode and how you found it (traces, evals), and what you would redesign.
- **Orchestration**
  - Q: When would you choose a deterministic graph over an autonomous multi-agent setup? How do you handle a long-running workflow that waits days for a human approval?
  - A strong answer covers: auditability and testability; checkpointers; interrupt/resume; idempotent side effects; timeouts and escalation.
- **Context and state**
  - Q: The conversation and tool outputs exceed the context window, and quality drops. What do you do?
  - A strong answer covers: context budgeting, summarization vs. retrieval of history, structured state outside the prompt, trimming tool output, and measuring the effect with evals.
- **Function calling / validation**
  - Q: The model sometimes calls a tool with wrong or hallucinated arguments. How do you make this robust?
  - A strong answer covers: schema validation, constrained/structured output, validator-repair loops, argument checks against system state, and failing closed.
- **RAG**
  - Q: Users say answers cite outdated tariffs. How do you debug and fix it?
  - A strong answer covers: separating retrieval metrics from generation metrics, freshness metadata and filters, re-indexing pipelines, hybrid search, and a golden set for this failure.
- **Evals**
  - Q: How do you know a prompt change didn't break anything? How do you trust an LLM judge?
  - A strong answer covers: golden + regression sets, deterministic checks first, judge calibration against human labels, CI gating, and feeding production failures back into the set.
- **Observability**
  - Q: p95 latency doubled overnight. Where do you look?
  - A strong answer covers: per-span traces (model vs. tool vs. retrieval), provider throttling and retries, prompt growth, cache hit rate, and a recent deploy diff.
- **Guardrails / security**
  - Q: How do you stop a prompt injection hidden in a customer email from triggering a billing change?
  - A strong answer covers: least-privilege tools, keeping trusted and untrusted content separate, approval gates on side effects, output filtering, a red-team eval set, and why detection alone isn't enough.
- **Tradeoffs**
  - Q: Finance says token spend is too high. What levers do you pull, and how do you prove quality didn't drop?
  - A strong answer covers: routing, caching, prompt compression, batching, fine-tuning a small model, and an eval comparison before and after.
- **Python / backend**: async FastAPI concurrency with blocking SDKs, connection pooling, retries with backoff, Pydantic models, testing with recorded LLM fixtures.

### System design prompts
- **Design an agentic platform for AT&T Business provisioning that handles 1M transactions/month.** Cover multi-tenant workflow runtime, durable state, tool registry with auth scopes, HITL queue, eval/observability pipeline, model gateway (quotas, routing, fallback), cost attribution per workflow, and governance review hooks.
- **Design a "foundry": reusable building blocks so 20 teams can ship agents safely.** Cover golden paths and templates, a shared tool/MCP catalog, a central eval service, guardrail policies as config, paved-road CI, and how you enforce standards without blocking teams.
- **Design an enterprise RAG assistant for care agents over 100K documents with per-user permissions.** Cover ingestion, chunking, hybrid search, ACL at query time, freshness, citations, and evaluation.

### Behavioral (mapped to posting's values/responsibilities)
| Theme from posting | Question | Story to prepare (STAR) |
|--------------------|----------|-------------------------|
| Partner with business leaders | Tell me about turning a vague business ask into an AI solution | Scoping, ROI estimate, what you said no to |
| Production ownership | Describe an incident with an AI system in production | Detection, mitigation, postmortem, and the eval/guardrail you added |
| Reusable patterns / leadership across teams | When did you set a technical standard other teams adopted? | RFC, getting buy-in, adoption metric |
| Responsible AI | When did you push back on shipping because of risk? | The risk, the data behind your call, the compromise |
| Model tradeoffs | A decision where you traded accuracy for cost or latency | The numbers and the stakeholder conversation |
| Communication | Explaining a non-deterministic system to executives | How you framed reliability and metrics |

### Questions to ask them
- Which orchestration framework and model providers does the foundry standardize on, and who owns the model gateway?
- How do workflows get from idea to production? What does the GenAI Transformation Office review involve, and how long does it take?
- How do you evaluate agents today, and what share of the ~500 workflows run fully autonomously vs. with human checkpoints?
- What would success look like for this role at 6 and 12 months: shipping workflows, or building the patterns other teams use?
- What is the hardest production problem the team has right now (cost, reliability, integrations, governance)?

## 7. Resume & application tailoring

- **Keywords to mirror (from posting):** AI agents, agentic workflows, LLM applications, GenAI automation, production, LangGraph, Semantic Kernel, AutoGen, CrewAI, Bedrock Agents, Python, FastAPI, RAG, function calling, prompt/context engineering, session state, response validation, vector databases, enterprise APIs, human-in-the-loop, evaluation frameworks, golden datasets, regression testing, observability, guardrails, Responsible AI, access control, auditability, CI/CD, accuracy/latency/cost tradeoffs, reusable patterns, technical leadership.
- **Bullets to rewrite / emphasize:** Put production AI work at the top and lead with business outcomes (time saved, $, auto-resolution %), then the architecture. Every AI bullet should name an eval or observability mechanism. Move generic backend bullets down unless they show enterprise integration, auth, or scale.
- **Cover note angle:** "I build agents that survive production: evaluated, observable, and governed. I recently built FiberFlow, a provisioning agent with HITL approvals and CI-gated evals, which is the kind of workflow Agent Foundry runs at scale. I'd like to help take it from ~500 workflows to 3x with reusable patterns that keep cost and risk in check."

## 8. Timeline & checklist

- [ ] Paste the original posting text into `posting.md` (current copy is paraphrased)
- [ ] Add `profile.md` and fill in "Your level / Gap" in §2
- [ ] Confirm the onsite location and interview format with the recruiter
- [ ] Project M1 done and pushed
- [ ] Project M3 (evals in CI) done, which is the minimum to mention in interviews
- [ ] Project M5 benchmark + README + demo video
- [ ] Resume tailored with measured numbers
- [ ] Referral outreach (AT&T Business / Chief Data Office engineers on LinkedIn)
- [ ] Applied (date: …), soon, since the posting is already ~1 week old
- [ ] Mock interviews: technical ×2, system design ×1, behavioral ×1
