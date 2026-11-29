# Applied AI Engineer II — Tanium

> Source: https://builtin.com/job/applied-ai-engineer-ii/12123620 · Captured: 2026-11-27 · Location: 2 unnamed locations, In-Office (HQ Bellevue, WA) · Level: Mid (3+ yrs) · Comp: $154k–$236k base + equity

> PERM ad check: **Not PERM**. No signals: no "foreign equivalent" or "progressive experience" wording, no ALL-CAPS labels, no street address, a round salary *range* (not a prevailing-wage figure), a normal application flow, and a team pitch ("small and nimble").

> **Related:** Tanium posted [Senior Software Engineer, AI Security](../tanium-senior-software-engineer-ai-security/guide.md) on the same day. The company research in §3 is shared. If you apply to both, one project can serve both roles (see §4.2).

## 1. Role snapshot

- **What the team does:** A small team builds AI agents and ML models into Tanium's platform. The most likely home is **Tanium Atlas**, the agentic layer, and its **background AI agents** that "continuously surface issues" and run alert-to-resolution workflows within operator-defined limits ([Black Hat 2026 release](https://www.tanium.com/press-releases/tanium-delivers-autonomous-security-at-black-hat-usa-2026)). The posting doesn't name the team, so confirm.
- **What this hire will do day to day:**
  - Build agents (LLM + tools over Tanium endpoint data) and the Go backends that serve them on Kubernetes
  - Train, fine-tune, and optimize models (PyTorch/TF) and agents for accuracy, latency, and cost
  - Own CI/CD for model and agent releases: evals as gates, versioning, rollout
  - Monitor production AI (quality, drift, latency, failures) and debug under pressure
  - Iterate directly with PM and customers on a product built "from scratch"
- **What they're really hiring for:** an **engineer first, ML second**. Strong Go + Kubernetes, who can ship and operate LLM agents *and* classic ML models in production, with tests and evals. It's a mid-level role, so depth in one language plus credible ML fundamentals matters more than research.
- **Red flags / open questions:**
  - Which team and product (Atlas agents, AgentSight, Guardian, autonomous endpoint management)?
  - How much is classic ML training vs LLM/agent engineering? The posting asks for both.
  - The "2 locations, In-Office" cities aren't named in the capture (HQ is Bellevue). Confirm the offices and cadence.
  - "Browser-side frameworks" appears in the traits list. Is there UI work?

## 2. Requirements matrix

| # | Requirement | Type | Priority | Your level (fill in) | Gap | Proof to show |
|---|-------------|------|----------|------------|-----|---------------|
| 1 | Design, build, and deploy AI agents for complex problems | Hard skill | Must (repeated) | | | Agent in production or a realistic demo with eval results |
| 2 | Backend systems for LLMs/agents: performance, scalability | System/scale | Must | | | Go service with concurrency, streaming, caching, load numbers |
| 3 | Expert in Go (preferred) / Python / Java | Hard skill | Must | | | Production Go code; idiomatic concurrency |
| 4 | Kubernetes | Hard skill | Must | | | Deployed and operated services on K8s |
| 5 | ML algorithms + TensorFlow/PyTorch | Hard skill | Must | | | Trained and evaluated a model; can explain the loss, metrics, and overfitting |
| 6 | LLMs, AI agents, NLP techniques | Domain | Must | | | Tool calling, RAG, embeddings, tokenization, classification |
| 7 | Optimize and fine-tune models and agents (perf, accuracy, efficiency) | Hard skill | Must | | | Fine-tune (LoRA or small transformer) with before/after metrics; quantization/latency wins |
| 8 | CI/CD for models and agents | Hard skill | Must | | | Pipeline with eval gates, model versioning, canary |
| 9 | Monitor and troubleshoot AI in production; debug under pressure | System/scale | Must (repeated) | | | Drift/quality dashboards; an incident story |
| 10 | Cloud (AWS/Azure/GCP) + containers | Hard skill | Must | | | Dockerized services on cloud |
| 11 | Automated testing mindset | Soft skill | Must | | | Test suites, including tests for non-deterministic AI behavior |
| 12 | Speed vs maintainability; communication; UX care | Soft skill | Must | | | Stories |
| 13 | Server-side + browser-side frameworks | Hard skill | Nice | | | A small UI on your project |
| 14 | Security domain data: endpoint telemetry, process trees, alerts, MITRE ATT&CK* | Domain | Strong | | | Project built on real security telemetry |
| 15 | Agent guardrails: bounded autonomy, operator approval, audit* | Domain | Strong | | | Policy limits + human approval in your agent |
| 16 | LLM evals and cost/latency tradeoffs (model routing, small models)* | Hard skill | Strong | | | Eval harness; cost-per-task table |

_Inferred (not stated) requirements are marked with *._

## 3. Company & team research

- **Product / tech context:** Tanium provides real-time endpoint visibility and control at enterprise scale, built on a peer-to-peer **linear-chain** architecture ([architecture datasheet](https://site.tanium.com/rs/790-QFJ-925/images/DS-Tanium-Architecture.pdf)). Its 2026 strategy is "autonomous IT/security" through **Tanium Atlas** (May 2026) ([Help Net Security](https://www.helpnetsecurity.com/2026/05/05/tanium-atlas-autonomous-operating-system/)).
- **Where agents and ML show up:**
  - **Background AI agents** that surface issues unprompted and run alert-to-resolution workflows within operator-defined limits, with after-the-fact review. Also the **Atlas MCP Server**, which exposes approved Tanium data and actions to Claude, Security Copilot, and others (Aug 2026) ([Help Net Security](https://www.helpnetsecurity.com/2026/08/04/tanium-expands-autonomous-security-across-ai-exposure-management-and-secops/)).
  - **Tanium Guardian**: detects AI tools, local LLMs, MCP servers, and model files on endpoints ([SecurityBrief](https://securitybrief.co.uk/story/tanium-adds-autonomous-ai-security-tools-across-platform)).
  - **AgentSight** (Nov 17, 2026): visibility into AI agents, models, and MCP servers fleet-wide ([press release](https://www.tanium.com/press-releases/tanium-launches-agentsight-to-observe-and-govern-ai-across-endpoints)).
- **Stack evidence:** The posting prefers Go, with Kubernetes, and either PyTorch or TensorFlow. There's no public engineering blog.
- **Interview process (reported):** Recruiter → hiring manager (behavioral) → loop of about 3–4 hours: LeetCode-medium coding, system design (one report: "monitoring service"), and behavioral. Sometimes a presentation. Average about 27 days ([Glassdoor](https://www.glassdoor.com/Interview/Tanium-Interview-E952409-RVW99523134.htm), [older report](https://www.glassdoor.com/Interview/Tanium-Interview-E952409-RVW23199077.htm)). For an applied AI role, expect an ML fundamentals or agent-design conversation too.
- **Recent news:** A burst of agentic launches in 2026 (Atlas → background agents → AgentSight), and several AI roles posted the same day. They're building out the AI org.

## 4. Proposed project

### 4.1 Flagship: **Triage Runner**, a bounded background agent for endpoint alert triage

**Pitch:** A Go service on Kubernetes runs a **background LLM agent** that picks up endpoint security alerts. It investigates them with tools (process tree, network connections, file reputation, similar past alerts), calls a **fine-tuned PyTorch classifier** for fast command-line maliciousness scoring, and produces a verdict with evidence. Any remediation it proposes stays within operator-defined limits and requires approval. Every model and agent change ships through CI/CD with eval gates, and production quality, drift, latency, and cost are monitored. It's a small version of Atlas's "alert-to-resolution within limits".

**Requirement coverage**

| Requirement | Where the project proves it |
|-------------|-----------------------------|
| #1 AI agents | Triage agent: plan → tool calls → verdict (benign / suspicious / malicious + MITRE technique + evidence) → optional remediation proposal |
| #2 Backend for LLMs/agents | Go `agentd`: job queue consumer, concurrent agent runs with bounded workers, tool-call timeouts and retries, streaming status, LLM response caching, provider fallback; load-tested |
| #3 Go | Agent runtime, tool servers, API in Go; Python only for training |
| #4 Kubernetes | Helm chart: `agentd` (HPA on queue depth), `model-server` (classifier), Postgres, NATS; kind locally, EKS optional |
| #5 ML + PyTorch | Command-line classifier: TF-IDF + logistic regression baseline, then a fine-tuned small transformer (e.g. DistilBERT/CodeBERT-class) in PyTorch, with PR-AUC and a confusion matrix |
| #6 LLMs / NLP | Tokenization of command lines, embeddings for "similar past alerts" retrieval, LLM tool calling, structured output |
| #7 Optimize / fine-tune | Fine-tune vs baseline; ONNX export + INT8 quantization with a latency/accuracy table; agent prompt and tool optimization measured on the eval set; small vs large LLM routing |
| #8 CI/CD for models + agents | GitHub Actions: unit tests → model training job → eval gate (PR-AUC ≥ threshold) → register model version → build image → deploy; agent eval suite gates prompt/tool changes; canary by traffic % |
| #9 Monitor / troubleshoot | OTel + Prometheus/Grafana: agent success rate, tool error rate, verdict distribution drift, classifier score drift (PSI), p95 latency, tokens/$ per alert; runbook + 2 game-day postmortems |
| #10 Cloud + containers | Docker images; optional EKS/GKE deploy via Terraform |
| #11 Automated testing | Go table-driven tests; golden-trace tests for agent tool sequences with a mocked LLM; property tests for parsers; eval suite as regression tests |
| #13 Browser-side | Small React (or HTMX) triage console: alert → agent trace → verdict → approve/reject remediation |
| #14 Security data | Built on public Sysmon/Windows event datasets (e.g. [OTRF Security-Datasets](https://github.com/OTRF/Security-Datasets)) labeled with ATT&CK techniques |
| #15 Bounded autonomy | Policy file of allowed actions per severity (e.g. may isolate a test-group endpoint, never delete); human approval queue; full audit trail |
| #16 Evals / cost | 150-alert labeled eval set; accuracy, false-negative rate, cost and latency per alert by model route |

**Architecture**

```
 Alert source (replayed Sysmon/EDR events) ──► NATS (alerts.*)
                                                  │
                                    ┌─────────────▼──────────────┐
                                    │ agentd (Go, K8s, HPA)      │
                                    │  bounded worker pool       │
                                    │  LLM client (cache, retry, │
                                    │   fallback, token budget)  │
                                    │  tools:                    │
                                    │   ├ process_tree(host,pid) │──► telemetry store (Postgres/ClickHouse)
                                    │   ├ net_conns(host)        │
                                    │   ├ similar_alerts(text)   │──► pgvector (embeddings)
                                    │   ├ score_cmdline(cmd)     │──► model-server (ONNX/TorchServe, K8s)
                                    │   └ propose_action(...)    │──► policy check ─► approval queue
                                    └─────────────┬──────────────┘
                                                  ▼
                             verdicts + traces ─► Postgres ─► Triage console (React)
     OTel ─► Prometheus/Grafana: success, drift (PSI), latency, $ per alert
 CI/CD: train ─► eval gate ─► model registry (MLflow) ─► image ─► Helm ─► canary
```

**Tech choices**

| Choice | Why (tied to posting) |
|--------|----------------------|
| Go agent runtime (no framework, or a thin one) | "Golang (preferred)", "backend systems for LLMs and AI agents". Shows you understand the agent loop, not just a library |
| PyTorch fine-tuned classifier + ONNX | "ML algorithms and frameworks such as PyTorch", "optimize and fine-tune models" |
| Kubernetes + Helm, HPA on queue depth | "Experience with Kubernetes"; background agents are queue workers |
| MLflow model registry | Versioned models for "CI/CD for AI model deployment" |
| Eval suites in CI | "Believes in automated tests" applied to non-deterministic systems |
| Policy file + approval queue | Mirrors Atlas's "within operator-defined limits" |
| Public Sysmon / ATT&CK datasets | Tanium's domain is endpoint security data |

**Repo structure**

```
triage-runner/
├── agentd/            # Go: queue consumer, agent loop, LLM client, tools, policy
├── model/             # Python: data prep, baseline, fine-tune, export ONNX, eval
├── model-server/      # serving (ONNX Runtime in Go or Python), Dockerfile
├── data/              # dataset loaders, labeling scripts, alert replayer
├── evals/             # labeled alerts, golden traces, runners, thresholds
├── web/               # triage console
├── deploy/            # helm/, kind config, optional terraform/
├── observability/     # dashboards, alerts, drift job
├── docs/              # adr/, runbook.md, incidents/, model-card.md
└── .github/workflows/ # test, train+eval-gate, build, deploy
```

**Milestones**

| # | Milestone | Deliverable | Est. |
|---|-----------|-------------|------|
| M1 | Data + classifier | Dataset prep from OTRF/Sysmon; baseline TF-IDF+LR; fine-tuned small transformer; PR-AUC report; ONNX export | 4 evenings |
| M2 | Agent MVP | Go `agentd` with 4 tools, structured verdict output, alert replayer, 50-alert eval set with accuracy | 4 evenings |
| M3 | Ship it | Helm on kind (agentd, model-server, Postgres, NATS); GitHub Actions with tests + eval gates; OTel dashboards | 4 evenings |
| S1 | Optimize | INT8 quantization table; LLM routing (small vs large) with cost/accuracy; prompt/tool iteration log with eval deltas | 3 evenings |
| S2 | Bounded autonomy + UI | Policy-limited remediation proposals, approval queue, triage console | 4 evenings |
| S3 | Ops | Drift detection (PSI) job, canary rollout, 2 game-day postmortems (LLM outage → fallback; model drift → alert) | 3 evenings |

MVP (M1–M3) takes about 2 weeks of evenings.

**Metrics to publish**
- Classifier: PR-AUC and recall at 1% FPR, baseline vs fine-tuned; p50/p99 inference latency FP32 vs INT8; model size
- Agent: verdict accuracy and false-negative rate on the labeled eval set; mean tool calls per alert; p95 time-to-verdict
- Cost: $ per 1k alerts by model route; % alerts resolved by the cheap path
- Backend: alerts/min sustained with N replicas; behavior under LLM provider outage
- CI: eval-gate catches (a deliberately degraded prompt/model blocked)

**Design decisions to be ready to defend**
1. **ML classifier + LLM agent vs LLM-only.** Cost, latency, determinism, and explainability. Where each wins; the classifier as a cheap first pass.
2. **Framework vs hand-rolled agent loop in Go.** Control over retries, timeouts, and token budgets vs speed of development.
3. **Evaluating a non-deterministic agent.** Golden traces vs outcome-only metrics, LLM-as-judge risks, eval set size, and preventing overfitting to it.
4. **Bounded autonomy.** Which actions an agent may take alone; policy outside the LLM; approval UX.
5. **Drift and retraining triggers.** PSI on scores vs label-delayed quality metrics; when to retrain vs roll back.

### 4.2 Side projects

- **If also applying to the AI Security role:** add a thin MCP server to Triage Runner that exposes `get_alert`, `explain_verdict`, and `propose_action` to Claude over Streamable HTTP with OAuth. That reuses the work for the Senior AI Security posting's "MCP server in production" requirement (see [that guide](../tanium-senior-software-engineer-ai-security/guide.md) §4).
- **ML fundamentals refresher notebook** (weekend), covering #5: implement logistic regression, a small MLP, and attention from scratch in PyTorch on the same command-line data. Write down the bias/variance, class imbalance, and calibration lessons. Mid-level applied roles often probe fundamentals.

### 4.3 Presenting it

- README outline: problem (alert fatigue, bounded autonomous triage) → demo GIF (alert arrives → agent trace → verdict with ATT&CK technique → approval) → architecture → model and agent eval tables → cost/latency table → design decisions → runbook
- Draft resume bullets:
  - Built a Go background agent on Kubernetes that triages endpoint security alerts using LLM tool calling and a fine-tuned PyTorch classifier. It reaches **[X]%** verdict accuracy with **[Y]%** false negatives at **$[Z]** per 1k alerts.
  - Fine-tuned and INT8-quantized a transformer command-line classifier (PR-AUC **[a]** → **[b]**), cutting p99 inference latency by **[N]%** at < **[1]** pt accuracy loss.
  - Shipped CI/CD for models and agents with eval gates, an MLflow registry, canary rollout, and drift monitoring, which blocked **[k]** regressions before release.

## 5. Study plan

Ranked by priority × likely gap. Assumes about 8–10 hrs/week.

| Week | Focus (gap) | Resources | Output / checkpoint |
|------|-------------|-----------|---------------------|
| 1 | PyTorch fine-tuning + NLP (#5, #6, #7) | PyTorch tutorials; Hugging Face Transformers course (fine-tuning chapter); scikit-learn docs (baselines, metrics, calibration) | M1 |
| 2 | Agent engineering in Go (#1, #2, #3) | Anthropic tool-use docs; *Concurrency in Go* (Cox-Buday); Go blog on context and pipelines | M2 |
| 3 | K8s + MLOps CI/CD (#4, #8) | Kubernetes docs (Deployments, HPA, probes); Helm docs; MLflow docs (model registry); ONNX Runtime docs | M3 |
| 4 | Production monitoring + evals (#9, #16) | *Designing Machine Learning Systems* (Chip Huyen), ch. 8 (distribution shift and monitoring); OpenTelemetry docs | S1 + S3 |
| 5 | Security domain (#14) | MITRE ATT&CK (attack.mitre.org), Sysmon docs, OTRF Security-Datasets; Tanium Atlas/AgentSight announcements | Labeled eval set extended |
| 6 | Interview drills | LeetCode medium (Go), ML fundamentals Q&A, agent system design mocks | 2 mocks |

## 6. Interview prep

### Likely rounds
Recruiter → hiring manager (background + behavioral) → loop: coding (LeetCode medium; Go if you can), ML/AI fundamentals + agent design, system design (backend for agents, or a monitoring service), behavioral.

### Technical questions (derived from responsibilities)
- **Agents**
  - Q: Design an agent that investigates a suspicious-process alert. What tools does it need, and how do you stop it looping or going off the rails?
  - Strong answer covers: tool design (narrow, typed), max steps and token budget, timeouts, structured output, a policy layer for actions, human approval, traces for debugging.
  - Q: Your agent's accuracy dropped after a model provider update. How do you find out and respond?
  - Strong answer covers: pinned model versions, eval suite in CI and nightly, canary, comparing traces before and after, fallback.
- **ML fundamentals**
  - Q: You have 0.5% positives. Which metric and why? How do you pick a threshold?
  - Strong answer covers: PR-AUC, recall at fixed FPR, cost-weighted thresholds, calibration.
  - Q: Fine-tuning vs prompting vs RAG for classifying command lines. When does each make sense?
  - Q: Explain overfitting in your fine-tune and how you detected it.
  - Q: What does quantization trade away, and how do you validate it's safe?
- **Backend for LLMs**
  - Q: 10k alerts arrive in a burst and the LLM API rate-limits you. Design the backend.
  - Strong answer covers: queue + bounded concurrency, prioritization by severity, token-bucket per provider, retries with jitter, caching, degrading to the classifier-only path, backpressure metrics.
- **Go / K8s**
  - Q: Implement a worker pool with per-job timeout and graceful shutdown in Go (context cancellation, `errgroup`).
  - Q: The pod OOMKills only under load. How do you debug it?
- **Production debugging**
  - Q: The agent shows 30% tool errors after a deploy, but only for Linux endpoints. Walk through it.

### System design prompts
- **Backend platform for background AI agents across thousands of customers.** Cover: multi-tenant job scheduling, isolation, LLM provider abstraction, cost controls, observability, eval-gated releases.
- **Model serving + retraining loop for an endpoint threat classifier.** Cover: feature/label pipeline, registry, canary, drift detection, rollback.
- **Monitoring service for endpoint health** (a reported Tanium prompt). Cover: collection, aggregation, alerting, storage.

### Behavioral (mapped to posting's values/responsibilities)
| Theme from posting | Question | Story to prepare (STAR) |
|--------------------|----------|-------------------------|
| Rapid development vs maintainability | A time you chose to ship fast. What debt did you take on and how did you pay it down? | Concrete tradeoff |
| Debugging production under pressure | Your hardest production incident. | Timeline and fix |
| Automated tests | How do you test something non-deterministic like an LLM agent? | Your eval approach |
| Iterate with PM and customers | A time customer feedback changed what you built. | Outcome |
| Keep up with AI advances | A new technique you adopted, and one you rejected. | Judgment |
| Detail-oriented / UX | A small UX detail you fought for. | Impact |

### Questions to ask them
- Which product does this team build: Atlas background agents, AgentSight, or something else?
- How split is the work between LLM agents and trained ML models?
- How do you evaluate agent quality before release, and who owns the eval sets?
- How do agents access endpoint data at scale (through the linear-chain platform or a cloud data store)?
- What does on-call look like for AI features?
- Language mix: is the agent backend Go?

## 7. Resume & application tailoring

- **Keywords to mirror (from posting):** AI agents, ML models, LLMs, NLP, backend systems for LLMs, high performance, scalability, fine-tune, optimize, CI/CD for AI models, monitor and troubleshoot AI in production, Golang, Python, Java, Kubernetes, PyTorch, TensorFlow, AWS/Azure/GCP, containerization, automated testing, production debugging, cross-functional, customers.
- **Bullets to rewrite / emphasize:** Lead with agents or models you **deployed and operated**, not prototypes. Put Go and Kubernetes in the first bullets. Include one bullet showing a fine-tune or optimization with before/after numbers. Show tests and evals.
- **Cover note angle:** "Tanium's Atlas background agents run alert-to-resolution within operator limits. I built a small version: a Go agent on Kubernetes that triages endpoint alerts with tool calling and a fine-tuned PyTorch classifier, shipped through eval-gated CI/CD and monitored for drift and cost."

## 8. Timeline & checklist

- [ ] Fill in "Your level" in §2 (or add a `profile.md` at the repo root so future guides are tailored)
- [ ] Decide whether to apply to both Tanium roles. If so, build Triage Runner + the MCP add-on and tailor two resumes.
- [ ] Confirm the office locations and team (Atlas vs AgentSight) with the recruiter
- [ ] M1–M3 done and pushed (about 2 weeks); the posting is ~20 days old, so apply when M2 is demoable
- [ ] Resume tailored with measured numbers
- [ ] Applied (date: …)
- [ ] Referral outreach (Tanium engineers on Atlas / AI teams)
- [ ] Mock interviews: coding ×2 (Go, LeetCode medium), ML fundamentals ×1, agent/system design ×1, behavioral ×1
