# Senior Cloud Engineer (AI Platform) — Texas Capital Bank

> Source: https://builtin.com/job/senior-cloud-engineer/12399667 · Captured: 2026-11-27 · Location: 2 unnamed locations, In-Office (HQ Dallas) · Level: Senior (8+ yrs) · Comp: not listed

> PERM ad check: **Not PERM**. No signals: no "foreign equivalent" or "progressive experience" wording, no ALL-CAPS labels, no street address or dollar-exact salary, no mail-in application. The posting has a selling tone, a preferred section, and a "role positioning" pitch.

## 1. Role snapshot

- **What the team does:** It builds the bank's shared cloud and **generative AI platform**: Bedrock model access behind a common gateway, RAG, and agent runtimes, plus the governance (identity, sandboxing, approvals, audit, evals, cost) that makes agents acceptable to security and **model risk** at a regulated bank. In 2026 the bank said it had built about 250 internal APIs for AI and an in-house multi-LLM platform. It plans to scale enterprise-wide agents for processes like **credit portfolio reviews** ([Q1 2026 coverage via CIO Dive](https://www.ciodive.com/news/texas-capital-picks-chief-digital-information-officer/825115/)).
- **What this hire will do day to day:**
  - Terraform the AWS foundation (accounts, VPCs, IAM, runtimes) with guardrails as code
  - Ship full-stack reference apps (Python/TS APIs, React UI, data layer) that teams copy
  - Build gateway, RAG, and agent-runtime components on Bedrock + LangGraph (+ OpenClaw where approved)
  - Wire in evals, token/cost telemetry, audit logs, and human-approval steps
  - Be on call, write ADRs, and face design reviews and auditors
- **What they're really hiring for:** (1) **a platform engineer who can make LLM agents safe enough for a bank**: least privilege, sandboxing, human-in-the-loop, auditability, and evals in CI. (2) **Breadth**: IaC → API → React → data → GenAI, owned end to end. The "role positioning" line says it directly: IaC + production API + front end + an LLM in a governed workflow.
- **Red flags / open questions:**
  - Scope is very wide (cloud foundation + full stack + AI platform + leadership). Ask what share of the work is AI platform vs general cloud.
  - The page names "2 locations" but no cities (likely Dallas HQ and another DFW site). Confirm the location and the in-office cadence.
  - What does OpenClaw "where approved" mean in practice? Is it in production, or still being evaluated by security?
  - Technology leadership changed recently: a new CDIO started July 2026, and Q3 2026 brought a reorg toward product delivery and data ([Q3 2026 call](https://s203.q4cdn.com/718923485/files/doc_financials/2026/q3/3Q26-Earnings-Call-Transcript_v2.pdf)). Ask how stable the team's charter is.
  - No visa statement. Confirm with the recruiter if it matters to you.

## 2. Requirements matrix

| # | Requirement | Type | Priority | Your level (fill in) | Gap | Proof to show |
|---|-------------|------|----------|------------|-----|---------------|
| 1 | AWS platform engineering: accounts, networking, IAM, containers/serverless, data stores (4+ yrs prod) | Hard skill | Must | | | Multi-account landing zone you built; VPC design; incident stories |
| 2 | Terraform / CloudFormation, guardrails as code | Hard skill | Must | | | Modules + policy-as-code (SCPs, OPA/Checkov) blocking bad changes in CI |
| 3 | Full stack: Python/Java/TS backend, React, relational + NoSQL | Hard skill | Must | | | Shipped end-to-end app with tests; schema design |
| 4 | Bedrock GenAI apps: RAG, vector search, guardrails, prompt management | Hard skill | Must (repeated) | | | Production RAG with retrieval metrics; Bedrock Guardrails configured |
| 5 | LangChain / LangGraph / OpenClaw, incl. security and operational limits | Hard skill | Must | | | LangGraph agent with checkpoints, interrupts, and tool scoping; can explain the failure modes |
| 6 | Governed agents: least-privilege tool identity, sandboxing, human approval, audit logs, threat modeling | Domain | Must (core) | | | Threat model doc (prompt injection, exfiltration, excessive agency) + controls implemented |
| 7 | Automated evals (quality, accuracy, safety, drift) as CI regression tests | Hard skill | Must | | | Eval suite gating merges; drift dashboard |
| 8 | LLM observability and FinOps: latency, tokens, errors, cost by team/use case | System/scale | Must | | | Per-tenant cost attribution dashboard; a model-routing decision backed by data |
| 9 | Containers, K8s or serverless, CI/CD, cloud observability | Hard skill | Must | | | Paved-road pipeline, SLOs, on-call stories |
| 10 | Cloud security: IAM, network isolation, secrets, data protection | Hard skill | Must | | | PrivateLink/VPC endpoints, KMS, Secrets Manager, no public egress for agents |
| 11 | On-call, incident leadership, corrective actions | System/scale | Must | | | Postmortems you led |
| 12 | Technical leadership: mentoring, ADRs, design reviews, auditors, skeptical evaluation of tools | Soft skill | Must | | | ADRs written; a time you said "not ready" and why |
| 13 | 8+ yrs SWE/cloud; Bachelor's or equivalent | Credential | Must | | | — |
| 14 | Regulated industry; auditors / model risk (SR 11-7 style) | Domain | Strong (preferred) | | | Worked with compliance; model documentation |
| 15 | MCP, agent identity patterns, multi-agent designs | Hard skill | Strong (preferred) | | | MCP servers with per-tool auth; supervisor/worker graph |
| 16 | Eval tooling, open-weight hosting/fine-tuning, inference cost optimization | Hard skill | Strong (preferred) | | | Routing small/large models; cost per task cut by X% |
| 17 | AWS Pro/Specialty cert | Credential | Nice | | | SA Pro / DevOps Pro / ML cert |
| 18 | Policy-based authorization for agent actions (e.g. Cedar / Amazon Verified Permissions)* | Domain | Strong | | | Amount caps / action policies enforced outside the LLM |
| 19 | Bedrock AgentCore (runtime, identity, gateway, memory)* | Hard skill | Strong | | | Deployed an agent on AgentCore or can compare it to self-hosted LangGraph |
| 20 | Data governance for RAG: PII redaction, document-level ACLs in retrieval, data residency* | Domain | Strong | | | Retrieval filtered by user entitlements; PII test cases |
| 21 | Banking workflows: credit review, KYC/AML, treasury ops* | Domain | Nice | | | Project in that domain |

_Inferred (not stated) requirements are marked with *._ Depth matters most on #4–#8. They make up the distinctive half of the role, and most cloud engineers are weaker there than on #1–#3.

## 3. Company & team research

- **Product / tech context:** Texas Capital is a Dallas-based commercial/corporate bank (~2,100 employees) that has spent about five years on a cloud-native rebuild. The CEO's 2026 letter names building systems and training staff on AI as top investment priorities ([2026 look-ahead](https://texascapitalbank.com/insights/look-ahead-rob-c-holmes-2026)). Its three-pronged AI strategy: scale enterprise agents (e.g. credit portfolio reviews), build agents in-house, and selectively buy third-party AI ([CIO Dive](https://www.ciodive.com/news/texas-capital-picks-chief-digital-information-officer/825115/)).
- **Stack evidence:**
  - An AWS-community write-up describes a Texas Capital pattern for **autonomous banking-decision agents with rollback when trust drops**. It uses **Bedrock AgentCore, DynamoDB, Neptune, EKS-hosted Apache Fineract, and Cedar policies for amount caps** ([aws-news.com](https://aws-news.com/article/01a10c1b-942e-3fdb-e2f5-3f34f8ef9b6d)). It's a blog-style source, so treat it as indicative, but it lines up closely with this posting.
  - TCB AI product manager postings mention AWS Bedrock, agentic AI, LangChain, LangGraph, and Strands ([Teal listing](https://www.tealhq.com/job/ai-product-manager_7ea1a64e68e8c9ff1f9853b297931281450e5)).
  - OpenClaw is the widely adopted open-source persistent agent runtime. Enterprises run it only behind heavy hardening: sandboxing, skill vetting, runtime credential injection, and identity integration ([CSA hardening guide](https://labs.cloudsecurityalliance.org/agentic/agentic-openclaw-hardening-guide-v1/), [TechTarget CISO guide](https://www.techtarget.com/cybersecurity/tip/OpenClaw-security-best-practices-for-CISOs), [OpenAI on securing persistent agents](https://developers.openai.com/blog/securing-persistent-agents-like-openclaw-at-openai)). "Where approved" in the posting means you must be able to talk about these limits.
- **Interview process (reported):** Recruiter screen → behavioral round → technical round with several interviewers → in-person final ("Superday" or onsite). The process has taken anywhere from 2 weeks to 2 months, and the sample is small ([Glassdoor](https://www.glassdoor.com/Interview/Texas-Capital-Interview-E12089-RVW103630778.htm), [Interview Query](https://www.interviewquery.com/interview-guides/texas-capital-bank-software-engineer)). Expect the technical panel to probe AWS design and a GenAI system design more than LeetCode at this level.
- **Recent news worth mentioning:** Mo Jamous (ex-U.S. Bank) joined as Chief Digital & Information Officer in July 2026, owning tech strategy and AI ([Banking Dive](https://www.bankingdive.com/news/texas-capital-mo-jamous-chief-digital-information-officer-us-bank-alum/825146/)). On the Q3 2026 call, the bank described a tech-leadership reorg around product delivery and data infrastructure, after record adjusted EPS ([transcript](https://s203.q4cdn.com/718923485/files/doc_financials/2026/q3/3Q26-Earnings-Call-Transcript_v2.pdf)).

## 4. Proposed project

### 4.1 Flagship: **Covenant**, a governed agent platform for commercial credit reviews

**Pitch:** A small version of TCB's stated agent use case. An agent reviews a commercial loan portfolio: it reads borrower financials and loan agreements through Bedrock RAG and checks covenants with tools. It then *proposes* risk-rating changes, which a human must approve. Everything runs behind a model gateway with per-team cost tracking, Cedar-enforced action limits, sandboxed tools, full audit logs, and an eval suite that gates every merge. All of it is Terraformed on AWS.

**Requirement coverage**

| Requirement | Where the project proves it |
|-------------|-----------------------------|
| #1 AWS platform | Terraform: 2 accounts (`platform`, `workload`) under an AWS Organization, VPC with private subnets only, VPC endpoints for Bedrock/S3/DynamoDB/Secrets Manager, ECS Fargate (or EKS) runtimes |
| #2 IaC + guardrails as code | Terraform modules; SCPs (deny public S3, deny Bedrock models outside an allowlist); Checkov/OPA in CI that fails on violations |
| #3 Full stack | FastAPI (Python) agent API + TypeScript model gateway; React reviewer console (approve/reject proposals, see evidence and audit trail); Postgres (loans, proposals) + DynamoDB (sessions, audit index) |
| #4 Bedrock RAG / guardrails / prompts | Bedrock Knowledge Bases (or OpenSearch Serverless vectors) over synthetic loan agreements and financials; **document-level ACL filtering** by user entitlements; Bedrock Guardrails (PII, denied topics, contextual grounding); Bedrock Prompt Management with versioned prompts |
| #5 LangGraph (+ limits) | LangGraph supervisor graph: `retrieve → analyze_covenants → propose_rating → interrupt(human_approval) → commit`. Postgres checkpointer, so runs resume after the approval wait. README section "where LangGraph breaks" |
| #6 Governed agents | Each tool is an **MCP server with its own IAM role** (read-only financials, calculator, write-proposal). **Cedar / Amazon Verified Permissions** enforces "agent may propose, never commit; rating change ≤ 2 notches; loans > $X need 2 approvers". Code tools run in a sandbox (Fargate task without network, or Firecracker via AgentCore Code Interpreter). Append-only audit log of prompts, retrieved chunks, tool calls, and outputs (S3 Object Lock). `docs/threat-model.md` covers prompt injection via uploaded docs, exfiltration, and excessive agency |
| #7 Evals in CI | Golden set of ~100 review cases with expected covenant breaches; metrics for retrieval recall@k, faithfulness, correctness of breach detection, and a **prompt-injection red-team set** (malicious text in borrower docs). GitHub Actions blocks merges on regression. A nightly drift job |
| #8 Observability + cost | Gateway emits OTel spans with `team`, `use_case`, `model`, `tokens_in/out`, `cost_usd`. CloudWatch/Grafana dashboards; budget alarms per team; a model routing experiment (Haiku-class vs Sonnet-class) with a cost/quality table |
| #9 CI/CD + observability | GitHub Actions → ECR → deploy with traceable change IDs (commit ↔ deploy ↔ eval report); SLOs on gateway latency and availability |
| #10 Security | No internet egress from agent subnets; KMS CMKs; Secrets Manager with runtime injection; IAM Access Analyzer clean |
| #11 Incident | `docs/incidents/`: 2 game-day postmortems (Bedrock throttling → gateway fallback; poisoned document → guardrail catch) |
| #12 Leadership | `docs/adr/` (5+ ADRs) plus a short "model risk submission" doc, written as if for an auditor |
| #14 Regulated | Model inventory card, approval workflow, and audit trail mapped to SR 11-7-style model risk expectations |
| #15 MCP / agent identity / multi-agent | MCP tool servers, a per-agent identity (workload identity → STS session tags), supervisor + specialist agents |
| #18–19 Cedar / AgentCore | Cedar policies; stretch: deploy the same graph on Bedrock AgentCore Runtime and compare |

**Architecture**

```
 React Reviewer Console ──OIDC (Cognito)──► Agent API (FastAPI, Fargate)
                                              │  LangGraph supervisor
                                              │   ├─ retrieve ──► Bedrock KB / OpenSearch Serverless (ACL-filtered)
                                              │   ├─ analyze ──► MCP: financials-reader (IAM role A, read-only)
                                              │   ├─ compute ──► MCP: sandboxed calculator (no network)
                                              │   ├─ propose ──► Cedar/AVP check ──► MCP: proposal-writer (role B)
                                              │   └─ interrupt ⇢ human approval (console) ⇢ commit
                                              ▼
                               Model Gateway (TS) ── quotas, routing, Bedrock Guardrails
                                      │  └─► Amazon Bedrock (allowlisted models via VPC endpoint)
                                      ▼
            OTel ► CloudWatch / Grafana (latency, tokens, $ by team/use case)
            Audit log ► Kinesis Firehose ► S3 (Object Lock) ► Athena queries
 State: Postgres (loans, proposals, LangGraph checkpoints) · DynamoDB (sessions)
 Infra: Terraform (2 accounts, SCPs, private VPC) · GitHub Actions (tests, Checkov, eval gate)
```

**Tech choices**

| Choice | Why (tied to posting) |
|--------|----------------------|
| Amazon Bedrock + Knowledge Bases + Guardrails + Prompt Management | Named explicitly (#4) |
| LangGraph | Named. Its interrupts and checkpoints fit the human-approval requirement |
| Custom TypeScript model gateway | The posting says "common model gateway" and lists TypeScript. It's the natural place for quotas and cost attribution. Alternative: LiteLLM proxy, which you should be able to compare against |
| MCP tool servers, each with its own IAM role | Preferred qual (MCP, agent identity). Makes least privilege concrete |
| Cedar / Amazon Verified Permissions | Policy enforced outside the LLM. Matches the TCB agent pattern write-up |
| Terraform + SCPs + Checkov | "Guardrails as code" |
| ECS Fargate (EKS optional) | "Containers, Kubernetes or serverless". Fargate keeps cost and complexity low for the MVP |
| React + Postgres + DynamoDB | "Modern front end, relational and NoSQL" |
| promptfoo or Ragas + pytest in GitHub Actions | "Regression tests in the delivery pipeline" |

**Repo structure**

```
covenant/
├── infra/                 # Terraform: org/accounts, network, iam, bedrock, data, runtimes
│   └── policies/          # SCPs, Checkov/OPA rules
├── gateway/               # TypeScript model gateway (quotas, routing, cost, OTel)
├── agent/                 # Python: LangGraph graph, API, checkpointer
├── tools/                 # MCP servers: financials-reader, calculator (sandboxed), proposal-writer
├── policies/              # Cedar schema + policies + tests
├── web/                   # React reviewer console
├── data/                  # synthetic loan agreements, financials, generator
├── evals/                 # golden set, red-team set, runners, thresholds
├── observability/         # dashboards, alarms, SLOs
├── docs/                  # adr/, threat-model.md, model-card.md, incidents/
└── .github/workflows/
```

**Milestones**

| # | Milestone | Deliverable | Est. |
|---|-----------|-------------|------|
| M1 | RAG core | Synthetic data generator (20 borrowers, agreements + financials); Bedrock KB ingestion; FastAPI `/ask` with citations; first 30 golden eval cases + retrieval recall metric | 3 evenings |
| M2 | Governed agent | LangGraph graph with 3 MCP tools, Cedar checks, human-approval interrupt, Postgres checkpointer, audit log to S3 | 4 evenings |
| M3 | Gateway + cost | TS gateway with team/use-case tagging, quotas, Guardrails, OTel; cost dashboard; Haiku-vs-Sonnet routing table | 3 evenings |
| M4 | Paved road | Terraform for all of it (private VPC, endpoints, SCPs), GitHub Actions with Checkov + eval gate + red-team set; React console MVP | 4 evenings |
| S1 | Security depth | Threat model doc, 25-case prompt-injection suite, sandboxed code tool, Access Analyzer clean, 2 game-day postmortems | 1 week |
| S2 | AgentCore comparison | Same graph on Bedrock AgentCore Runtime + Identity; ADR comparing it to self-hosting | 3 evenings |
| S3 | Multi-agent + drift | Supervisor with specialist sub-agents; nightly drift eval; model-card for "model risk review" | 3–4 evenings |

MVP (M1–M4) takes about 2 weeks of evenings. Keep Bedrock spend low with small models in dev and a budget alarm.

**Metrics to publish**
- Retrieval recall@5 and answer faithfulness on the golden set; covenant-breach detection precision/recall
- Prompt-injection red-team block rate (target ≥ [95]%), and the false-positive rate on clean documents
- p50/p95 latency per graph step and end to end; gateway overhead in ms
- Cost per completed review by model route, and the % saved by routing
- Infra: `terraform apply` from zero in [N] min; CI duration; number of policy violations blocked in a demo PR
- Audit completeness: 100% of tool calls traceable to prompt, user, and approval

**Design decisions to be ready to defend**
1. **Where policy lives:** Cedar outside the model vs relying on the system prompt or guardrails. Why the LLM must never be the enforcement point.
2. **Tool identity:** per-tool IAM roles and session tags vs one agent role. On-behalf-of user vs agent-as-service-principal, and how audit attributes actions.
3. **Human-in-the-loop design:** which actions are "consequential", approval UX, the risk of rubber-stamp fatigue, and LangGraph checkpoint and resume semantics.
4. **Gateway: build vs buy** (custom TS vs LiteLLM vs Bedrock-native features): quotas, attribution, fallback on throttling, provider lock-in.
5. **Eval gating:** which metrics block a merge, how golden sets stay representative, LLM-as-judge reliability, drift detection cadence.

### 4.2 Side projects

- **OpenClaw hardening lab** (weekend), covering #5 "OpenClaw … security and operational limits": run OpenClaw in a locked-down container (no default egress, allowlisted domains, read-only filesystem, runtime-injected credentials, skill allowlist). Following the [CSA hardening guide](https://labs.cloudsecurityalliance.org/agentic/agentic-openclaw-hardening-guide-v1/), try 5 attacks (malicious skill, injected web content, credential read, exfil via messaging, persistence) and document which controls stop each. Deliverable: a write-up titled "Is OpenClaw ready for a bank? Not without X, Y, Z". It directly answers the posting's "say plainly when something isn't ready".
- **AWS landing-zone guardrails** (weekend), covering #1/#2 depth: a Terraform module set for an AWS Organization with SCPs, IAM Identity Center, centralized CloudTrail/Config, and a Config rule pack. Show a PR blocked by Checkov and an action blocked by an SCP. Doubles as SA Pro exam prep.

### 4.3 Presenting it

- README outline: problem (governed agents in a bank) → 90-second demo video (agent proposes a downgrade, Cedar blocks a 3-notch change, a human approves, the audit trail appears) → architecture → eval and cost tables → threat model summary → ADRs → what's next
- Draft resume bullets:
  - Built a governed credit-review agent platform on Amazon Bedrock + LangGraph with MCP tools, per-tool IAM roles, Cedar policy enforcement, and human-approval checkpoints. 100% of tool calls are audit-traceable, and it blocked **[95]%** of a prompt-injection red-team suite.
  - Designed a TypeScript model gateway with per-team quotas, Bedrock Guardrails, and OTel cost attribution. Model routing cut cost per review by **[X]%** at equal eval scores.
  - Terraformed a private, multi-account AWS environment (VPC endpoints, SCPs, Checkov) with CI eval gates that block quality regressions. Rebuilds from zero in **[N]** minutes.

## 5. Study plan

Ranked by priority × likely gap. Assumes about 8–10 hrs/week.

| Week | Focus (gap) | Resources | Output / checkpoint |
|------|-------------|-----------|---------------------|
| 1 | Bedrock RAG, KB, Guardrails, Prompt Mgmt (#4) | [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html) (Knowledge Bases, Guardrails, Prompt Management chapters); aws-samples Bedrock repos on GitHub | M1 |
| 2 | LangGraph + MCP + agent security (#5, #6, #15) | [LangGraph docs](https://langchain-ai.github.io/langgraph/) (human-in-the-loop, persistence); [MCP spec](https://modelcontextprotocol.io/); OWASP Top 10 for LLM Applications; Simon Willison's writing on the "lethal trifecta" and prompt injection | M2; threat model draft |
| 3 | Evals + LLM observability/cost (#7, #8) | promptfoo / Ragas docs; Bedrock model evaluation docs; OpenTelemetry GenAI semantic conventions | M3; eval gate in CI |
| 4 | AWS foundations depth (#1, #2, #10) | AWS Well-Architected (Security + Reliability pillars); AWS Security Reference Architecture; Terraform AWS provider docs; Checkov docs | M4; landing-zone side project |
| 5 | Regulated AI + leadership (#12, #14) | Federal Reserve **SR 11-7** (model risk management guidance); NIST AI RMF 1.0; write 3 ADRs | Model card + ADRs |
| 6 | OpenClaw + AgentCore (#5, #19) | OpenClaw docs; [CSA OpenClaw hardening guide](https://labs.cloudsecurityalliance.org/agentic/agentic-openclaw-hardening-guide-v1/); Bedrock AgentCore docs | Hardening lab write-up; S2 |
| 7 | Interview drills | GenAI system design mocks; AWS architecture mocks; behavioral stories | 2 mocks |

## 6. Interview prep

### Likely rounds
Recruiter screen → behavioral / hiring manager → technical panel (AWS architecture, GenAI/agents, coding in Python or TS, possibly IaC review) → in-person final / "Superday" with the team and leadership.

### Technical questions (derived from responsibilities)
- **Governed agents**
  - Q: An agent can read loan documents and send emails. Walk me through how a malicious borrower PDF could exfiltrate data, and how you'd stop it.
  - Strong answer covers: indirect prompt injection; the lethal trifecta (private data + untrusted content + outbound channel); break one leg (no outbound, or human approval on egress); per-tool least privilege; output filtering; guardrails as defense in depth, not the control; red-team tests in CI.
  - Q: How do you decide which agent actions need human approval?
  - Strong answer covers: reversibility, dollar and customer impact, regulatory significance; policy-driven (Cedar) rather than hard-coded; approval fatigue; audit.
  - Q: The agent acts for a user. Whose identity calls the downstream API?
  - Strong answer covers: on-behalf-of token exchange vs service principal; STS session tags; attribution in CloudTrail; scoping per tool.
- **RAG**
  - Q: Retrieval quality dropped after re-indexing. How do you find out why?
  - Strong answer covers: golden-set recall@k, chunking/embedding model change, metadata filters, the ACL filter bug that leaks or hides docs, drift dashboards.
  - Q: How do you make sure a banker only retrieves documents they're entitled to?
  - Strong answer covers: metadata-filtered retrieval at query time vs per-tenant indices; never filter post-generation.
- **LangChain / LangGraph / OpenClaw limits**
  - Q: What wouldn't you trust LangGraph or OpenClaw to do in production at a bank?
  - Strong answer covers: abstraction leakiness and version churn, long-running state, non-determinism, OpenClaw's broad local access and skill supply chain, exposed gateways. When you'd choose AgentCore or a thin custom loop instead.
- **Cost / observability**
  - Q: Bedrock spend doubled this month. Find out why and stop it.
  - Strong answer covers: per-team/use-case attribution at the gateway, token-per-request outliers (runaway agent loops, giant contexts), max-iteration caps, caching, model routing, quotas and budget alarms.
- **AWS platform**
  - Q: Design network isolation for an AI workload that must never reach the public internet.
  - Strong answer covers: private subnets, VPC endpoints/PrivateLink for Bedrock/S3/STS, egress-deny SCPs, endpoint policies, DNS.
  - Q: How do you enforce "only approved models" across 30 accounts?
  - Strong answer covers: SCP condition on `bedrock:InvokeModel` resource ARNs, the gateway as the only path, Config rules, detective controls.
- **Coding:** Python or TypeScript practical tasks, e.g. a token-bucket rate limiter per team, a retry/fallback wrapper for throttled model calls, chunking with overlap, JSON-schema validation of tool outputs. Possibly reviewing a Terraform snippet for security issues.

### System design prompts
- **Design an enterprise model gateway for 40 teams on Bedrock.** Cover: auth, quotas, routing and fallback, guardrails, prompt/response logging with PII redaction, cost attribution, latency overhead, availability, change management for new models.
- **Design a governed agent for commercial credit portfolio reviews.** Cover: data access and entitlements, tool design, policy enforcement, HITL, audit, evals and model-risk approval, rollout (shadow → assisted → partial autonomy), kill switch.
- **Paved road for GenAI apps:** what a team gets from a template repo (IaC, CI eval gate, observability, guardrails), and how you keep 20 teams compliant without becoming a bottleneck.

### Behavioral (mapped to posting's values/responsibilities)
| Theme from posting | Question | Story to prepare (STAR) |
|--------------------|----------|-------------------------|
| "Say plainly when something isn't ready" | Tell me about a time you pushed back on adopting a tool or technology. | Evaluation criteria, evidence, outcome |
| Represent the platform with auditors / model risk | Explain a technical system to a non-technical risk or compliance reviewer. | Documentation and controls story |
| Incident leadership + corrective actions | Walk through an incident you led end to end. | Detection → mitigation → RCA → actions tracked to done |
| Mentoring / raising standards | How have you raised engineering standards on a team? | Code review, reference implementations, ADRs |
| Cross-team collaboration (security, data, app teams) | A time security blocked your launch. | How you found the shared path |

### Questions to ask them
- Which agent use cases are in production today, and what's the current human-approval model?
- Is OpenClaw approved anywhere yet? What did security require?
- Is the model gateway built in-house or bought? What's on its roadmap?
- How does model risk review GenAI changes, and how long does approval take?
- How is the team organized after the Q3 2026 tech reorg, and who does it report to under the new CDIO?
- What does on-call look like for the AI platform?

## 7. Resume & application tailoring

- **Keywords to mirror (from posting):** AWS, Amazon Bedrock, RAG, vector search, knowledge bases, guardrails, prompt management, model gateway, LangChain, LangGraph, OpenClaw, MCP, agent identity, multi-agent, least privilege, sandboxing, human-in-the-loop, audit logging, threat modeling, prompt injection, evaluation, drift, token usage, cost controls, Terraform, CloudFormation, guardrails as code, Kubernetes, serverless, CI/CD, SLOs, on-call, incident response, Python, Java, TypeScript, React, relational/NoSQL, IAM, network isolation, secrets management, data protection, ADRs, model risk, regulated.
- **Bullets to rewrite / emphasize:** Lead with GenAI work that reached **production**, with users, evals, and cost numbers. Make security controls explicit rather than implied. Show the end-to-end span (IaC → API → UI). Quantify incidents led and SLOs owned. Any regulated-industry or audit exposure goes near the top.
- **Cover note angle:** "I build AI systems that a risk committee can say yes to. My recent project is a governed credit-review agent on Bedrock and LangGraph, with per-tool IAM, Cedar-enforced limits, human approval, and an eval gate in CI. That's the platform your role describes, and I'm equally comfortable in the Terraform underneath it and the React console on top."

## 8. Timeline & checklist

- [ ] Fill in "Your level" in §2 (or add a `profile.md` at the repo root so future guides are tailored)
- [ ] Confirm the two office locations, the in-office cadence, and sponsorship (if relevant) with the recruiter
- [ ] Project M1–M2 done and pushed (week 1–2): early, because the posting is only 6 days old
- [ ] Apply early with M1–M2 linked; finish M3–M4 before the technical panel
- [ ] OpenClaw hardening write-up published
- [ ] Resume tailored with measured numbers
- [ ] Applied (date: …)
- [ ] Referral outreach (TCB engineers in Dallas working on cloud or AI platform)
- [ ] Mock interviews: technical ×2 (AWS architecture, governed-agent deep-dive), system design ×1 (model gateway), behavioral ×1 ("not ready" pushback + incident)
- [ ] Optional: AWS SA Pro or ML Specialty scheduled
