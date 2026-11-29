# Forward Deployment Engineer — T-Mobile

> Source: https://builtin.com/job/forward-deployment-engineer/12266231 (T-Mobile REQ383003) · Captured: 2026-11-28 · Location: Frisco TX or Bellevue WA, in-office, travel required · Level: Engineer, FDE (Built In: "Mid level"); reports to the Manager/Sr Manager, FDE in the assigned pod · Comp: national base **$117,800–$212,500**; total target cash **$135,470–$244,375**; plus annual stock grant + ESPP · Posted 2026-11-16, listing valid through 2026-12-16

> PERM ad check: **Not PERM**. No PERM signals: the posting has published pay ranges, a role pitch, a pod/reporting structure, preferred experience, an ATS req, and two locations.

> 🔗 **Same practice as the [Principal Forward Deployment Engineer guide](../t-mobile-principal-forward-deployment-engineer/guide.md).** This guide reuses that research. This role is the **execution layer** (integrations, tuning, A/B experiments, ROI validation) under a Senior FDE, so the flagship here is a hands-on **engagement**, not a foundation kit. If you're applying to both, the two projects stack: build this engagement on top of the principal guide's Basecamp foundations.

## 1. Role snapshot

- **What the team does:** T-Mobile's **Forward Deployment Engineering practice** (Agentic Automation & FDE) embeds pods in business units (**care, retail, finance, supply chain**) to ship net-new **agentic AI** against TPM-scoped requirements. Each pod has a Manager/Sr Manager, a **Senior FDE** (domain relationship + technical direction), and **Engineers** like this role. Success is measured on **validated ROI per domain**, not ticket volume. Company context: IntentCX with OpenAI; AI agents reportedly handling about 40% of care contacts, with a target of 75% fewer human-handled calls by end of 2027 (see the principal guide's §3).
- **What this hire will actually do day to day:**
  - Sit with BU teams, observe real workflows, find the friction, and run structured feedback sessions.
  - **Build integrations** to CRM, billing, ticketing, and ERP; normalize BU data; build **lightweight ETL** into eval loops and dashboards; flag data-quality gaps.
  - **Implement and tune** agents, prompt layers, RAG pipelines, and escalation logic on a **weekly cycle** from live feedback.
  - **Run A/B experiments in production cohorts**, measure impact, and document ROI.
  - Document failure modes, edge cases, and performance gaps for practice reporting; support rotation, knowledge transfer, and onboarding.
- **What they're really hiring for:** (1) **A builder who ships in days**: Python + SQL + integrations + LLM tuning in messy real operations, not a lab. (2) **Business-fluent experimenter**: runs clean A/B tests, translates results and trade-offs into plain-language impact for BU managers.
- **Red flags / open questions:**
  - Rotation: ask how long assignments last per domain and how often engineers rotate.
  - Travel: ask how much, and whether embedding means time at stores, care centers, or distribution centers.
  - "Highly desired: recent FDE at a startup." If you don't have the title, frame customer-facing, embedded, or ops-adjacent engineering explicitly.
  - Preferred background: 4–7+ years in customer-facing/ops roles + exposure to **Salesforce Einstein, ServiceNow AI, or Microsoft Copilot**. Ask which enterprise platforms the target domain uses.
  - Ask how A/B cohorts are approved in production (care routing, legal/privacy review) and who owns the ROI sign-off.

## 2. Requirements matrix

_No `profile.md` / `resume.md` was found, so "Your level" and "Gap" are left for you to fill in. Add a `profile.md` at the repo root and re-run to get a tailored analysis._

| # | Requirement | Type | Priority | Your level (fill in) | Gap | Proof to show |
|---|-------------|------|----------|------------|-----|---------------|
| 1 | BS CS/SE/DS or equivalent; **2–4+ yrs** production SWE/ML | credential | Must | | | Resume |
| 2 | **Production Python**: clean code; read, debug, extend others' agentic code | hard | Must (core, repeated) | | | Extending an existing codebase; debugging stories; tests |
| 3 | **LLM integration**: prompt engineering, RAG basics, function calling; ≥1 major provider | hard | Must (core) | | | A tool-calling agent with RAG, tuned against an eval set |
| 4 | **SQL** + integrations to CRM/ticketing/ERP/billing; **lightweight ETL/ELT**; basic logging | hard | Must (core) | | | Connectors + dbt/SQL pipeline + logs/dashboards |
| 5 | Cloud & DevOps literacy: AWS or Azure, **Docker**, read CI/CD | hard | Must | | | Containerized deploy to AWS/Azure; a CI pipeline you can explain |
| 6 | **Operational bias to action**: ship improvements in days | soft | Must (core) | | | Weekly changelog with measured improvements |
| 7 | **Data security & responsible AI**: PII, customer data protection | domain | Must | | | Redaction, minimization, access controls, audit in your integrations |
| 8 | **Forward-deployment mentality**: embed, earn trust, deliver under real constraints | soft | Must (core) | | | Story of embedding with an ops team and shipping |
| 9 | **Stakeholder translation**: business ↔ engineering | soft | Must (core) | | | Impact narrative written for a non-technical manager |
| 10 | **Rapid prototyping → production readiness** | system | Must | | | POC you hardened (tests, monitoring, fallbacks) quickly |
| 11 | **A/B experiments in production + ROI validation** | system | Must (resp., core) | | | Experiment design, randomization, metrics, analysis, write-up |
| 12 | Tune agents, prompt layers, **escalation logic** weekly from live feedback | hard | Must (resp.) | | | Prompt/version history with metric deltas |
| 13 | Document failure modes, edge cases, gaps; practice reporting | soft | Must (resp.) | | | Failure-mode taxonomy doc |
| 14 | Knowledge sharing, rotation, onboarding support | soft | Must (resp.) | | | Onboarding guide / runbook you wrote |
| 15 | Recent **FDE at a startup**; customer-facing delivery | credential | Strong ("Highly Desired") | | | Embedded/solutions roles |
| 16 | 4–7+ yrs customer-facing / operations / embedded role (care, retail, finance, supply chain) | credential | Strong | | | Prior ops or customer-facing work |
| 17 | **Salesforce Einstein, ServiceNow AI, Microsoft Copilot** exposure | hard | Strong | | | Built against Salesforce/ServiceNow APIs (dev orgs/instances are free) |
| 18* | Telecom care workflows: tickets, billing adjustments, device/returns, escalation tiers | domain | Strong (inferred) | | | Domain primer + realistic synthetic data |
| 19* | Experiment pitfalls: contamination, novelty effects, sample size, guardrail metrics (repeat contact, CSAT) | system | Must (inferred) | | | Power analysis + guardrail metrics in your A/B write-up |
| 20* | CPNI awareness (carrier customer data) | domain | Must (inferred: T-Mobile governance) | | | Auth-before-disclosure and minimization in your design |

_Inferred (not stated) requirements are marked with *._

## 3. Company & team research

See the **[principal FDE guide §3](../t-mobile-principal-forward-deployment-engineer/guide.md)** for full context and sources (IntentCX, care automation metrics, Agentic NOC awards, FDE practice structure). Additions specific to this role:
- **Pod model confirmed:** Engineers work alongside a **Senior FDE** who owns the domain relationship and architecture. The Engineer owns execution (integrations, tuning, A/B cohorts, ROI delivery) and reports to the pod's Manager/Sr Manager. Requirements come from **TPMs** and BU stakeholders.
- **Domains named:** care, retail, finance, supply chain ("or other operational contexts"); the integration targets named are CRM, billing, ticketing, and ERP. The preferred platforms (**Salesforce Einstein, ServiceNow AI, Microsoft Copilot**) hint at the enterprise systems you'll integrate with or alongside.
- **Interview process (reported):** Sparse. T-Mobile SWE reports describe a panel with senior/principal engineers (decision questions, then experience deep dives) and a manager round, and AI roles touch on ETL/data pipelines. Expect **a practical Python/SQL exercise (debug or extend existing code), an LLM integration/tuning discussion, an A/B experiment design question, and a stakeholder role-play or behavioral round**.
- Sources: [Built In posting](https://builtin.com/job/forward-deployment-engineer/12266231) · [Sr Forward Deployment Engineer (Dice)](https://www.dice.com/job-detail/4e2c3955-51a0-4510-9241-a2789ebe1faa) · [Sr Manager, FDE (T-Mobile careers)](https://careers.t-mobile.com/sr-manager-forward-deployment-engineer/job/7598BCF44B8ED751EA70F73227446893) · [T-Mobile: IntentCX with OpenAI](https://www.t-mobile.com/news/business/t-mobile-launches-intentcx-with-openai) · [Fierce Network: T-Mobile AI results](https://www.fierce-network.com/wireless/t-mobile-showcases-ai-wins-dts-investor-event) · [Glassdoor T-Mobile interview review](https://www.glassdoor.ie/Interview/T-Mobile-Interview-E9302-RVW99082654.htm)

## 4. Proposed project

### 4.1 Flagship: **Ticket Pilot**, an embedded agentic AI engagement for telecom care tickets, with integrations, weekly tuning, and an A/B-validated ROI report

**Pitch:** Simulate a 4-week FDE engagement in a care BU, end to end. A synthetic but realistic care operation produces **tickets** (billing disputes, plan changes, device returns, outage complaints) in a **ServiceNow-like ticketing API**, with customers in a **Salesforce-like CRM API** and charges in a **billing API**.
- **Integrations and data:** You build **connectors**, a **SQL/dbt ETL** into a warehouse, and a **ticket-resolution agent** (tool calling + RAG over policy docs + escalation logic) that drafts resolutions or auto-resolves within policy.
- **Experiment:** A **production-style A/B test** randomizes tickets to agent vs. control and measures handle time, resolution rate, reopen/repeat contact, and credit leakage.
- **Weekly tuning:** You ship **four weekly tuning releases** driven by failure-mode analysis.
- **Deliverables:** The engagement ends with an **ROI report** and a **BU-manager impact narrative**.

Headline claims: **AHT −X% (95% CI) with no increase in reopen rate, auto-resolution Y% within policy, 4 weekly releases each with measured deltas, and 0 PII leaks in logs.**

> Optional realism: build connectors against a free **Salesforce Developer Edition** org and a **ServiceNow Personal Developer Instance** instead of mocks. That directly covers the preferred platforms.

**Requirement coverage**

| Requirement | Where the project proves it |
|-------------|-----------------------------|
| #4, #17 Integrations + ETL | `connectors/`: CRM (Salesforce REST or mock), ticketing (ServiceNow Table API or mock), billing (mock REST), each with retries, pagination, rate-limit handling, and typed models. `etl/`: incremental extract → DuckDB/Postgres → **dbt** models (ticket facts, customer dims, outcome tables) with tests; data-quality checks with a **data-gap log** |
| #3, #12 LLM integration + tuning + escalation | Function-calling agent (OpenAI or Bedrock) with tools `get_customer`, `get_bill`, `apply_credit(policy-limited)`, `update_ticket`, `escalate`; RAG over policy/KB articles; escalation rules (confidence, credit amount, sentiment, CPNI-sensitive requests). Versioned prompt layers with `CHANGELOG.md` per weekly release |
| #11, #19 A/B + ROI | `experiments/`: deterministic hash randomization by ticket/customer; pre-registered metrics (primary: handle time; guardrails: reopen within 7 days, CSAT proxy, credit leakage); power analysis; analysis notebook with CIs; ROI model (agent-hours saved × cost − run cost) |
| #6, #10 Bias to action, POC → prod | 4 weekly releases (W1 baseline → W2 escalation fix → W3 RAG chunking/KB fix → W4 tool-error handling), each with an eval + live-cohort delta. Hardening checklist: tests, timeouts, fallbacks, idempotent ticket updates, logging |
| #2 Python: read/extend others' code | Start from an **existing open-source agent example** (or a deliberately messy "inherited" module) and extend/refactor it with tests. Document what you changed and why |
| #5 Cloud & DevOps | Dockerized services; deploy to AWS (ECS Fargate or App Runner) or Azure Container Apps; GitHub Actions pipeline (tests, eval gate, build, deploy) you can walk through line by line |
| #7, #20 PII/CPNI + responsible AI | PII redaction (Presidio) before model calls and in logs; minimum-necessary fields per tool; no CPNI disclosure without a verified-customer flag; audit log of every agent action; credit actions capped by policy |
| #13 Failure modes + reporting | `docs/failure-modes.md`: taxonomy (retrieval miss, tool error, policy ambiguity, data gap, hallucinated policy, wrong escalation) with counts per week; `reports/weekly-*.md` in practice-report format |
| #8, #9 Embedding + stakeholder translation | `docs/discovery.md` (workflow observation notes, friction map, requirements from "TPM"); `reports/bu-impact-narrative.md`: one page in plain language for a care manager |
| #14 Knowledge sharing | `docs/onboarding.md` for a rotating FDE: how to run, extend, and read the dashboards |
| Monitoring | Streamlit or Metabase dashboard: volume, auto-resolution, escalations by reason, AHT by arm, reopen rate, cost per ticket, failure-mode trend |
| #1, #15, #16 | Covered elsewhere: resume and behavioral stories |

**Architecture**

```
   "BU systems" (real dev instances or mocks)
   ┌─────────────────┐ ┌──────────────────┐ ┌──────────────┐
   │ CRM (Salesforce)│ │ Ticketing (SNOW) │ │ Billing API  │
   └───────┬─────────┘ └────────┬─────────┘ └──────┬───────┘
           │ connectors (typed, retries, pagination, rate limits, PII tagging)
           ▼
   ┌──────────────────────────── ETL ─────────────────────────────┐
   │ incremental extract → DuckDB/Postgres → dbt models + tests    │
   │ data-quality checks → data-gap log                             │
   └──────────────┬───────────────────────────────┬────────────────┘
                  │                               │
                  ▼                               ▼
   ticket stream ─▶ A/B assigner (hash) ─┬─ control: human queue
                                          └─ treatment: Ticket Pilot agent
                                               ├─ tools: get_customer · get_bill · apply_credit(≤ policy) · update_ticket · escalate
                                               ├─ RAG: policy/KB articles
                                               ├─ escalation logic (confidence, $, sentiment, CPNI)
                                               └─ PII redaction · audit log · versioned prompt layers
                  │
   outcomes (AHT, resolution, reopen, credits, cost) ─▶ warehouse ─▶ dashboard + weekly report + ROI analysis
   Docker · GitHub Actions (tests + eval gate) · AWS ECS/App Runner (or Azure Container Apps) · structured logs
```

**Tech choices**

| Choice | Why (tied to posting) |
|--------|----------------------|
| Python, httpx/pydantic connectors | "Python proficiency in production"; integrations to CRM/ticketing/billing |
| Salesforce Dev Edition + ServiceNow PDI (or mocks) | "CRM, ticketing" integrations; preferred Salesforce/ServiceNow exposure |
| SQL + dbt + DuckDB/Postgres | "SQL proficiency … lightweight ETL/ELT" |
| OpenAI or Bedrock function calling + simple RAG | "LLM integration patterns … at least one major provider" |
| Hash-based A/B + statsmodels/scipy analysis | "Run controlled A/B experiments in live production cohorts" |
| Presidio redaction, audit log | "PII and customer data protection … responsible AI" |
| Docker + GitHub Actions + AWS/Azure | "Cloud & DevOps literacy" |
| Streamlit/Metabase dashboard | "ETL pipelines feeding … evaluation loops and monitoring dashboards" |

**Repo structure**

```
ticket-pilot/
├── connectors/          # crm.py, ticketing.py, billing.py (+ mocks/ FastAPI servers for offline mode)
├── etl/                 # extract jobs, dbt project (models, tests), data_quality.py
├── agent/               # tools, prompts/ (versioned layers), rag/, escalation.py, privacy.py
├── experiments/         # assigner.py, metrics.py, power.ipynb, analysis.ipynb, roi.py
├── simulator/           # synthetic care operation: customers, bills, tickets, human-handling baseline
├── dashboard/           # streamlit app (or metabase config)
├── evals/               # offline ticket set with expected outcomes
├── reports/             # weekly-01..04.md, roi-report.md, bu-impact-narrative.md
├── docs/                # discovery.md, failure-modes.md, onboarding.md, data-gaps.md
├── deploy/              # Dockerfiles, compose, ECS/App Runner or Azure config
└── .github/workflows/
```

**Milestones**

| # | Milestone | Deliverable | Est. |
|---|-----------|-------------|------|
| M1 | Discovery + data | Simulator for the care operation; connectors (mock or real dev instances); dbt models + tests; data-gap log; `discovery.md` | 4 evenings |
| M2 | Agent v1 | Tool-calling agent + RAG + escalation logic + PII redaction + audit; offline eval set; Docker + CI | 4 evenings |
| M3 | A/B + dashboard | Hash assignment, outcome logging, dashboard, power analysis; run the simulated cohort; ROI v1 | 3 evenings |
| M4 | Weekly tuning ×3 + reports | Three tuning releases driven by failure modes, each with eval + cohort deltas; weekly reports; final ROI report + BU narrative; onboarding doc | 4 evenings |
| S1 | Real platforms | Swap mocks for Salesforce Dev Edition + ServiceNow PDI connectors | stretch |
| S2 | Cloud deploy | ECS/App Runner (or Azure Container Apps) deploy with secrets and logs | stretch |

**Metrics to publish:**
- A/B: AHT difference with 95% CI; resolution rate; **reopen/repeat-contact guardrail**; credit leakage vs. policy
- Agent: auto-resolution rate within policy, escalation precision/recall (vs. labeled "should escalate"), tool-error rate
- Weekly tuning: per-release deltas on the offline eval and live cohort; failure-mode counts trending down
- Data: data-quality check pass rate; data gaps found and documented
- Cost: $ per ticket (tokens + infra) vs. modeled human handling cost → ROI
- Privacy: PII found in logs (target 0) via scanner

**Design decisions to be ready to defend**
1. **Randomization unit and guardrails.** Hash by customer (not ticket) to avoid contamination across repeat contacts. Guardrail metrics (reopens, CSAT) so "faster" isn't "worse." Sample size from the power analysis.
2. **Escalation logic.** What triggers human handoff (confidence, $ thresholds, sentiment, CPNI-sensitive asks) and how you tuned thresholds from week-over-week data. Precision vs. recall trade-off explained in business terms.
3. **Facts from tools, not the model.** Bill amounts and credit eligibility come from billing and policy tools, and the LLM only explains them. This cuts hallucination and credit leakage.
4. **Lightweight ETL choices.** dbt + DuckDB/Postgres vs. heavier platforms. Incremental loads, idempotency, and data tests that catch BU data gaps early.
5. **Shipping weekly safely.** Versioned prompt layers, an offline eval gate, cohort rollout, and fast rollback. What "production-ready" means for an embedded engagement.

### 4.2 Side projects

- **Salesforce/ServiceNow AI hands-on** (weekend), covering #17: in a Salesforce Developer Edition org, build a small Agentforce/Einstein-powered flow (or Apex + external LLM callout) that summarizes a case. In a ServiceNow PDI, use the Table API + a scripted REST integration to route incidents through your agent. Deliverable: a short write-up comparing "build on the platform's AI" vs. "integrate an external agent," which is exactly the judgment FDEs make in BU environments.
- **A/B analysis drill** (weekend), covering #11 and #19: using a public experiment dataset or your simulator, write a pre-registration, compute power, analyze with CIs and CUPED variance reduction, and present a one-page readout for a non-technical manager. Deliverable: notebook + readout. It's great prep for "walk me through how you'd validate ROI."

### 4.3 Presenting it

- README outline: the BU problem (from discovery) → what was built (integrations, agent, ETL) → **A/B results and ROI** → weekly tuning story (4 releases with deltas) → failure modes and data gaps → privacy controls → how to run it → BU impact narrative
- Demo: a 3-minute video. A ticket arrives → the agent pulls CRM + bill → explains the charge with a policy citation → applies a credit within policy (or escalates with a summary) → the dashboard shows treatment vs. control → flip to the weekly report showing the W3 fix that cut wrong escalations.
- Draft resume bullets:
  - Embedded with a (simulated) care operation to deliver an agentic ticket-resolution system integrated with CRM, ticketing, and billing APIs, cutting handle time by **[X]%** (A/B-validated, 95% CI) with no increase in reopen rate.
  - Built SQL/dbt ETL pipelines and monitoring dashboards feeding weekly evaluation loops, shipping **[4]** tuning releases that reduced wrong escalations by **[Y]%** and tool errors by **[Z]%**.
  - Implemented PII redaction, policy-capped actions, and audit logging, with zero PII found in logs, and delivered an ROI report and plain-language impact narrative to business stakeholders.

## 5. Study plan

Evenings and weekends alongside full-time work, about 3–4 weeks.

| Week | Focus (gap) | Resources | Output / checkpoint |
|------|-------------|-----------|---------------------|
| 1 | LLM integration fundamentals (#3, #12) | OpenAI function-calling docs (or Bedrock Converse tool use); Anthropic "Building effective agents"; a short RAG primer (LlamaIndex or LangChain docs); prompt-engineering guides from your provider | M2 agent v1 |
| 2 | SQL + ETL + integrations (#4, #17) | dbt Fundamentals (free course); DuckDB docs; Salesforce REST API developer guide; ServiceNow REST Table API docs; *SQL for Data Analysis* (Cathy Tanimura) for window functions | M1 + connectors |
| 3 | Experimentation + ROI (#11, #19) | *Trustworthy Online Controlled Experiments* (Kohavi et al.), ch. 1–3, 17–19; contact-center KPI primers (AHT, FCR, containment); statsmodels power analysis docs | M3 + A/B drill |
| 4 | Deploy, privacy, stakeholder comms (#5, #7, #9) | Docker docs; GitHub Actions docs; AWS App Runner/ECS getting started; Microsoft Presidio docs; FCC CPNI basics (47 CFR 64.2010 authentication); practice writing a one-page impact narrative | M4 + reports |

## 6. Interview prep

### Likely rounds
Recruiter → hiring manager (pod Manager/Sr Manager): FDE mentality, stakeholder stories → technical panel (Senior/Principal FDEs): Python/SQL practical (debug or extend existing code), LLM integration and tuning discussion, A/B design → stakeholder/behavioral round (possibly a role-play with a "BU manager").

### Technical questions (derived from responsibilities)
- **Debug / extend existing code (Python)**
  - Q: Here's an agent that sometimes calls the billing tool with the wrong account ID and occasionally loops. Find and fix the bugs.
  - What a strong answer covers: read logs and traces first; reproduce; validate tool args against a schema; add a max-iterations guard; idempotent updates; tests for the failure; explain the fix plainly.
- **LLM integration / tuning**
  - Q: Escalations are too frequent (60%) and BU managers are unhappy. What do you change this week?
  - What a strong answer covers: label a sample of escalations by reason; separate "correct" from "unnecessary"; fix the top cause (retrieval gap, threshold too strict, missing tool); offline eval; cohort rollout; measure; report.
  - Q: RAG answers cite outdated policy. How do you fix it?
  - What a strong answer covers: source-of-truth sync (ETL from the KB with timestamps), metadata filters for effective dates, re-indexing cadence, eval cases for policy changes, an owner on the BU side.
- **SQL / data**
  - Q (live SQL): Compute average handle time and 7-day reopen rate by experiment arm and ticket category, excluding tickets with missing timestamps.
  - What a strong answer covers: correct joins, window functions for reopen detection, NULL handling, grouping, and sanity checks.
  - Q: The CRM and ticketing systems disagree on customer IDs for 8% of records. What do you do?
  - What a strong answer covers: quantify, find the join-key issue, a mapping table or fuzzy match with review, document as a data gap, escalate to the Sr FDE/TPM with specifics, protect the experiment from biased exclusion.
- **Experimentation / ROI**
  - Q: Design an A/B test for the ticket agent in a live care queue.
  - What a strong answer covers: unit of randomization, primary and guardrail metrics, power/sample size, duration (weekly seasonality), contamination risks, stopping rules, ethics/privacy approvals, the analysis plan, and translating the result into ROI.
- **Privacy**
  - Q: Which customer data should the agent see, and how do you protect it?
  - What a strong answer covers: minimum necessary per tool, authentication before CPNI, redaction before external model calls and in logs, access controls, audit trail, retention.
- **Cloud / DevOps literacy**
  - Q: Walk me through this CI/CD YAML. Why did the deploy fail?
  - What a strong answer covers: read stages, secrets, image tags, environment variables, failing tests vs. infra errors.

### System design prompts
- **"Design the integration and data layer for an agent that resolves retail store tickets using POS, inventory (ERP), and ticketing data."** Key points: connectors, freshness, ETL to an eval warehouse, data quality, PII, observability, fallbacks when a system is down.
- **"Design a weekly tuning loop for a deployed agent."** Key points: feedback capture (BU users + outcomes), failure-mode labeling, offline eval set growth, release cadence, cohort rollout, reporting to practice leadership.

### Behavioral (mapped to posting's values/responsibilities)
| Theme from posting | Question | Story to prepare (STAR) |
|--------------------|----------|-------------------------|
| Forward-deployment mentality | Tell me about embedding with a team outside engineering. | How you earned trust, what you shipped |
| Bias to action | Something you shipped in days that others expected in weeks. | Scope cut, risk managed, result |
| Stakeholder translation | Explaining a technical trade-off to a non-technical manager. | Before/after framing, decision |
| Vague ask → precise requirements | Turning a fuzzy request into a spec. | Questions asked, result |
| A/B + ROI | An experiment whose result surprised you. | Design, finding, what changed |
| Data-quality escalation | A data problem you found and escalated well. | Evidence, escalation, fix |
| Knowledge sharing / onboarding | Helping a new teammate ramp quickly. | What you created |

### Questions to ask them
- Which domain would I start in, and who's the Senior FDE and TPM partner there?
- How long are rotations, and how much travel is typical?
- What enterprise platforms (Salesforce, ServiceNow, SAP, etc.) does that domain run on?
- How are A/B cohorts approved in production, and who validates ROI?
- What does a typical week look like (BU time vs. build time vs. reporting)?
- What separates an Engineer from a Senior FDE here?

## 7. Resume & application tailoring

- **Keywords to mirror (from posting):** forward deployment, embedded, business unit, agentic AI, deploy and tune, prompt layers, escalation logic, RAG, function calling, LLM provider, A/B experiments, production cohorts, validated ROI, system integrations, CRM, billing, ticketing, ERP, data normalization, lightweight ETL/ELT, SQL, logging, monitoring dashboards, data quality, failure modes, edge cases, Python, debug and extend existing code, AWS/Azure, Docker, CI/CD, PII, customer data protection, responsible AI, stakeholder translation, rapid prototyping, production readiness, care, retail, finance, supply chain, Salesforce Einstein, ServiceNow AI, Microsoft Copilot.
- **Bullets to rewrite / emphasize:** Lead with **shipped-in-production AI or automation with a measured business outcome**. Show integrations with enterprise systems by name. Include an experiment you designed and analyzed. Highlight any customer-facing, operations, or embedded experience (the posting values 4–7+ years of it).
- **Cover note angle:** "I'm happiest embedded with the people doing the work: watching the workflow, wiring AI into the systems they actually use, and proving with an A/B test that it helped. Ticket Pilot (link) is a 4-week care engagement in miniature: CRM, ticketing, and billing integrations, an agent tuned weekly from failure modes, and an A/B-validated ROI report written for the care manager, not just engineers."

## 8. Timeline & checklist

- [ ] Add `profile.md` and fill in "Your level / Gap" in §2; frame embedded/customer-facing/ops experience explicitly
- [ ] Apply (listing valid through 2026-12-16); choose Frisco vs. Bellevue; check location pay via T-Mobile pay lookup (REQ383003)
- [ ] Project M1–M2: simulator + connectors + dbt + agent v1 (weeks 1–2)
- [ ] M3–M4: A/B + dashboard + 3 weekly tuning releases + ROI report and BU narrative (weeks 3–4)
- [ ] Side project: Salesforce/ServiceNow AI hands-on (or the A/B analysis drill)
- [ ] If also applying for the Principal FDE role: build Ticket Pilot on the Basecamp foundations and present them together
- [ ] Resume tailored with keywords + outcome bullets
- [ ] Referral outreach (T-Mobile FDE pods / Agentic Automation)
- [ ] Mock interviews: Python debug/extend ×1, live SQL ×1, A/B design ×1, stakeholder role-play/behavioral ×1
