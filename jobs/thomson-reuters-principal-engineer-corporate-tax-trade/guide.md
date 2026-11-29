# Principal Engineer (Corporate Tax and Trade) — Thomson Reuters

> Source: https://builtin.com/job/principal-engineer/12037461 · Captured: 2026-11-27 · Location: Hybrid, at Ann Arbor MI, Eagan MN, **Frisco TX**, New York NY, or Toronto ON · Level: Principal Engineer (Built In: "Expert/Leader") · Comp: US base **$158,900–$295,100** (other US locations, incl. Frisco); **$183,100–$340,000** in NYC/SF/LA/Irvine/McLean/DC; plus annual bonus eligibility · Posted 2026-11-03, listing valid through **2026-12-03** (apply soon)

> PERM ad check: **Not PERM**. No PERM signals: the posting has published pay ranges (not a dollar-exact wage), a team pitch and benefits, an ATS application, five locations, and "open due to an existing vacancy." "Preferred Qualifications: N/A" is just a template artifact.

## 1. Role snapshot

- **What the team does:** **Corporate Tax and Trade** at Thomson Reuters builds the **ONESOURCE** product family for corporate tax departments: indirect/sales-and-use tax determination and compliance, e-invoicing, tax provision, and **global trade management**, now connected as the **ONESOURCE+** compliance network. TR's GenAI brand is **CoCounsel**. In Nov 2026, TR announced **CoCounsel agentic AI inside its tax and compliance products**: agentic workflows across indirect tax, e-invoicing, and global trade, plus a workflow that prepares workpapers and carries them into ONESOURCE Tax Provision. Direct-tax and transactional-compliance workflows roll out in 2027. In Jan 2026 it launched ONESOURCE Sales and Use Tax AI (automated data import, validation, return mapping). **This principal will be a technical lead turning those announcements into shipped, AI-native product experiences.**
- **What this hire will actually do day to day:**
  - Set the technical strategy for Corporate Tax & Trade GenAI features: architecture, build vs. platform reuse (TR has internal GenAI platforms), model choices, and risk.
  - Lead design and hands-on development of **AI-native features** (copilots and agentic workflows inside ONESOURCE UIs), integrating LLMs with RAG, prompt engineering, and fine-tuning over authoritative tax and trade content.
  - Fix and evolve the **micro front end (MFE)** architecture for **low latency, scalability, and UX**: shell/remote composition, shared dependencies, performance budgets, independent releases.
  - Mentor a **global team of EMs, architects, and developers**. Raise standards in **release management, AI dev tools, and TDD**.
  - Translate business requirements (tax and trade compliance workflows) into technical plans, and manage technical risk.
- **What they're really hiring for:** (1) **A full-stack (TypeScript/React/Node + Python) principal who can ship GenAI into enterprise SaaS UIs**, connecting the AI back end to the micro-frontend product surface with real latency and UX discipline. (2) **A multiplier for a distributed org**: mentoring EMs and architects and setting engineering practices (TDD, release management, AI-assisted development).
- **Red flags / open questions:**
  - The listing closes **2026-12-03**. Apply this week.
  - "Advanced degree" is listed as **required**. If you don't have one, address equivalent experience explicitly in the cover note or with the recruiter.
  - Mentoring EMs and architects as an IC: ask about the reporting line and decision rights (does the principal own architecture across Tax & Trade, or within the AI initiative?).
  - Ask how much the team builds on TR's central AI platforms (CoCounsel infrastructure, Open Arena / TR Labs) versus building inside Tax & Trade.
  - Ask about the MFE stack (Module Federation? single-spa?) and which framework mix (React/Angular) is in production. The posting says "React, Angular, Vue, or similar".
  - Five locations, hybrid: ask where the core team and leadership sit.

## 2. Requirements matrix

_No `profile.md` / `resume.md` was found, so "Your level" and "Gap" are left for you to fill in. Add a `profile.md` at the repo root and re-run to get a tailored analysis._

| # | Requirement | Type | Priority | Your level (fill in) | Gap | Proof to show |
|---|-------------|------|----------|------------|-----|---------------|
| 1 | 10+ yrs hands-on SWE building scalable web-based solutions | credential | Must | | | Resume: web products you built at scale |
| 2 | **Modern UI frameworks (React/Angular/Vue), TypeScript** | hard | Must (core) | | | Complex React/TS app; performance work; component architecture |
| 3 | **Node.js + Python** | hard | Must | | | Node BFF/APIs + Python AI services in production |
| 4 | **GenAI: prompt engineering, RAG, fine-tuning** | hard | Must (core) | | | A shipped RAG feature with evals; a fine-tune with measured lift vs. baseline |
| 5 | **Integrate AI/ML into customer-facing applications** | system | Must (core) | | | A customer-facing AI feature: UX, latency, guardrails, adoption metrics |
| 6 | **Micro Front Ends** for low latency, scalability, UX | system | Must (resp., core) | | | MFE architecture you designed or fixed: bundle/LCP gains, independent deploys |
| 7 | Cloud platforms (AWS/Azure/GCP) | hard | Must | | | Deployed services; AWS preferred (TR uses AWS/Bedrock heavily) |
| 8 | **Enterprise SaaS** background | domain | Must | | | Multi-tenant SaaS: tenancy, entitlements, SLAs, enterprise customers |
| 9 | Technical leadership: define software strategy for AI projects aligned to business | soft/system | Must (resp.) | | | A technical strategy doc you wrote and drove |
| 10 | **Mentor EMs, architects, developers globally**; strengthen engineering culture | soft | Must (repeated) | | | Mentorship across time zones; practices adopted |
| 11 | Promote best practices in **release management, AI dev tools, TDD** | system | Must | | | Release process you improved; AI coding-tool rollout with guardrails; TDD culture |
| 12 | Influence across organizational boundaries | soft | Must | | | Cross-org initiative you led without authority |
| 13 | Navigate ambiguity; data-driven decisions; fast pace | soft | Must | | | Decision backed by experiment or metrics data |
| 14 | Lead complex initiatives; autonomy; manage technical risk | system | Must (resp.) | | | Risk register / mitigation story on a large initiative |
| 15 | Translate business requirements into technical solutions | soft | Must (resp.) | | | Story of turning a domain workflow into a product design |
| 16 | **Advanced degree** in CS/Eng | credential | Must (as written) | | | MS/PhD, or address equivalence explicitly |
| 17* | **Agentic workflows** (multi-step, tool-using) in the product | hard | Strong (inferred: CoCounsel agentic launch) | | | An agent that executes a multi-step compliance workflow with human review |
| 18* | Grounded, **cited answers** over authoritative content; hallucination control | domain | Must (inferred: "fiduciary-grade AI" positioning) | | | Citation-enforced RAG with faithfulness eval |
| 19* | LLM evaluation + observability (golden sets, regression gates, tracing, cost) | system | Must (inferred) | | | CI eval gate + tracing dashboards |
| 20* | Tax/trade domain basics: indirect tax determination, HS tariff classification, e-invoicing | domain | Strong (inferred) | | | A project in the trade/tax domain; can speak the vocabulary |
| 21* | Streaming AI UX in the front end (SSE/WebSockets, partial rendering, cancel/retry) | hard | Must (inferred: latency + UX) | | | Time-to-first-token and perceived latency metrics in the UI |
| 22* | Multi-tenant data isolation, entitlements, and AI governance for enterprise customers | system | Must (inferred) | | | Tenant-scoped retrieval; audit logs; data-handling policy |
| 23* | Web performance engineering (Core Web Vitals, bundle budgets, caching/CDN) | hard | Strong (inferred) | | | Lighthouse/WebPageTest budgets enforced in CI |

_Inferred (not stated) requirements are marked with *._

## 3. Company & team research

- **Product / tech context:** Thomson Reuters (about 26K employees) serves legal, tax, accounting, compliance, government, and media customers. Its AI strategy runs through **CoCounsel** (TR reports 1M+ professionals using it as of Feb 2026) and is branded around trusted, cited answers on TR's authoritative content. For corporate tax and trade:
  - **ONESOURCE Sales and Use Tax AI** (Jan 2026) automates data import, validation, and return mapping inside the **ONESOURCE+** network spanning tax, trade, legal, and risk.
  - **CoCounsel agentic AI in tax and compliance products** (Nov 2026) adds agentic workflows across indirect tax, e-invoicing, and global trade, plus a workpaper → ONESOURCE Tax Provision workflow. TR claims ONESOURCE Indirect Compliance cuts routine reporting time by up to 65% (vendor claim). Direct-tax workflows roll out in 2027.
  - TR also launched agentic AI for tax/audit practitioners (CoCounsel Tax, Audit & Accounting, Oct 2026) and earlier "AI-native agentic applications" for tax and advisory (Jul 2025).
- **Stack evidence:** This posting: React/Angular/Vue, TypeScript, Node.js, Python, Micro Front Ends, AWS/Azure/GCP, LLMs (RAG, prompt engineering, fine-tuning). TR's internal GenAI platform **Open Arena** (built by TR Labs on AWS managed services, multi-provider including **Amazon Bedrock**, used by about 19K employees a month) and an AWS Bedrock case study suggest **AWS + Bedrock** is the safe default to demonstrate. No public TR engineering post on micro frontends was found.
- **Interview process (reported):** Sparse for principal level. Senior-level reports: technical screen → programming round → system design → leadership/behavioral, about 3–4 weeks (Glassdoor averages about 24 days overall). A third-party guide describes a principal process starting with a 45-minute HR screen and focusing on advanced technical depth, leadership, and strategic thinking. One senior candidate was asked how they'd explain a technical challenge to leadership and gain buy-in. Expect **architecture/system design (AI feature + MFE), a hands-on coding or code-review round, and heavy leadership/influence behaviorals**.
- **Recent news worth mentioning:** The CoCounsel agentic expansion into tax and compliance (Nov 17, 2026); the CoCounsel for tax/audit release (Oct 2026); the 1M CoCounsel users milestone; TR's "AI everywhere" playbook coverage.
- Sources: [CoCounsel agentic AI in tax & compliance products (Nov 2026)](https://www.thomsonreuters.com/en/press-releases/2026/november/thomson-reuters-brings-cocounsel-agentic-ai-to-the-tax-and-compliance-products-professionals-trust) · [ONESOURCE Sales and Use Tax AI (Jan 2026)](https://thomsonreuters.com/en/press-releases/2026/january/thomson-reuters-launches-ai-tax-compliance-solution-that-saves-time-and-reduces-risk) · [AI for tax and audit (Oct 2026)](https://www.thomsonreuters.com/en/press-releases/2026/october/thomson-reuters-launches-ai-for-tax-and-audit-that-knows-the-answer-and-why-it-is-right) · [1M CoCounsel users (Feb 2026)](https://www.thomsonreuters.com/en/press-releases/2026/february/one-million-professionals-turn-to-cocounsel-as-thomson-reuters-scales-ai-for-regulated-industries) · [Agentic AI in corporate tax departments (TR blog)](https://tax.thomsonreuters.com/blog/how-agentic-ai-is-transforming-corporate-tax-departments/) · [Open Arena on Amazon Bedrock (AWS ML blog)](https://aws.amazon.com/blogs/machine-learning/democratizing-ai-how-thomson-reuters-open-arena-supports-no-code-ai-for-every-professional-with-amazon-bedrock/) · [AWS: TR Bedrock case study](https://aws.amazon.com/solutions/case-studies/thomson-reuters-bedrock-case-study) · [SiliconANGLE: TR's AI-everywhere playbook](https://siliconangle.com/2025/11/01/thomson-reuters-playbook-ai-everywhere/) · Glassdoor TR interview reviews ([1](https://www.glassdoor.com/Interview/Thomson-Reuters-Interview-E100303-RVW3586141.htm), [2](https://www.glassdoor.com/Interview/Thomson-Reuters-Interview-E100303-RVW80997390.htm))

## 4. Proposed project

### 4.1 Flagship: **Tariffy**, an AI-native global trade classification workbench built as micro frontends

**Pitch:** A small version of a Corporate Tax & Trade AI feature. A **trade-compliance SaaS UI composed of micro frontends** (a React host shell + independently deployed remotes) adds an **AI classification copilot**. A user pastes a product description or uploads a spec sheet. An **agentic workflow** proposes a **6-digit HS (Harmonized System) code with a cited rationale** grounded in the public **US HTS schedule** and a sample of public **CBP CROSS rulings**, flags duty/compliance notes, and requires human approval before saving. The back end pairs **RAG + prompt engineering** with a **fine-tuned small model** for fast heading prediction, served by a Python AI service behind a **Node.js/TypeScript BFF** that streams to the UI. Everything is built **test-first**, released per-remote with **semantic versioning + canary**, and documented as an engineering playbook. Headline claims: **top-3 HS-6 accuracy X% on held-out rulings (vs. Y% baseline), time-to-first-token Z ms in the UI, host LCP under 2 s with N independently deployable remotes, and 100% of answers with verifiable citations.**

**Requirement coverage**

| Requirement | Where the project proves it |
|-------------|-----------------------------|
| #2, #6, #23 React/TS, micro frontends, latency/UX | **Module Federation** (webpack 5 or Rspack/Vite federation) host shell + remotes: `classification-mfe`, `shipments-mfe`, `copilot-mfe`. Shared singleton React/design system, lazy-loaded remotes, route-based composition, error boundaries per remote, **performance budgets** (bundle size, LCP, INP) enforced in CI with Lighthouse CI |
| #3 Node.js + Python | **Node.js (Fastify, TypeScript) BFF** per domain: auth, tenant context, aggregation, SSE streaming proxy. **Python (FastAPI)** AI service: retrieval, agent, fine-tuned model inference |
| #4, #18 Prompt engineering, RAG, fine-tuning, citations | Hybrid retrieval (BM25 + embeddings, pgvector or OpenSearch) over HTS headings/notes + CROSS rulings with re-ranking. Prompts enforce citing heading text and ruling numbers, with a citation verifier that rejects unsupported claims. **Fine-tune**: LoRA on a small open model (or a fine-tuned embedding/classifier) mapping descriptions to HS headings, with an ablation of RAG-only vs. fine-tune-only vs. hybrid |
| #5, #17, #21 Customer-facing AI, agentic workflow, streaming UX | Agent steps: extract product attributes → retrieve candidate headings → reason with General Rules of Interpretation → propose code + alternatives + confidence → **human approve/edit** → save with an audit trail. UI streams reasoning and partial results via SSE, with cancel/retry and skeleton states; confidence and citations shown inline |
| #19 Eval + observability | Golden set (about 300 held-out CROSS rulings, product description → official HS-6): top-1/top-3 accuracy, citation faithfulness, latency, $/classification. CI **eval gate**. OpenTelemetry traces UI → BFF → AI service → model, plus web-vitals RUM to the same backend |
| #7 Cloud | AWS: remotes on **S3 + CloudFront** (immutable versioned paths), BFF + AI service on ECS Fargate (or Lambda for the BFF), models via **Amazon Bedrock** + one self-hosted fine-tuned model. Terraform/CDK |
| #8, #22 Enterprise SaaS, multi-tenancy | Tenant-scoped data (Postgres RLS), tenant-aware retrieval of customer-specific product catalogs and prior decisions, SSO (OIDC) stub, per-tenant feature flags, audit log of every AI suggestion and human decision |
| #11 Release mgmt, AI dev tools, TDD | Tests first: Vitest + React Testing Library, Playwright E2E across composed remotes, **contract tests** between host and remote (exposed module interface) and BFF ↔ AI service (Pact), pytest. **Release**: Changesets/semantic-release per remote, remote manifest with version pinning, **canary** via the manifest (x% of tenants), one-click rollback. **AI dev tools**: `CONTRIBUTING-AI.md` (how the team uses Copilot/Claude Code: guardrails, review rules, tests required) and a measured experiment |
| #9, #14 Strategy and risk | `docs/strategy.md`: AI feature strategy for a trade-compliance product (build vs. reuse platform, model choices, risks, phased rollout). `docs/risk-register.md` covering hallucinated codes (customs penalties), data leakage, latency, cost |
| #20 Domain | HS/HTS structure, General Rules of Interpretation, CROSS rulings as precedent. A short domain primer in `docs/` |
| #1, #10, #12, #13, #15, #16 | Covered elsewhere: resume and behavioral stories (mentoring, influence). The `docs/engineering-playbook.md` doubles as a mentoring artifact |

**Architecture**

```
 Browser
 ┌───────────────────────── Host shell (React, Module Federation) ─────────────────────────┐
 │ routing · auth context · design system (shared singleton) · error boundaries · RUM     │
 │   ├─ remote: classification-mfe  (v1.4.2)  ── workbench, approve/edit, audit view      │
 │   ├─ remote: copilot-mfe         (v0.9.0)  ── streaming chat/agent panel (SSE)         │
 │   └─ remote: shipments-mfe       (v2.1.0)  ── shipments list using saved HS codes      │
 └──────────▲───────────────────────────────▲────────────────────────────────────────────┘
            │ remote manifest (version pins, canary % per tenant)   │ static assets
            │                                              S3 + CloudFront (immutable /remote/version/)
            ▼
   Node.js BFF (Fastify, TS) ── OIDC/tenant context · aggregation · SSE proxy · rate limits
            │
            ▼
   Python AI service (FastAPI)
     agent: extract attributes → retrieve → GRI reasoning → propose + alternatives → verify citations
       ├─ retrieval: BM25 + embeddings (pgvector/OpenSearch) over HTS + CROSS + tenant catalog → rerank
       ├─ models: Bedrock (frontier LLM) · fine-tuned small model (heading classifier, LoRA)
       └─ guardrails: citation verifier · PII scrub · tenant isolation
            │
   Postgres (RLS: tenants, products, decisions, audit) · object store (uploads)
   OTel traces (UI→BFF→AI→model) · eval CI gate · Lighthouse CI budgets · Pact contracts
```

**Tech choices**

| Choice | Why (tied to posting) |
|--------|----------------------|
| React + TypeScript; Module Federation (Rspack or webpack 5) | "modern UI frameworks … TypeScript"; "Micro Front Ends … low latency, scalability" |
| Angular remote (stretch S3) | Shows framework interop. The posting allows "React, Angular, Vue"; related TR products may mix frameworks |
| Node.js + Fastify BFF | "Node.js"; per-domain BFF keeps MFEs thin and secure |
| Python + FastAPI AI service | "Python"; the ecosystem for RAG and fine-tuning |
| Amazon Bedrock + a LoRA-fine-tuned small model | "fine-tuning"; TR's public AWS/Bedrock usage |
| pgvector or OpenSearch hybrid retrieval | RAG over authoritative content with citations |
| SSE streaming | Perceived latency in a customer-facing AI UI |
| Vitest, Playwright, Pact, pytest, Lighthouse CI | "test-driven development", release quality, performance budgets |
| Changesets/semantic-release + remote manifest canary | "release management" for independently deployed MFEs |
| OpenTelemetry + web-vitals | End-to-end latency visibility from the UI to the model |
| S3 + CloudFront, ECS Fargate, Terraform/CDK | "cloud platforms" |

**Repo structure** (pnpm/Nx or Turborepo monorepo)

```
tariffy/
├── apps/
│   ├── host-shell/            # React host, routing, auth, RUM, remote loader
│   ├── classification-mfe/    # remote
│   ├── copilot-mfe/           # remote (streaming agent panel)
│   ├── shipments-mfe/         # remote
│   └── bff/                   # Node/Fastify/TS
├── packages/
│   ├── design-system/         # shared components (singleton)
│   ├── contracts/             # TS types for exposed modules + API schemas (zod/OpenAPI)
│   └── telemetry/             # OTel + web-vitals helpers
├── services/
│   └── ai/                    # FastAPI: agent, retrieval, guardrails, finetune/, inference
├── data/                      # HTS ingestion, CROSS sample loader, golden-set builder
├── evals/                     # golden set, metrics, CI gate config
├── infra/                     # Terraform/CDK: S3+CloudFront, ECS, RDS, Bedrock IAM
├── release/                   # remote-manifest service/config, canary rules
├── tests/e2e/                 # Playwright across composed remotes
└── docs/                      # strategy, ADRs, risk register, engineering playbook, CONTRIBUTING-AI.md, domain primer
```

**Milestones**

| # | Milestone | Deliverable | Est. |
|---|-----------|-------------|------|
| M1 | MFE skeleton (TDD) | Host + 2 remotes via Module Federation, shared design system, contract types, Vitest + Playwright, Lighthouse CI budgets, independent deploy to S3/CloudFront (or local) | 4 evenings |
| M2 | Data + RAG baseline | HTS + CROSS sample ingestion; hybrid retrieval; prompt with enforced citations; golden set; **baseline top-1/top-3 accuracy** | 4 evenings |
| M3 | Agent + streaming UX + BFF | Node BFF with tenant context and SSE; agent workflow with human approve/edit; citation verifier; audit log; TTFT measured in the UI | 4 evenings |
| M4 | Fine-tune + eval gate | LoRA (or classifier) fine-tune; ablation table RAG vs. FT vs. hybrid; CI eval gate; OTel traces end to end | 4 evenings |
| S1 | Release management | Per-remote semantic versioning, remote manifest with tenant canary + rollback demo; Pact contract tests | stretch |
| S2 | Multi-tenancy | Postgres RLS, tenant catalogs in retrieval, per-tenant flags, SSO stub | stretch |
| S3 | Angular remote | An Angular remote composed in the React host (federation interop); measure overhead | stretch |

**Metrics to publish:**
- Classification: top-1 / top-3 HS-6 accuracy on held-out rulings (RAG-only vs. fine-tune vs. hybrid); citation faithfulness rate; abstention rate
- Latency: TTFT and full-response p50/p95 in the UI; BFF and AI service breakdown from traces
- Front end: host LCP/INP, JS shipped per route, remote load time; before/after optimizations (shared deps, preloading)
- Cost per classification by model choice
- Release: remotes deployable independently (count), rollback time, canary blast radius
- Test pyramid counts and coverage; contract-test count

**Design decisions to be ready to defend**
1. **Micro frontends vs. a modular monolith front end.** Team autonomy and independent releases vs. runtime overhead, duplicated dependencies, and UX consistency. How you keep latency low (shared singletons, preloading, route-level splitting, performance budgets) and when you'd merge remotes back.
2. **Where AI lives in the stack.** Thin MFE + BFF + a dedicated AI service vs. calling models from the BFF. Streaming end to end, tenant isolation, and reuse across products (e.g., a shared copilot remote used by several ONESOURCE apps).
3. **RAG vs. fine-tuning vs. both.** Show the ablation: fine-tuning for fast, cheap heading prediction; RAG for grounded rationale and citations; hybrid for accuracy. Discuss retraining cadence when tariff schedules change.
4. **Human-in-the-loop and citation enforcement** for high-stakes compliance outputs. Customs misclassification has penalties, so the product proposes, the human approves, and every suggestion is audited. Confidence thresholds and abstention.
5. **Release management for many remotes.** Version manifest with pinning and canary by tenant, contract tests as the compatibility guarantee, rollback without redeploying the host.

### 4.2 Side projects

- **MFE performance teardown** (weekend), covering #6 and #23: build the same 3-module app as (a) a single SPA, (b) Module Federation, and (c) import maps / single-spa. Measure JS shipped, LCP, INP, cold vs. warm navigation, and build/deploy independence. Deliverable: a write-up and table, "the latency cost of micro frontends and how to pay less of it." It directly supports the "streamline Micro Front Ends" responsibility.
- **AI-assisted TDD playbook** (weekend), covering #10 and #11: a short team playbook plus an experiment. Implement the same small feature twice (with and without an AI coding assistant), test-first, and record time, defects found by tests, and review findings. Deliverable: `CONTRIBUTING-AI.md` + results. It's a ready-made answer to "how would you mentor teams on AI dev tools and TDD?"

### 4.3 Presenting it

- README outline: problem (trade classification is slow, expert-heavy, and penalty-prone) → demo GIF → architecture (MFE + BFF + AI) → accuracy ablation → latency and web-vitals numbers → release and canary flow → design decisions (ADRs) → strategy and risk docs
- Demo: a 3-minute video. Paste a product description → copilot streams reasoning → HS-6 proposal with cited heading text and CROSS ruling → user edits and approves → audit view. Then deploy a new version of `copilot-mfe` to 10% of tenants and roll it back.
- Draft resume bullets:
  - Led the design of an AI-native classification workflow (React micro frontends, Node.js BFF, Python RAG + fine-tuned model) delivering **[X]% top-3 accuracy** with 100% cited rationale and streaming responses at **[Y] ms** time-to-first-token.
  - Re-architected the micro-frontend platform (Module Federation, shared singletons, performance budgets in CI), cutting LCP by **[Z]%** and enabling **[N]** independently released remotes with tenant-level canaries.
  - Raised engineering practice across a global team: TDD, contract testing, AI-assisted development guidelines, and release management, reducing escaped defects by **[A]%** and release lead time by **[B]%**.

## 5. Study plan

Evenings and weekends alongside full-time work, about 4 weeks. **Apply first (the listing closes 2026-12-03)**, then prep through the interview window.

| Week | Focus (gap) | Resources | Output / checkpoint |
|------|-------------|-----------|---------------------|
| 1 | Micro frontends + web performance (#6, #23) | Module Federation docs (module-federation.io); *Building Micro-Frontends* (Luca Mezzalira, O'Reilly); Rspack/webpack 5 federation guides; web.dev Core Web Vitals docs; Lighthouse CI docs | M1 + side project 1 started |
| 2 | RAG + citations + domain (#4, #18, #20) | Chip Huyen, *AI Engineering* (RAG and evaluation chapters); Anthropic/OpenAI prompt-engineering guides; USITC HTS documentation and General Rules of Interpretation; CBP CROSS rulings search | M2 baseline accuracy |
| 3 | Agents, streaming UX, fine-tuning (#5, #17, #21) | LangGraph (or similar) docs for human-in-the-loop; MDN Server-Sent Events docs; Hugging Face PEFT/LoRA docs; Amazon Bedrock docs (model invocation, fine-tuning/custom models) | M3 + M4 |
| 4 | Release management, TDD, leadership (#10, #11, #14) | *Accelerate*; Changesets / semantic-release docs; Pact docs; Kent Beck, *Test-Driven Development: By Example*; *The Staff Engineer's Path* (Tanya Reilly); TR CoCounsel / ONESOURCE press releases (product fluency) | S1 + story bank |

## 6. Interview prep

### Likely rounds
Recruiter/HR screen (about 45 min) → hiring manager (strategy, leadership, AI vision for Tax & Trade) → technical deep dive / system design (AI feature in an MFE SaaS) → hands-on coding or code review (TypeScript/React/Node or Python) → leadership/behavioral panel (EMs, architects, product) → senior leader final.

### Technical questions (derived from responsibilities)
- **AI integration into product**
  - Q: Design an AI copilot embedded across several ONESOURCE apps that answers tax/trade questions with citations and can execute multi-step workflows.
  - What a strong answer covers: a shared copilot MFE + platform AI service; tool/agent layer calling product APIs with the user's entitlements; RAG over authoritative content with citation enforcement; human approval for actions; streaming; tenant isolation; evals and monitoring; cost and latency budgets; phased rollout with feature flags.
  - Q: RAG, fine-tuning, or both for a new tax-determination assistant? How do you decide?
  - What a strong answer covers: knowledge freshness (rates and rules change → RAG), style/format/classification tasks (→ fine-tune), latency/cost, eval-driven decision, maintenance burden, governance.
  - Q: How do you prevent and detect hallucinated tax codes or rates in production?
  - What a strong answer covers: constrained generation against authoritative tables (tools, not free text); citation verification; confidence + abstention; human review for high impact; golden-set regression; production sampling and feedback loops; audit trail.
- **Micro frontends**
  - Q: Our MFE app is slow: 3 MB of JS, LCP at 5 s. Fix it.
  - What a strong answer covers: measure (RUM + lab); dedupe shared deps via singletons; split by route and lazy-load remotes; preload critical remotes; remove duplicated frameworks; SSR/streaming for the shell where possible; CDN caching with immutable versioned assets; performance budgets in CI; governance so teams don't regress.
  - Q: How do you version and release 20 micro frontends safely?
  - What a strong answer covers: semver contracts for exposed modules; a remote manifest with pinning; canary per tenant; contract tests; backward compatibility windows; observability per remote; rollback without a host redeploy; ownership boundaries.
- **Node/Python/back end**
  - Q: Design the BFF for a streaming AI feature. What breaks at scale?
  - What a strong answer covers: SSE/WebSocket connection management behind load balancers; timeouts and idle limits; backpressure; cancellation propagation to the model call; rate limiting per tenant; retries without duplicate charges; observability.
- **Enterprise SaaS**
  - Q: How do you isolate tenant data in retrieval and in prompts?
  - What a strong answer covers: tenant filters in the index (or separate indexes); RLS; never mixing tenant data in shared caches; logging and PII policies; model-provider data terms; audit.
- **Engineering practices**
  - Q: How would you introduce AI coding tools to a global team without lowering quality?
  - What a strong answer covers: guidelines (where allowed, review requirements, security/licensing), TDD as the guardrail, pilot and measure (cycle time, defects), share patterns, avoid individual surveillance metrics, iterate.
- **Coding warm-ups:** TypeScript (debounce/throttle, a streaming SSE parser, a typed event emitter), React (a performant virtualized list or a streaming chat component with cancel), Node (a rate limiter or retry with backoff), Python (a simple BM25 or chunker, recall@k), plus a code review of an MFE loader with a memory leak or race condition.

### System design prompts
- **"Design AI-assisted HS classification (or indirect-tax determination) for enterprise customers at scale."** Key points: ingestion of authoritative content and updates; retrieval + model strategy; agent with tools; HITL; tenant catalogs and prior decisions; latency budget; evals; audit and compliance; cost.
- **"Evolve a large Angular/React monolith front end into micro frontends without hurting performance or UX."** Key points: strangler approach; domain boundaries; shared design system; composition (client vs. edge vs. server); dependency sharing; routing; state and auth sharing; performance budgets; release process; team topology.

### Behavioral (mapped to posting's values/responsibilities)
| Theme from posting | Question | Story to prepare (STAR) |
|--------------------|----------|-------------------------|
| Define strategy aligned to business | A technical strategy you created that changed the roadmap. | Analysis, alignment, outcome |
| Mentor EMs, architects, developers globally | How you've grown leaders across time zones. | Specific mentees, mechanisms, results |
| Influence across org boundaries | Driving adoption of a standard across orgs you didn't run. | Coalition, data, persistence |
| Navigate ambiguity, data-driven decisions | A decision with incomplete data, and how you de-risked it. | Experiment, metrics, call made |
| Manage technical risk | A risk you caught early on a big initiative. | Mitigation, trade-offs |
| Translate business requirements | Turning a domain expert's workflow into a product feature. | Discovery, design, adoption |
| TR values: "Act Fast / Learn Fast", "Challenge (Y)our Thinking" | A time you changed your mind based on evidence. | What changed, impact |

### Questions to ask them
- Which AI features are in flight for Corporate Tax & Trade, and what would I own first?
- How does the team build on TR's central AI platforms (CoCounsel infrastructure, Open Arena) versus building locally?
- What's the current MFE architecture and its biggest pain (latency, releases, consistency)?
- How are AI features evaluated and approved for release here, and who signs off on risk?
- What does success look like at 6 and 12 months for this principal?
- How is the global team organized, and where do decisions get made?

## 7. Resume & application tailoring

- **Keywords to mirror (from posting):** technical leadership, software development strategy, AI projects, AI-native product experiences, LLMs, generative AI, prompt engineering, retrieval-augmented generation (RAG), fine-tuning, Micro Front Ends, low latency, scalability, user experience, React, Angular, Vue, TypeScript, Node.js, Python, AWS/Azure/GCP, scalable web-based solutions, customer-facing AI/ML, enterprise SaaS, mentoring engineering managers/architects/developers, globally distributed team, release management, AI dev tools, test-driven development, technical risk, cross-functional collaboration, data-driven decisions. Plus product vocabulary: Corporate Tax and Trade, ONESOURCE, CoCounsel, agentic AI.
- **Bullets to rewrite / emphasize:** Lead with **customer-facing GenAI features you shipped** (users, accuracy, latency). Show **front-end architecture at scale** (MFEs, performance wins). Show **multiplier impact** (EMs/architects mentored, practices adopted globally). Make the advanced degree visible, or address equivalence.
- **Cover note angle:** "I ship GenAI where customers feel it: grounded, cited, fast, inside enterprise SaaS front ends built to scale. Tariffy (link) is a micro-frontend trade-compliance workbench whose AI copilot classifies products to HS codes with cited rationale and human approval. I'd bring that full-stack AI depth, and a habit of raising engineering practice across distributed teams, to Corporate Tax & Trade's CoCounsel and ONESOURCE roadmap."

## 8. Timeline & checklist

- [ ] **Apply this week** (listing valid through 2026-12-03); note a Frisco location preference
- [ ] Add `profile.md` and fill in "Your level / Gap" in §2; decide how to address the "advanced degree" requirement if applicable
- [ ] Project M1–M2: MFE skeleton (TDD) + RAG baseline with golden set (weeks 1–2)
- [ ] M3–M4: agent + streaming UX + fine-tune ablation + eval gate; README + demo video (weeks 3–4)
- [ ] Side project: MFE performance teardown
- [ ] Read the Nov 2026 CoCounsel tax & compliance announcement and the ONESOURCE+ materials (product fluency for interviews)
- [ ] Resume tailored with keywords + measured bullets
- [ ] Referral outreach (TR Corporate Tax & Trade engineering; Frisco/Eagan offices)
- [ ] Mock interviews: AI-feature system design ×1, MFE architecture ×1, TS/React/Node coding ×1, leadership/influence behavioral ×2
