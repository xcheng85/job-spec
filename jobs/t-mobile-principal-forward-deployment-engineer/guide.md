# Principal Forward Deployment Engineer — T-Mobile

> Source: https://builtin.com/job/principal-forward-deployment-engineer/12320074 ([T-Mobile careers, REQ378305](https://careers.t-mobile.com/principal-forward-deployment-engineer/job/180664EC69371CA17D245FB64A47D5D3)) · Captured: 2026-11-28 · Location: Frisco, TX, in-office; travel required (the req also appears for Bellevue WA and Washington DC on aggregators) · Level: Principal IC; reports to the Sr Manager/Sr Director, Agentic Automation & FDE · Comp: national base **$164,500–$296,700**; total target cash **$197,400–$356,040**; plus annual stock grant + ESPP · Posted 2026-11-18, listing valid through 2026-12-18

> PERM ad check: **Not PERM**. No PERM signals: the posting has a published pay range (not a dollar-exact wage), a team pitch, a reporting line, preferred skills, an ATS req, and multi-hub distribution.

## 1. Role snapshot

- **What the team does:** T-Mobile's **Forward Deployment Engineering (FDE) practice**, inside **Agentic Automation & FDE**, **embeds engineers directly in business units** (care, retail, billing, network ops, supply chain…) to ship **production agentic AI**. Related postings show **FDE pods** across domains led by a Sr Manager, Senior FDEs driving net-new agentic delivery, and a commercial track (Kinetic Edge AI / Physical AI). This **principal is the practice's technical anchor**: shared foundations, standards, the hardest problems, and portfolio advice. The company context is very AI-forward. **IntentCX** with OpenAI (announced 2024) targets intent-driven, proactive care. T-Mobile has reported AI agents handling about 40% of customer contacts, about 55% fewer human-handled care calls, and a goal of 75% by end of 2027. It has also won TM Forum awards for an **Agentic NOC** (AI-native network operations) and given Gartner talks on "human-led, agent-operated development."
- **What this hire will actually do day to day:**
  - Set the **reference architecture** for agentic delivery (orchestration, tools, RAG, evals, guardrails, observability, cost) and keep it current as models and tooling change.
  - Build and maintain **shared foundations**: libraries, templates, platform integrations. Generalize wins from one domain to others.
  - Parachute into the **hardest engagements** (complex multi-agent flows, hallucination at scale, latency/cost blowups, messy data integration) and write production Python.
  - Review architecture and code across pods, calibrate standards among senior engineers, and help set the hiring bar.
  - Advise leadership on **which problems are worth solving**, capacity allocation, and **validated ROI**, and raise concerns early.
  - Bake **CPNI/PII** privacy and security into every solution.
- **What they're really hiring for:** (1) **A proven agentic-AI builder (3+ yrs LLM in prod, 2+ yrs agents) with measurable business outcomes.** Success is judged on **validated ROI**, not output. (2) **A practice-level technical leader**: standards, reusable foundations, and portfolio judgment that make a whole FDE org faster.
- **Red flags / open questions:**
  - "Validated ROI across the FDE portfolio" is the performance measure. Ask how ROI is validated (holdouts? finance sign-off?) and what baseline exists.
  - Ask about the relationship to central AI platform teams (IntentCX, AI platform, data platform). What does FDE build vs. consume?
  - In-office plus travel: ask how often and where (embedded engagements at other hubs?).
  - "Highly desired: current or recent FDE experience in the startup ecosystem." If you haven't held that title, frame your embedded or customer-facing delivery experience explicitly.
  - Ask about the model/vendor mix (OpenAI via IntentCX, AWS Bedrock, others) and governance for CPNI data with external models.

## 2. Requirements matrix

_No `profile.md` / `resume.md` was found, so "Your level" and "Gap" are left for you to fill in. Add a `profile.md` at the repo root and re-run to get a tailored analysis._

| # | Requirement | Type | Priority | Your level (fill in) | Gap | Proof to show |
|---|-------------|------|----------|------------|-----|---------------|
| 1 | 7–10+ yrs production engineering; **3+ yrs LLM systems in prod; 2+ yrs agentic/multi-agent** | credential | Must | | | Timeline with named production LLM/agent systems |
| 2 | **AI solutions that measurably improved a business outcome** | system | Must (core) | | | Before/after business metric (containment, AHT, revenue, cost) with how it was validated |
| 3 | Set technical direction: standards others follow, guide others' architecture, develop engineers | soft/system | Must (core) | | | Standards/reference architecture you authored and teams adopted |
| 4 | **Production Python** (+ Go, TypeScript, or Java) | hard | Must | | | Typed, tested Python services/libraries; a second language in prod |
| 5 | **LLM system architecture**: RAG, prompt engineering, agent orchestration, **hallucination mitigation at scale** | hard | Must (core) | | | Multi-agent system with grounding checks and measured hallucination rate |
| 6 | **Data engineering & integration** | hard | Must | | | Pipelines feeding agents from enterprise systems (APIs, warehouses, events) |
| 7 | **Cloud-native + MLOps**: AWS, Docker, Kubernetes, CI/CD, vector DBs, observability | hard | Must | | | EKS/ECS deployment, eval-gated CI/CD, tracing, vector store ops |
| 8 | **Organizational technical leadership** | soft | Must | | | Cross-team influence; review/calibration practices you ran |
| 9 | **Technical & portfolio judgment**: which problems are worth solving; capacity; ROI | soft | Must (core) | | | A use case you killed or reprioritized based on expected ROI |
| 10 | **Data security & privacy: CPNI, PII** | domain | Must | | | Design that enforces authentication-before-CPNI, minimization, redaction, audit |
| 11 | Shared foundations; generalize across domains | system | Must (resp.) | | | A library/template reused by several teams, with time-to-delivery reduction |
| 12 | Delivery consistency across domains; step into engagements | system | Must (resp.) | | | Playbooks, checklists, rescue stories |
| 13 | Review architecture/code across domains; calibrate seniors; hiring bar | soft | Must (resp.) | | | Review rubric; interview loop you designed |
| 14 | Keep cost, performance, reliability in view | system | Must (resp.) | | | $/interaction, p95 latency, availability numbers you improved |
| 15 | BS CS or equivalent; MS preferred | credential | Must / Strong | | | Resume |
| 16 | **Current/recent FDE at a high-growth AI startup**; customer-facing delivery | credential | Strong ("Highly Desired") | | | Embedded/solutions engineering roles; customer outcomes |
| 17 | Stakeholders from frontline operators to C-suite | soft | Strong | | | Exec readout + frontline adoption story |
| 18 | **Telecom domain** (care, retail, billing, network ops, supply chain) | domain | Strong | | | Any telecom project; vocabulary (MSISDN, BAN, CDR, porting, NOC alarms) |
| 19 | Applied ML & data science | hard | Strong | | | Classical ML where it beat LLMs (intent classification, forecasting) |
| 20 | **Conversational AI, intelligent automation, RPA** | hard | Strong | | | Chat/voice bot or RPA program you modernized with agents |
| 21 | Regulated data (CPNI, PII, PCI, HIPAA) | domain | Strong | | | Compliance controls you implemented |
| 22 | Hiring & technical assessment | soft | Strong | | | Take-home/rubric you designed |
| 23 | NLP, embeddings, transformers, foundation models depth | hard | Strong | | | Fine-tuning/embedding work; can explain internals |
| 24* | Agent evaluation at scale (trajectory + outcome evals, online A/B, holdouts for ROI) | system | Must (inferred: "validated ROI") | | | Eval harness + experiment design that proved ROI |
| 25* | Human handoff and agent-assist patterns in care (escalation, context transfer) | domain | Strong (inferred: care automation at T-Mobile) | | | Seamless bot→agent handoff with a summary |
| 26* | Model/vendor portability (OpenAI, Bedrock, open-weight) and cost routing | system | Strong (inferred: "landscape evolves") | | | Provider abstraction + routing benchmark |

_Inferred (not stated) requirements are marked with *._

## 3. Company & team research

- **Product / tech context:** T-Mobile has made AI central to care and operations. **IntentCX** with OpenAI (2024) uses real-time data to understand intent, predict needs, and act autonomously with consent. T-Mobile has publicly reported AI agents handling about **40% of customer contacts**, **about 55% fewer human-handled care calls**, a target of **75% reduction by end of 2027**, and voice AI handling about half of care calls (200K+ AI interactions per day per one report; dates of these figures aren't confirmed). On the network side, it won TM Forum awards for **Agentic NOC / AI-native operations**. The **FDE practice** (per recruiting material) embeds pods in business units, with a Sr Manager over multiple pods, Senior FDEs, and a commercial track (Kinetic Edge AI / Physical AI). T-Mobile leaders have presented on "human-led, agent-operated development" (Gartner CIO).
- **Stack evidence:** This posting: Python (+Go/TS/Java), RAG, agent orchestration, AWS primary, Docker, Kubernetes, CI/CD, vector DBs, observability, CPNI/PII governance. Related T-Mobile Principal AI postings emphasize intent-driven care automation, RAG/vector retrieval, agentic design, and LLM evaluation frameworks. OpenAI is a strategic model partner (IntentCX).
- **Interview process (reported):** Sparse. A Sr SWE report: recruiter → **panel with 3 principal engineers** (decision questions on languages/frameworks, then deep dives into your experience) → manager round. An AI SWE report mentions AI, ETL/data pipelines, resume deep dive, and behavioral questions. For this principal FDE role, expect **architecture deep dives on your agent systems, a case-style "should we build this?" portfolio discussion, a live design for a telecom use case, a code review or hands-on exercise, and leadership/influence rounds**.
- **Recent news worth mentioning:** IntentCX progress and care automation metrics; TM Forum Agentic NOC awards; the FDE practice build-out (Sr Manager, Senior, and commercial FDE roles posted alongside this one).
- Sources: [T-Mobile careers: this req](https://careers.t-mobile.com/principal-forward-deployment-engineer/job/180664EC69371CA17D245FB64A47D5D3) · [Sr Manager, FDE](https://careers.t-mobile.com/sr-manager-forward-deployment-engineer/job/7598BCF44B8ED751EA70F73227446893) · [Sr Engineer, Commercial AI FDE](https://builtinlondon.uk/job/sr-engineer-commercial-ai-forward-deployment/11685954) · [T-Mobile: IntentCX with OpenAI](https://www.t-mobile.com/news/business/t-mobile-launches-intentcx-with-openai) · [Fierce Network: T-Mobile AI wins at DT investor event](https://www.fierce-network.com/wireless/t-mobile-showcases-ai-wins-dts-investor-event) · [Entrepreneur: half of calls handled by AI](https://www.entrepreneur.com/business-news/t-mobile-director-says-half-t-mobile-customer-calls-ai) · [T-Mobile: TM Forum AI-native network awards](https://www.t-mobile.com/news/network/t-mobile-wins-two-tm-forum-awards-for-ai-native-network-innovation) · [Gartner: human-led, agent-operated development](https://www.gartner.com/en/conferences/na/cio-us-east/sessions/detail/4517132-Executive-Story-Executive-Story-T-Mobiles-Path-to-Human-Led-Agent-Operated-Development) · [T-Mobile Principal AI Engineer posting](https://careers.t-mobile.com/principal-ai-engineer/job/D4CCC7BEB28BB7F01A29C287E679FA32) · Glassdoor T-Mobile interview reviews ([1](https://www.glassdoor.ie/Interview/T-Mobile-Interview-E9302-RVW99082654.htm), [2](https://www.glassdoor.ie/Interview/T-Mobile-Interview-E9302-RVW101430075.htm)) · related guide in this repo: [AT&T Principal AI Agent Engineer](../att-principal-ai-agent-engineer/guide.md)

## 4. Proposed project

### 4.1 Flagship: **Basecamp**, an FDE foundation kit proven on two telecom engagements with validated ROI

**Pitch:** The principal's job is building the foundations that make every FDE pod faster, so the flagship is **the foundation itself, proven in two domains**.
- **`basecamp` (shared foundations):** a Python package + engagement template with orchestration patterns, a tool/connector SDK, grounded RAG with hallucination checks, a **CPNI/PII policy layer**, an eval harness (offline + online), tracing/cost telemetry, and an **ROI measurement kit**.
- **Engagement 1, Care:** a multi-agent **billing-dispute & plan-change agent** over synthetic telecom data. It enforces **customer authentication before any CPNI disclosure**, gets explicit consent for account changes, and hands off to a human with a summary.
- **Engagement 2, Network ops:** a **NOC alarm-triage agent** (correlate alarms, query topology/outage data, propose a runbook action for approval). It's built on the same foundations in a fraction of the time, which proves generalization.

Headline claims: **Engagement 2 stood up in X hours vs. Y days for engagement 1; care containment Z% at a hallucination rate under H%; 0 CPNI disclosures without authentication in a red-team suite; a modeled $/contact saving with a holdout-validated lift.**

**Requirement coverage**

| Requirement | Where the project proves it |
|-------------|-----------------------------|
| #3, #11, #12 Technical direction, shared foundations, delivery consistency | `basecamp/` package + `cookiecutter` engagement template + `STANDARDS.md` (reference architecture, review checklist, definition of done incl. evals and privacy). Engagement 2 built from the template, with time-to-first-demo measured |
| #5 LLM architecture + hallucination mitigation | LangGraph (or custom) supervisor + specialist agents (triage, billing, plan, tech support). Hybrid RAG over plan/policy docs. **Grounding verifier** (claim → evidence check), constrained tool outputs for numbers (bill amounts come from tools, never free text), abstain + handoff on low confidence. Hallucination rate measured |
| #10, #21 CPNI/PII | `basecamp.privacy`: data classification tags on tool outputs; a **policy engine** that blocks CPNI fields until an authentication step passes (PIN/OTP simulation); PII redaction before model calls and in logs; data minimization per tool; consent capture for changes; audit log; retention policy. Red-team suite (social engineering, prompt injection to leak another line's data) |
| #6 Data engineering & integration | Synthetic telecom dataset (accounts/BANs, lines, plans, bills, CDR usage, payments, network sites, alarms) generated → **DuckDB/dbt** models (or AWS Glue + Athena) → curated views exposed via typed connectors; event stream for alarms (Kinesis or Redpanda) |
| #7 Cloud-native + MLOps | AWS: EKS (or ECS) for agent services, **Bedrock + OpenAI** via a provider interface, pgvector or OpenSearch for retrieval, Secrets Manager, CloudWatch/X-Ray via OpenTelemetry. GitHub Actions with **eval gates** (containment/accuracy/hallucination/privacy thresholds), image scanning, CDK/Terraform |
| #2, #9, #24 Business outcomes, ROI, portfolio judgment | `basecamp.roi`: contact-level outcome logging (contained, transferred, resolved, repeat contact within 7 days), cost per interaction (tokens + infra), **holdout/A-B framework** with power calculation, ROI model (AHT × volume × cost/min vs. run cost). `docs/portfolio-scorecard.md` scoring 8 candidate telecom use cases on value, feasibility, risk, and data readiness |
| #14, #26 Cost, performance, reliability, model portability | Model routing (small model for triage, large for complex reasoning) with a cost/quality table; caching; timeouts/fallbacks; p95 latency budget; provider swap test |
| #4 Python + second language | Python core; a **TypeScript** operator console (agent-assist view showing context, citations, handoff summary) or a **Go** connector service for high-throughput alarm ingestion |
| #20, #25 Conversational AI + handoff | Chat channel + optional voice front end (stretch); bot→human handoff with structured summary and sentiment; agent-assist mode |
| #13, #22 Reviews, calibration, hiring | `docs/review-rubric.md` + `docs/fde-assessment/` (take-home + scoring rubric). See side project 2 |
| #18 Telecom domain | Billing disputes, plan changes, roaming charges, network outages; `docs/telecom-primer.md` |
| #1, #8, #15, #16, #17 | Covered elsewhere: resume and behavioral stories (FDE experience, exec/frontline stakeholders) |

**Architecture**

```
                ┌──────────────────────────── basecamp (shared foundations) ───────────────────────────┐
                │ orchestration patterns · tool/connector SDK · grounded RAG + verifier · model router   │
                │ privacy: classification · auth-gated CPNI policy · PII redaction · consent · audit     │
                │ evals: offline suites · trajectory checks · red-team · CI gates                        │
                │ telemetry: OTel traces · tokens/$ · latency · outcomes   roi: holdouts · ROI model     │
                │ cookiecutter engagement template · STANDARDS.md · review rubric                         │
                └───────────────▲───────────────────────────────────────────────▲──────────────────────┘
                                │ imports                                       │ imports
   Engagement 1: CARE                                         Engagement 2: NETWORK OPS
   chat (± voice) → supervisor ─┬─ auth agent (PIN/OTP)       alarm stream (Kinesis/Redpanda) → triage agent
                                ├─ billing agent ─ tools: bill, usage(CDR), payments       ├─ correlate alarms (topology)
                                ├─ plan agent ─ tools: catalog, eligibility, change(consent) ├─ outage/history RAG
                                └─ handoff → human console (TS) w/ summary + citations     └─ propose runbook → human approve
                                │                                                           │
                 policy engine blocks CPNI until authenticated · PII redaction before model calls · audit log
                                │
      data layer: synthetic BAN/lines/plans/bills/CDR/payments/sites/alarms → dbt/DuckDB (or Glue/Athena) → connectors
      models: Bedrock + OpenAI via router · retrieval: pgvector/OpenSearch
      AWS: EKS/ECS · Secrets Manager · CloudWatch/X-Ray · CDK/Terraform · GitHub Actions (eval + privacy gates)
      outcomes → ROI dashboard (containment, repeat-contact, $/contact, holdout lift)
```

**Tech choices**

| Choice | Why (tied to posting) |
|--------|----------------------|
| Python package + cookiecutter template | "Build and maintain the shared technical foundations … Generalize what works" |
| LangGraph (behind basecamp interfaces) | "agent orchestration"; portability as tools evolve |
| Bedrock + OpenAI via router | "AWS primary"; T-Mobile's OpenAI partnership; "landscape evolves" |
| pgvector or OpenSearch | "vector databases" |
| dbt + DuckDB (or Glue/Athena) | "Data Engineering & Integration" |
| Policy engine for CPNI + PII redaction (Presidio or similar) | "CPNI and PII … T-Mobile data governance" |
| OpenTelemetry → CloudWatch/X-Ray | "observability"; cost and latency telemetry |
| Eval harness + red-team + CI gates | "hallucination mitigation at scale"; delivery consistency |
| ROI kit with holdouts | "Performance is measured on validated ROI" |
| TypeScript console or Go connector | "proficiency in Go, TypeScript, or Java" |
| EKS/ECS + CDK/Terraform | "Cloud-Native Deployment & MLOps … Kubernetes, CI/CD" |

**Repo structure**

```
basecamp/
├── packages/basecamp/            # shared foundations (pip-installable)
│   ├── orchestration/ tools/ rag/ verify/ router/
│   ├── privacy/                  # classification, cpni_policy, redaction, consent, audit
│   ├── evals/                    # suites, trajectory checks, redteam, ci gate
│   ├── telemetry/ roi/
├── templates/engagement/         # cookiecutter: service skeleton, evals, privacy config, CI, runbook
├── engagements/
│   ├── care-billing/             # engagement 1 (built first)
│   └── noc-triage/               # engagement 2 (built from template; time it)
├── data/                         # synthetic generators + dbt models
├── console/                      # TS operator/agent-assist UI (or go-connector/)
├── infra/                        # CDK/Terraform for AWS
├── .github/workflows/
└── docs/                         # STANDARDS.md, reference-architecture, ADRs, portfolio-scorecard, review-rubric,
                                  # fde-assessment/, telecom-primer, roi-report
```

**Milestones**

| # | Milestone | Deliverable | Est. |
|---|-----------|-------------|------|
| M1 | Data + foundations v0 | Synthetic telecom data + dbt models; basecamp orchestration/tool SDK/router/telemetry; STANDARDS.md v0 | 4 evenings |
| M2 | Care engagement | Multi-agent billing/plan agent with auth-gated CPNI, consent, handoff summary; RAG + grounding verifier; offline eval + red-team suite; baseline metrics | 5 evenings |
| M3 | ROI + CI gates + AWS | Outcome logging, holdout simulation, ROI report; GitHub Actions eval/privacy gates; deploy to AWS (ECS/EKS) with tracing and cost dashboards | 4 evenings |
| M4 | Generalize: NOC engagement | Cookiecutter template extracted; NOC triage agent built from it; **time-to-first-demo measured**; shared fixes upstreamed to basecamp | 3 evenings |
| S1 | Console + handoff | TS agent-assist console with citations and summaries (or Go connector for alarm ingest) | stretch |
| S2 | Voice | Voice front end for the care agent with latency budget and handoff | stretch |
| S3 | Model portfolio | Router benchmark across Bedrock/OpenAI/open-weight: quality vs. $ vs. latency per task | stretch |

**Metrics to publish:**
- Care: containment rate, task-success rate, repeat-contact-within-7-days, hallucination rate (verifier + human audit), handoff rate and summary quality
- Privacy: CPNI-before-auth disclosures in the red-team suite (**target 0**), PII leak rate in logs (target 0), injection resistance
- Cost/perf: $ per interaction, p50/p95 latency per turn, cost per resolved contact; router savings vs. single-model
- ROI: simulated holdout lift with confidence interval; modeled annual savings at stated assumptions (shown transparently)
- Foundation leverage: engagement 2 time-to-first-demo vs. engagement 1; % of code reused from basecamp

**Design decisions to be ready to defend**
1. **Foundations vs. per-engagement freedom.** What goes in the shared kit (privacy, evals, telemetry, ROI: non-negotiables) vs. what pods choose (orchestration style, UI). Versioning and how upgrades reach embedded pods.
2. **Hallucination mitigation in a carrier context.** Numbers and account facts only from tools; a grounding verifier for policy answers; abstain and hand off. Show the trade-off between containment and accuracy, and where you set the threshold.
3. **CPNI enforcement outside the model.** Policy engine + data tagging rather than prompt instructions; authentication before disclosure; minimization per tool; audit. Discuss external model providers and data residency.
4. **Proving ROI honestly.** Holdouts and repeat-contact as a counter-metric (containment that causes callbacks isn't savings); attribution; finance sign-off; when to kill a use case.
5. **Model routing and portability.** Small vs. large models per step, vendor neutrality as the landscape shifts, and the evaluation evidence needed before switching.

### 4.2 Side projects

- **Agentic portfolio triage memo** (weekend), covering #9 and #17: score 10 realistic T-Mobile agentic use cases (care billing disputes, retail store ops, device-return logistics, NOC alarm triage, fraud/porting, B2B quoting…) on value, feasibility, data readiness, risk (CPNI/PCI), and time-to-ROI. Recommend the top 3 and 2 to *not* do, with reasons. Deliverable: a 3-page exec memo + one-slide summary. It rehearses the "advise leadership on where capacity is best applied" conversation.
- **FDE technical assessment kit** (weekend), covering #13 and #22: a 4-hour take-home (build a small grounded agent with a privacy constraint), a live-extension exercise, a code-review exercise, and a calibrated scoring rubric (levels: FDE, Sr FDE, Principal) with example "strong/meets/weak" answers. Deliverable: a repo you can walk interviewers through to show how you'd raise the hiring bar.

### 4.3 Presenting it

- README outline: problem (FDE pods rebuild the same plumbing; ROI is hard to prove) → what basecamp standardizes → engagement 1 demo → engagement 2 built from the template (time saved) → privacy guarantees → eval and ROI results → design decisions (ADRs) → standards and review rubric
- Demo: a 4-minute video. A customer disputes a roaming charge → the agent requires authentication before showing usage → explains the charge with tool-sourced numbers and a policy citation → offers a credit within policy (consent) → hands off an edge case with a summary. Then a NOC alarm storm → correlated → proposed runbook awaiting approval. End on the ROI dashboard and CI eval/privacy gates.
- Draft resume bullets (these must come from your real experience; the project supports them):
  - Set the reference architecture and shared foundations (orchestration, grounded RAG, privacy policy layer, evals, ROI telemetry) for an agentic AI practice, cutting new-engagement time-to-first-demo from **[X days] to [Y hours]**.
  - Delivered a multi-agent care automation handling **[N]** contacts/day at **[Z]%** containment with validated **$[M]** annualized savings (holdout-tested), and **zero** CPNI disclosures without authentication.
  - Defined engineering standards, review calibration, and the technical hiring assessment for **[K]** forward-deployed engineers across **[D]** business domains.

## 5. Study plan

Evenings and weekends alongside full-time work, about 4 weeks. Weight time toward **telecom domain + CPNI** and **ROI measurement**. Those are the most likely gaps for strong agent engineers.

| Week | Focus (gap) | Resources | Output / checkpoint |
|------|-------------|-----------|---------------------|
| 1 | Telecom domain + CPNI/PII (#10, #18, #21) | FCC CPNI rules (47 CFR 64.2001–64.2011: authentication, notification, safeguards); NIST SP 800-122 (protecting PII); telecom BSS/OSS basics (TM Forum Open Digital Architecture overview, eTOM); T-Mobile IntentCX announcements | M1 + privacy design doc |
| 2 | Agent architecture at scale + hallucination (#5, #25) | Anthropic "Building effective agents"; LangGraph docs (multi-agent, interrupts, persistence); OWASP Top 10 for LLM Applications; papers/posts on grounding verification and RAG faithfulness evaluation (RAGAS docs) | M2 |
| 3 | Evals, experimentation, ROI (#2, #9, #24) | *Trustworthy Online Controlled Experiments* (Kohavi, Tang, Xu); Hamel Husain's LLM eval writing; contact-center metrics primers (containment, AHT, FCR, repeat contact); Chip Huyen, *AI Engineering* (evaluation chapters) | M3 + ROI report |
| 4 | Practice leadership + platformization (#3, #8, #11, #13) | *Team Topologies* (enabling and platform teams); *The Staff Engineer's Path* (Tanya Reilly); Palantir/OpenAI-style FDE writeups (public talks/blogs on the forward-deployed model); AWS Bedrock + EKS docs for deployment patterns | M4 + side projects |

## 6. Interview prep

### Likely rounds
Recruiter → hiring manager (Sr Manager/Sr Director, Agentic Automation & FDE): portfolio judgment + leadership → **panel with principal/senior engineers**: deep dive on your agent systems (architecture decisions, failures, metrics) → live system design for a telecom use case → hands-on: code review or a small build exercise → stakeholder/leadership round (business partners or practice leadership).

### Technical questions (derived from responsibilities)
- **Agentic architecture**
  - Q: Design a multi-agent system for billing disputes that can issue credits. How do you keep it safe and accurate?
  - What a strong answer covers: authentication gate; tool-sourced facts; policy-bounded actions (credit limits) enforced in code; consent; human approval tiers; grounding verifier; abstain/handoff; audit; evals for each failure mode; rollout with holdouts.
  - Q: Hallucination is 3% in production at 200K conversations/day. What do you do?
  - What a strong answer covers: categorize hallucinations (policy, numeric, fabricated actions); fix by construction (tools for facts, constrained outputs); a verifier on risky claims; retrieval quality; confidence-based handoff; sample audits; track by intent; trade-off with containment.
- **Foundations / standards**
  - Q: Five FDE pods each built their own RAG and eval stack. How do you converge without slowing them down?
  - What a strong answer covers: find the common core; build it with 1–2 pods as design partners; make it the easiest path (template + docs); non-negotiables (privacy, evals, telemetry) vs. optional; versioning; office hours; measure adoption and time saved.
- **Portfolio / ROI**
  - Q: Leadership wants agentic AI in retail stores. How do you decide whether it's worth doing?
  - What a strong answer covers: problem framing with frontline operators; baseline metrics; value sizing; data readiness; risk (PII/PCI); feasibility spike; success criteria and kill criteria up front; ROI validation plan (holdout, finance partner).
  - Q: How do you prove an agent's ROI to finance?
  - What a strong answer covers: an agreed metric tree (containment → cost/contact, with repeat-contact and CSAT as guardrails); a holdout/control group; attribution; full cost (tokens, infra, people); confidence intervals; ongoing monitoring.
- **Privacy / security**
  - Q: What does CPNI mean for an AI care agent, practically?
  - What a strong answer covers: CPNI includes call details, services, and usage; authentication before disclosure on customer-initiated contacts; no CPNI for marketing without consent; notification of account changes; safeguards and records. In design: auth-gated tools, data tagging, minimization, redaction before external models, audit, retention.
- **Data integration / MLOps**
  - Q: The agent needs billing, usage (CDR), network outage, and CRM data from different systems with different latencies. Design the integration.
  - What a strong answer covers: real-time APIs for account state vs. curated warehouse views for history; caching with freshness rules; event streams for outages; schema contracts; PII handling in pipelines; fallbacks when a system is down.
  - Q: Walk me through your CI/CD for an agent: what blocks a release?
  - What a strong answer covers: unit + tool contract tests; offline eval suites with thresholds (task success, hallucination, privacy red-team); cost and latency budgets; canary with online metrics; rollback; prompt/model version pinning.
- **Hands-on:** code review of an agent PR (spot a CPNI leak in logging, a missing timeout, prompt injection via tool output, a non-idempotent action); a small Python exercise (tool schema validation, retry/backoff, a streaming handler); a quick design sketch in Go or TypeScript.

### System design prompts
- **"Design T-Mobile's FDE reference architecture so any pod can ship a production agent in weeks."** Key points: foundation layers (orchestration, tools/connectors, retrieval, privacy, evals, telemetry, ROI); integration with enterprise data and identity; deployment on AWS; model portfolio; governance and review gates; templates; support model for embedded pods.
- **"Design an agentic NOC triage system."** Key points: alarm ingestion and correlation (topology-aware), RAG over runbooks and past incidents, proposed actions with approval tiers, blast-radius limits, integration with ticketing, evals on historical incidents, MTTR as the ROI metric.
- **"Design proactive care: detect and fix issues before customers call."** Key points: signals (network events, usage anomalies, billing errors), intent prediction, consented outreach, autonomous fixes with limits, measurement (avoided contacts), privacy.

### Behavioral (mapped to posting's values/responsibilities)
| Theme from posting | Question | Story to prepare (STAR) |
|--------------------|----------|-------------------------|
| Measurable business outcome from AI | Your AI system with the clearest business impact. How was it validated? | Metric, method, number |
| Shape which problems are worth solving | A project you argued to stop or not start. | Evidence, conversation, result |
| Lead through influence, not management | Setting a standard that other senior engineers adopted. | Approach, resistance, adoption |
| Step in where engagements need help | Rescuing a failing AI engagement. | Diagnosis, fix, outcome |
| Grow technical capability; hiring bar | Calibrating senior engineers or improving a hiring loop. | Mechanism, outcome |
| Frontline to C-suite stakeholders | Getting adoption from frontline staff while reporting to execs. | Both audiences handled |
| FDE / embedded delivery | Working embedded with a customer or business unit. | Context, trust-building, delivery |

### Questions to ask them
- How is "validated ROI" measured today, and who signs off?
- What foundations exist already (platforms, IntentCX components, eval tooling), and what's the biggest gap?
- How many pods and domains are active, and which engagement would I touch first?
- How does FDE work with central AI platform, data, and security teams? Where are the boundaries?
- What's the model/vendor strategy, and how are CPNI-sensitive workloads handled with external models?
- What does travel look like for this role?

## 7. Resume & application tailoring

- **Keywords to mirror (from posting):** Forward Deployment Engineering, forward deployed engineer, agentic AI, multi-agent systems, LLM-based systems in production, technical direction, architecture standards, shared technical foundations, delivery consistency, production Python, Go/TypeScript/Java, RAG, prompt engineering, agent orchestration, hallucination mitigation at scale, data engineering and integration, cloud-native deployment, MLOps, AWS, Docker, Kubernetes, CI/CD, vector databases, observability, organizational technical leadership, portfolio judgment, ROI, cost, performance, reliability, data security and privacy, CPNI, PII, telecom (care, retail, billing, network operations, supply chain), conversational AI, intelligent automation, RPA, hiring and technical assessment, C-suite stakeholders.
- **Bullets to rewrite / emphasize:** Lead with **business outcomes from LLM/agent systems** (validated, with numbers). Show **practice-level leverage** (foundations reused, standards adopted, engineers grown). Make embedded/customer-facing delivery explicit (FDE-style). Call out privacy and regulated-data work. Include any telecom or contact-center work prominently.
- **Cover note angle:** "I've shipped agentic systems that moved real business metrics, and I've built the foundations that let other engineers do the same faster. Basecamp (link) is a small version: a shared agent foundation with CPNI-grade privacy, evals, and ROI measurement, proven on a care billing agent and then reused for NOC triage in a fraction of the time. That's the leverage I'd bring to T-Mobile's FDE practice."

## 8. Timeline & checklist

- [ ] Add `profile.md` and fill in "Your level / Gap" in §2; frame any embedded or customer-facing delivery as FDE experience
- [ ] Apply (listing valid through 2026-12-18); check the location-specific pay via T-Mobile's pay lookup (REQ378305)
- [ ] Project M1–M2: data + foundations v0 + care engagement with CPNI gating and evals (weeks 1–2)
- [ ] M3–M4: ROI kit + CI gates + AWS deploy, NOC engagement from the template; README + demo (weeks 3–4)
- [ ] Side projects: portfolio triage memo + FDE assessment kit
- [ ] Resume tailored with keywords + validated-outcome bullets
- [ ] Referral outreach (T-Mobile Agentic Automation & FDE, AI platform teams in Frisco/Bellevue)
- [ ] Mock interviews: agent architecture deep dive ×1, telecom system design ×1, portfolio/ROI case ×1, leadership/influence behavioral ×1
