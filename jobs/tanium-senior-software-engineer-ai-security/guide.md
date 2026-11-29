# Senior Software Engineer, AI Security — Tanium

> Source: https://builtin.com/job/senior-software-engineer-ai-security/12123600 · Captured: 2026-11-27 · Location: 3 unnamed locations, In-Office (HQ Bellevue, WA) · Level: Senior (8+ yrs) · Comp: $191k–$293k base + equity

> PERM ad check: **Not PERM**. No signals: no "foreign equivalent" or "progressive experience" wording, no ALL-CAPS labels, no street address, a salary *range* rather than a dollar-exact figure, a normal application flow, and selling language plus a preferred section.

## 1. Role snapshot

- **What the team does:** It builds Tanium's new **AI Security** product line: discovering, observing, and governing AI agents, local LLMs, and **MCP servers** running on enterprise endpoints. Public milestones in 2026:
  - Tanium Guardian detects AI tools, local LLMs, MCP servers, and model files on Windows, macOS, and Linux (RSAC, March).
  - Tanium Atlas, the agentic layer (May).
  - The Atlas MCP Server and background AI agents (Black Hat, August).
  - **AgentSight** (Nov 17, 2026): real-time visibility into every AI agent, model, and MCP server on the fleet. **Fleet-wide control is still in development** ([AgentSight press release](https://www.tanium.com/press-releases/tanium-launches-agentsight-to-observe-and-govern-ai-across-endpoints)). This hire very likely builds that "control" half.
- **What this hire will do day to day:**
  - Design backend services that ingest AI-agent and MCP telemetry from millions of endpoints and turn it into inventory, risk, and policy
  - Build MCP servers and clients and LLM tool-calling integrations, including exposing Tanium data and actions to AI clients under operator controls
  - Build RAG and data pipelines (e.g. over agent activity, threat intel, and MCP server metadata)
  - Write code with AI assistants every day and review and fix that code critically
  - Lead code reviews and mentor; work with PM/UX on an enterprise console
- **What they're really hiring for:** (1) **a senior distributed-systems backend engineer** for endpoint-scale data, and (2) **someone who has actually shipped MCP and LLM tool calling in production** and understands how it gets attacked. The requirement for a production MCP server is unusually specific. Treat it as the filter.
- **Red flags / open questions:**
  - The "3 locations, In-Office" cities aren't named in the capture (HQ is Bellevue, WA). Ask which offices and the in-office cadence.
  - "Full-stack" with a backend emphasis: how much console/UI work is there, and in what framework?
  - Product maturity: is AgentSight control on the roadmap for this team? Are they greenfield or extending Guardian/Atlas?
  - Language: the posting lists Go, C++, Java, and Python. Which one does the AI Security backend use (likely Go server-side, C++ in the endpoint client)?

## 2. Requirements matrix

| # | Requirement | Type | Priority | Your level (fill in) | Gap | Proof to show |
|---|-------------|------|----------|------------|-----|---------------|
| 1 | High-scale distributed, highly available backend systems | System/scale | Must (repeated) | | | Systems you designed at scale; numbers (events/s, endpoints, SLOs) |
| 2 | Shipped AI products or agents at scale: LLM integrations + tool calling | Hard skill | Must | | | Production agent with users; tool-calling reliability metrics |
| 3 | Built an **MCP server or integration that ran in production** | Hard skill | Must (specific) | | | Public MCP server repo + deployment, auth, usage |
| 4 | RAG systems + data pipelines | Hard skill | Must (repeated) | | | Retrieval eval numbers; ingestion pipeline design |
| 5 | Backend services + enterprise web apps for large user bases | Hard skill | Must | | | Multi-tenant SaaS, RBAC, scale |
| 6 | Go / C++ / Java / Python proficiency | Hard skill | Must | | | Production code; Go is the best fit for the backend |
| 7 | AI-assisted development: prompting, reviewing, refactoring, debugging AI code | Hard skill | Must (repeated) | | | Workflow you can describe; examples of catching AI-introduced bugs |
| 8 | Design patterns, data structures, algorithms | Hard skill | Must | | | Coding rounds |
| 9 | Full SDLC, Git workflows, code review leadership, mentoring | Soft skill | Must | | | Standards you set; mentees |
| 10 | Architecture balancing performance, reliability, security | System/scale | Must | | | Design docs with explicit tradeoffs |
| 11 | Security principles: secure design, authN/authZ, threat modeling | Domain | Strong (preferred + it's a security company) | | | Threat model for an MCP/agent system |
| 12 | Cybersecurity / SaaS / enterprise software background | Domain | Strong | | | Prior security product work |
| 13 | AWS/Azure/GCP, Docker/K8s, CI/CD, automated testing | Hard skill | Nice | | | Deployed services with pipelines |
| 14 | MCP threat landscape: tool poisoning, rug pulls, confused deputy, token passthrough, prompt injection via tool output* | Domain | Strong | | | Can explain and demo attacks and defenses |
| 15 | MCP authorization spec (OAuth 2.1, resource indicators), transports (stdio vs Streamable HTTP)* | Hard skill | Strong | | | Implemented an authenticated remote MCP server |
| 16 | Endpoint telemetry at fleet scale: ingestion, dedup, inventory, time-series, multi-OS discovery* | System/scale | Strong | | | Pipeline handling 100k+ simulated endpoints |
| 17 | Policy enforcement for agent actions (allow/deny/approve), with low-latency inline decisions* | System/scale | Strong | | | Inline MCP proxy with policy engine + latency numbers |
| 18 | Tanium's linear-chain endpoint architecture (context)* | Domain | Nice | | | Can discuss why it differs from hub-and-spoke |

_Inferred (not stated) requirements are marked with *._

## 3. Company & team research

- **Product / tech context:** Tanium is an endpoint management and security platform known for real-time queries across millions of endpoints. It uses a patented **linear-chain** topology in which endpoints pass messages to neighbors instead of all talking to the server ([Tanium architecture datasheet](https://site.tanium.com/rs/790-QFJ-925/images/DS-Tanium-Architecture.pdf)). Its 2026 strategy is "autonomous IT/security" through **Tanium Atlas** ([Help Net Security, May 2026](https://www.helpnetsecurity.com/2026/05/05/tanium-atlas-autonomous-operating-system/)).
- **AI Security product evidence:**
  - **Tanium Guardian** (RSAC, March 2026): discovers AI tools, local LLMs, MCP servers, and model files on endpoints ([SecurityBrief](https://securitybrief.co.uk/story/tanium-adds-autonomous-ai-security-tools-across-platform)).
  - **Atlas MCP Server** (Black Hat, Aug 2026): exposes approved Tanium data and actions as tools in Claude, Microsoft Security Copilot, Copilot Studio, and others, under operator-defined controls. It comes with background AI agents for alert-to-resolution workflows ([Tanium press release](https://www.tanium.com/press-releases/tanium-delivers-autonomous-security-at-black-hat-usa-2026), [Help Net Security](https://www.helpnetsecurity.com/2026/08/04/tanium-expands-autonomous-security-across-ai-exposure-management-and-secops/)).
  - **AgentSight** (Nov 17, 2026): visibility across every AI agent, model, and MCP server is available now; fleet-wide control is in development ([press release](https://www.tanium.com/press-releases/tanium-launches-agentsight-to-observe-and-govern-ai-across-endpoints)).
- **Stack evidence:** Thin. No public engineering blog. StackShare has nothing. The posting lists Go, C++, Java, and Python. Assume Go or Java services server-side and C++ in the endpoint client, and confirm with the recruiter.
- **Interview process (reported):** Recruiter call → hiring manager screen (often behavioral) → a loop of 3–4 one-hour sessions: coding (LeetCode medium, sometimes recursion), system design (one report: "design a monitoring service"), and behavioral. Some loops include a presentation. Average about 27 days ([Glassdoor](https://www.glassdoor.com/Interview/Tanium-Interview-E952409-RVW99523134.htm), [older onsite report](https://www.glassdoor.com/Interview/Tanium-Interview-E952409-RVW23199077.htm)). Given the posting, expect questions about how you use AI coding tools, and possibly an exercise reviewing or debugging AI-generated code.
- **Recent news worth mentioning:** AgentSight launched 10 days before capture, and this role was posted about 20 days before capture. They are hiring to deliver its control plane. Mention it.

## 4. Proposed project

### 4.1 Flagship: **Sentrymesh**, fleet-scale discovery and inline governance for MCP servers and AI agents

**Pitch:** A Go system with three parts. A lightweight **endpoint sensor** discovers AI agents, MCP server configs, and local models. A **fleet backend** ingests telemetry from 100k simulated endpoints into a searchable inventory with risk scoring. An **inline MCP governance proxy** enforces allow/deny/approve policy on every tool call and logs it. The system also exposes its own **production-style, OAuth-protected MCP server** and a **RAG-backed assistant**, so an analyst can ask "which machines run unvetted MCP servers with filesystem write access?" It's a small version of AgentSight visibility plus the control half that doesn't exist yet.

**Requirement coverage**

| Requirement | Where the project proves it |
|-------------|-----------------------------|
| #1 High-scale distributed backend | Ingest service (Go, gRPC) → NATS JetStream (or Kafka) → workers → ClickHouse (events) + Postgres (inventory). Horizontal workers, idempotent upserts, backpressure. Load test with 100k simulated endpoints |
| #2 LLM + tool calling | "Fleet Analyst" agent: LLM with tool calling over the inventory API (query endpoints, fetch MCP server details, open a policy change *proposal*). Measures tool-call success rate and correctness |
| #3 Production MCP server | `sentrymesh-mcp`: a remote MCP server over Streamable HTTP with **OAuth 2.1 auth per the MCP authorization spec**, scoped tools (read-only vs action), rate limits, and audit. Deployed publicly (or demoed) and usable from Claude Desktop/Code |
| #4 RAG + data pipeline | Pipeline ingests MCP server registries/READMEs, known-bad indicators, and CVE/advisory text → chunk → embed → pgvector. Retrieval is used for risk explanations and the analyst assistant. Retrieval eval set with recall@k |
| #5 Enterprise web app | React console: fleet inventory, MCP server detail with risk explanation, policy editor, approval queue. Multi-tenant with RBAC |
| #6 Go | Sensor, proxy, and backend all in Go. Python for the RAG pipeline and evals |
| #7 AI-assisted dev | `docs/ai-dev-log.md`: how you used AI coding tools, with 5 concrete bugs or security flaws they introduced that you caught in review. Strong interview material |
| #8 DS&A | Sensor-side config parsing + diffing; dedup with consistent hashing across workers; Bloom filter for known-bad hashes |
| #9 SDLC / reviews | PR templates, review checklist, ADRs, CI gates |
| #10 Perf / reliability / security tradeoffs | Proxy added latency budget (p99 < 5 ms); fail-open vs fail-closed per policy; ingest SLOs |
| #11 Threat modeling | `docs/threat-model.md` for the MCP ecosystem (STRIDE + MCP-specific attacks) and for Sentrymesh itself |
| #13 Cloud / K8s / CI | Docker Compose for local; Helm chart + kind/EKS; GitHub Actions with unit, integration, and load-smoke tests |
| #14 MCP attacks | `attacks/`: malicious demo MCP servers (tool-description poisoning, rug-pull changing tool definitions after approval, exfil via tool output). Each is detected by the sensor/risk engine or blocked by the proxy |
| #15 MCP auth / transports | stdio interception (proxy wraps the server command) + Streamable HTTP proxying; OAuth 2.1 with resource indicators on your own server; no token passthrough |
| #16 Fleet telemetry | Sensor heartbeats + change events (only diffs), simulator for 100k endpoints across Windows, macOS, and Linux config layouts |
| #17 Inline policy | Policy engine (OPA/Rego or Cedar) evaluated in the proxy: allow, deny, or require-approval. Tool definition pinning (hash) to defeat rug pulls |

**Architecture**

```
 Endpoint (×100k simulated)
 ┌─────────────────────────────────────────┐
 │ sentry-sensor (Go)                       │  discovers: MCP configs (Claude/Cursor/VS Code/etc.),
 │  ├─ discovery + diff ──────────────┐     │  running agent processes, local model files
 │  └─ mcp-proxy (wraps stdio/HTTP) ──┤     │  enforces policy on tools/call, pins tool-def hashes
 └────────────────────────────────────┼─────┘
                         gRPC (mTLS, batched, compressed)
                                      ▼
  ingest-gw (Go) ─► NATS JetStream ─► workers (dedup, enrich, risk score)
                                      ├─► ClickHouse (events, tool-call audit)
                                      ├─► Postgres (inventory, policies, tenants)
                                      └─► policy-dist ─► push policy bundles to sensors
  rag-pipeline (Py): registries/advisories ─► chunk/embed ─► pgvector
  api (Go) ◄── React console (inventory, risk, policy, approvals)
     ▲
     ├── sentrymesh-mcp (Streamable HTTP, OAuth 2.1, scoped tools) ◄── Claude / other MCP clients
     └── fleet-analyst agent (LLM tool calling + RAG)
```

**Tech choices**

| Choice | Why (tied to posting) |
|--------|----------------------|
| Go everywhere server-side and in the sensor | Listed first in the posting; fits network services and a small static binary for endpoints |
| Official MCP Go SDK (or TS SDK for the server, if more mature) | "Built an MCP server in production". Use the official SDK and follow the spec's auth section |
| NATS JetStream / Kafka + ClickHouse | High-volume endpoint telemetry and fast analytical queries over audit events |
| Postgres + pgvector | Inventory plus RAG in one store. Simple to defend; scale-out discussion in an ADR |
| OPA/Rego or Cedar in the proxy | Low-latency, auditable policy; enforcement kept outside the LLM |
| React console | "Enterprise web applications"; "full-stack" title |
| k6 / custom Go simulator | Hard numbers for "large-scale, highly available" |

**Repo structure**

```
sentrymesh/
├── sensor/            # Go: discovery (per-OS config paths), diffing, heartbeat
├── proxy/             # Go: MCP stdio + Streamable HTTP proxy, policy eval, tool-def pinning
├── ingest/            # Go: gRPC gateway, JetStream producer
├── workers/           # Go: dedup, enrichment, risk scoring
├── api/               # Go: REST/GraphQL for console + agent
├── mcp-server/        # remote MCP server with OAuth 2.1, scoped tools
├── analyst/           # LLM tool-calling agent
├── rag/               # Python: ingestion pipeline, embeddings, retrieval evals
├── web/               # React console
├── policies/          # Rego/Cedar + tests
├── attacks/           # malicious demo MCP servers + expected detections
├── sim/               # 100k-endpoint simulator
├── deploy/            # compose, helm
└── docs/              # adr/, threat-model.md, ai-dev-log.md, benchmarks.md
```

**Milestones**

| # | Milestone | Deliverable | Est. |
|---|-----------|-------------|------|
| M1 | Discovery + ingest | Sensor finds MCP configs for 3+ clients on macOS/Linux/Windows layouts; gRPC ingest → JetStream → Postgres inventory; simulator at 10k endpoints | 4 evenings |
| M2 | Inline proxy | stdio MCP proxy with Rego/Cedar allow/deny/approve, tool-def hash pinning, audit to ClickHouse; 3 attack servers blocked or detected | 4 evenings |
| M3 | Production-grade MCP server | Remote Streamable HTTP MCP server with OAuth 2.1, scoped tools, rate limit, audit; works from Claude Desktop/Code | 3 evenings |
| M4 | RAG + analyst | Advisory/registry ingestion → pgvector; analyst agent with tool calling; 40-question eval set | 3 evenings |
| S1 | Scale | 100k simulated endpoints, horizontal workers, published throughput and latency; chaos (kill a worker, NATS restart) | 1 week |
| S2 | Console | React inventory, risk detail, policy editor, approval queue; RBAC multi-tenant | 4–5 evenings |
| S3 | K8s + CI | Helm chart, GitHub Actions with integration + load-smoke tests | 3 evenings |

MVP (M1–M3) takes about 2 weeks of evenings and covers the MCP filter requirement early. M4 completes the Must list.

**Metrics to publish**
- Ingest throughput (events/s) and end-to-end lag p95 at 10k / 100k endpoints; cost per 1M events
- Proxy overhead per `tools/call`: p50/p99 latency added (target p99 < [5] ms)
- Attack suite: [N]/[N] malicious MCP behaviors detected or blocked; false positives on 50 benign popular MCP servers
- RAG: recall@5 and answer correctness on the eval set
- Analyst agent: tool-call success rate and task accuracy on 30 analyst questions
- MCP server: auth conformance checklist passed; requests/s under load

**Design decisions to be ready to defend**
1. **Inline proxy vs passive observation.** Blocking needs to sit in the path (latency, compatibility, and the fail-open vs fail-closed question). Discovery-only is safer to deploy. A staged rollout from observe to enforce.
2. **Where discovery happens.** Config-file parsing vs process inspection vs network observation. Coverage gaps (stdio servers launched ad hoc, remote MCP over HTTPS) and per-OS differences.
3. **Rug-pull defense.** Pin tool definitions by hash at approval time, re-prompt on change; the cost of pinning for legit updates.
4. **Telemetry economics.** Send diffs not snapshots, batching, idempotency keys, ClickHouse vs Postgres for audit, retention tiers.
5. **MCP server auth.** OAuth 2.1 + resource indicators vs API keys; why token passthrough is forbidden (confused deputy); scoping read vs action tools.

### 4.2 Side projects

- **MCP attack & defense lab** (weekend), covering #11/#14 depth: a write-up plus repo with 6 attack MCP servers (description poisoning, shadowing another server's tool, rug pull, output-based prompt injection, token theft via passthrough, excessive permissions). Each comes with a minimal defense and a test. Publish it as a blog post. Security hiring managers read these.
- **AI-assisted code review benchmark** (weekend), covering #7: take 10 tasks, generate solutions with an AI coding tool, and document defects found in review (correctness, concurrency, security). Write a reusable review checklist for AI-generated Go. It gives you a concrete answer to "how do you work with AI coding tools?"

### 4.3 Presenting it

- README outline: why AI agents on endpoints are a new attack surface → 60-second demo GIF (sensor discovers a poisoned MCP server, proxy blocks the exfil tool call, console shows an audit and risk explanation, Claude queries the fleet through your MCP server) → architecture → benchmarks → attack-suite table → ADRs → threat model
- Draft resume bullets:
  - Built a Go fleet-telemetry pipeline (gRPC → NATS JetStream → ClickHouse/Postgres) that discovers AI agents and MCP servers across **[100k]** simulated endpoints at **[X]k events/s** with p95 lag < **[Y]** s.
  - Designed an inline MCP governance proxy with Rego/Cedar policy and tool-definition pinning. It blocks **[N]/[N]** MCP attack classes (tool poisoning, rug pull, output injection) while adding < **[5]** ms p99 per tool call.
  - Shipped an OAuth 2.1–secured remote MCP server and a RAG-backed analyst agent (pgvector, LLM tool calling) that answers fleet-risk questions with **[Z]%** accuracy on a 30-question eval set.

## 5. Study plan

Ranked by priority × likely gap. Assumes about 8–10 hrs/week.

| Week | Focus (gap) | Resources | Output / checkpoint |
|------|-------------|-----------|---------------------|
| 1 | MCP spec in depth (#3, #15) | [MCP specification](https://modelcontextprotocol.io/specification) (architecture, transports, **authorization**, security best practices); official SDK READMEs (Go/TS/Python) | M1 + start M3 |
| 2 | MCP and agent security (#11, #14, #17) | MCP spec "Security Best Practices" page; OWASP Top 10 for LLM Applications; Invariant Labs' write-ups on MCP tool poisoning; Simon Willison on prompt injection and the "lethal trifecta" | M2 + attack lab |
| 3 | Fleet-scale ingestion (#1, #16) | *Designing Data-Intensive Applications* (Kleppmann), ch. 3, 5, 11; NATS JetStream docs; ClickHouse docs (MergeTree, TTL) | S1 numbers |
| 4 | RAG + tool-calling reliability (#2, #4) | Anthropic/OpenAI tool-use docs; pgvector README; Ragas docs for retrieval evals | M4 |
| 5 | Tanium domain + system design (#18) | [Tanium architecture datasheet](https://site.tanium.com/rs/790-QFJ-925/images/DS-Tanium-Architecture.pdf); Tanium Atlas, Guardian, and AgentSight announcements (§3) | 2 system design mocks |
| 6 | Coding drills + AI-assisted review (#7, #8) | LeetCode medium (graphs, recursion, heaps, intervals); the AI code-review side project | Mock coding ×2 |

## 6. Interview prep

### Likely rounds
Recruiter (30 min) → hiring manager (behavioral + background) → loop: coding ×1–2 (LeetCode medium, Go/Python), system design ×1 (endpoint-scale / monitoring), AI/MCP deep-dive (likely, given the posting), behavioral ×1. A presentation of past work is possible, and Sentrymesh is your presentation.

### Technical questions (derived from responsibilities)
- **MCP / tool calling**
  - Q: Walk me through an MCP server you've built and run in production. Transport, auth, scaling, failure handling?
  - Strong answer covers: stdio vs Streamable HTTP, session handling, OAuth 2.1 + resource indicators, tool scoping, input validation, rate limiting, observability per tool, versioning tool schemas.
  - Q: How would a malicious MCP server compromise an agent? How do you detect it from the endpoint?
  - Strong answer covers: tool-description poisoning, tool shadowing, rug pulls, output injection, over-broad permissions. Detection via config and definition hashing, behavior (unexpected network/file access), and reputation/RAG enrichment.
  - Q: What is the confused-deputy problem in MCP, and why is token passthrough banned?
- **Distributed systems at endpoint scale**
  - Q: 2M endpoints each report AI-agent inventory changes. Design ingestion so the console reflects changes within 30 s.
  - Strong answer covers: diffs, batching, partitioning by tenant/endpoint, idempotent upserts, backpressure, hot tenants, dedup, storage split (OLTP inventory vs OLAP events), what happens when a region fails.
  - Q: A policy update must reach every endpoint quickly and consistently. How?
  - Strong answer covers: versioned bundles, push vs pull, staged rollout, rollback, enforcement while offline.
- **RAG**
  - Q: Build a RAG system that explains why an MCP server is risky. How do you keep it from hallucinating risk?
  - Strong answer covers: grounding on structured signals first and LLM explanation second, citations, retrieval evals, freshness of advisory data.
- **AI-assisted development**
  - Q: Show us how you use AI coding tools. What has an AI tool gotten wrong in your code?
  - Strong answer covers: specific failure modes (subtle concurrency bugs, insecure defaults, invented APIs, over-broad error handling), your review checklist, tests as the contract.
  - Possible exercise: review a PR of AI-generated Go that has a race and an injection bug.
- **Troubleshooting**
  - Q: Console queries for one large tenant went from 200 ms to 8 s after a release. Debug it.

### System design prompts
- **Design AgentSight control:** enforce "only approved MCP servers may run and only approved tools may be called" across 1M heterogeneous endpoints, including offline machines. Hit: inline vs out-of-band, policy distribution, fail modes, user experience for developers, audit, staged rollout.
- **Design a monitoring service for endpoint health** (a reported Tanium prompt). Hit: collection, aggregation, alerting, storage tiers.
- **Expose Tanium actions to external AI clients safely** (like the Atlas MCP Server). Hit: auth, scopes, approval for destructive actions, rate limits, audit, prompt injection from endpoint data flowing back into the LLM.

### Behavioral (mapped to posting's values/responsibilities)
| Theme from posting | Question | Story to prepare (STAR) |
|--------------------|----------|-------------------------|
| Lead code reviews / set standards | A time you raised the engineering bar on a team. | Standards, tooling, or a review culture change |
| Mentor junior/mid engineers | Someone you grew; how? | Concrete mentee outcome |
| Fast-paced, changing environment | You built something whose requirements changed mid-flight. | Greenfield or 0→1 story |
| Collaborate with PM/UX on estimates | A time your estimate was badly wrong. | What you learned and changed |
| Production troubleshooting | The hardest bug you've fixed in prod. | Detection → hypothesis → fix → prevention |
| Ethics & integrity (security company) | A time you raised a security or privacy concern others wanted to skip. | Outcome |

### Questions to ask them
- Is this team building the control side of AgentSight? What's the target for enforcement: endpoint-side proxy, OS hooks, or network?
- How does AI Security data flow through the linear-chain architecture vs the cloud backend?
- Which languages and services does the AI Security backend use today?
- How do you measure detection quality for AI agents and MCP servers (false-positive budget)?
- How does the team use AI coding tools, and what guardrails do you have on AI-generated code?
- What does success look like in the first 6 months?

## 7. Resume & application tailoring

- **Keywords to mirror (from posting):** AI security, agentic AI, AI agents, endpoints, Model Context Protocol (MCP), MCP server, LLM integrations, tool calling, RAG, data pipelines, high-scale distributed systems, highly available, enterprise web applications, millions of users, Go, C++, Java, Python, AI coding assistants, code review, engineering standards, mentoring, SDLC, threat modeling, authentication/authorization, secure design, Docker, Kubernetes, CI/CD, automated testing, AWS/Azure/GCP.
- **Bullets to rewrite / emphasize:** Put any **production MCP** work first, with users, tools, and auth model. Then LLM tool calling at scale with reliability numbers, then distributed backend scale (endpoints, events/s, users). Name the AI coding tools you use and one way you've systematized reviewing their output. Surface any security product experience.
- **Cover note angle:** "AgentSight gives Tanium visibility into every agent and MCP server on the fleet. I want to build the control half. I've built a Go system that discovers MCP servers across 100k simulated endpoints, enforces policy inline on tool calls with tool-definition pinning against rug pulls, and exposes fleet data through an OAuth-secured MCP server."

## 8. Timeline & checklist

- [ ] Fill in "Your level" in §2 (or add a `profile.md` at the repo root so future guides are tailored)
- [ ] Confirm the three office locations, in-office cadence, and sponsorship (if relevant) with the recruiter
- [ ] M3 (production-style MCP server) done first or alongside M1, because it's the filter requirement
- [ ] M1–M3 pushed with README + demo GIF (2 weeks); the posting is already ~20 days old, so apply as soon as M3 is live
- [ ] MCP attack & defense lab published as a blog post
- [ ] Resume tailored with measured numbers
- [ ] Applied (date: …)
- [ ] Referral outreach (Tanium engineers on AI Security / Atlas / Guardian)
- [ ] Mock interviews: coding ×2 (LeetCode medium), system design ×1 (fleet-scale agent control), MCP deep-dive ×1, behavioral ×1
