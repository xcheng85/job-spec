# Senior Full Stack Engineer (Authorization Team) — Fidelity Investments

> Source: https://builtin.com/job/senior-full-stack-engineer/11993963 · Captured: 2026-11-27 · Location: Westlake, TX (in-office, moving to full-time onsite) · Level: Senior · Comp: not listed · No visa sponsorship

> PERM ad check: **Not PERM**. None of the signals are present: there is a real team description, a "preferred" section, a selling tone, Built In/ATS distribution, no dollar-exact salary, no "foreign equivalent" or "progressive experience" wording, and the page explicitly says Fidelity will not sponsor. Sibling roles on the same team at Senior, Principal, and Director level also suggest real headcount growth.

## 1. Role snapshot

- **What the team does:** It owns the central authorization decision service ("can principal X do action Y on data Z?") that most Fidelity brokerage platforms call. That covers both *functional* checks (can this user place an options trade?) and *data* checks (can this advisor see this account?). A sibling Principal posting on the same Brokerage Authorization team says they are **moving authorization from mainframe to cloud-native** and lists **OpenFGA / ReBAC** as highly desirable ([Principal posting](https://jobs.fidelity.com/en/jobs/2132698/principal-full-stack-engineer/)).
- **What this hire will do day to day:**
  - Build and extend authorization services in Go or Java: models, check APIs, caching, and token handling (JWT/OAuth 2.0)
  - Deploy and operate them on AWS EKS through CI/CD and IaC
  - Instrument with OpenTelemetry, build dashboards and alerts in Datadog, Splunk, or OpenSearch, and own SLOs
  - Take production triage and RCA shifts for a service on the critical path of every brokerage request
  - Partner with consuming platform teams on onboarding and security patterns
- **What they're really hiring for:** (1) **an authorization domain expert** who can design RBAC→ReBAC models and token flows, and (2) **an SRE-minded backend engineer** who runs a tier-0, latency-sensitive service on EKS with strong observability. Despite the title, nothing in the posting is front-end.
- **Red flags / open questions:**
  - "Full Stack" title with an all-backend/SRE posting. Ask how much UI work there is (likely an admin or policy-management console at most).
  - The master's degree is "a plus" in one place and "required" in another. Clarify with the recruiter.
  - The onsite mandate: Westlake isn't on the first 5-day list (Boston, Merrimack, KY, NM), but the posting says onsite is phasing in ([InvestmentNews](https://www.investmentnews.com/ria-news/fidelity-requiring-full-time-office-return-for-thousands-of-us-workers/266404)).
  - On-call expectations and rotation size for a globally distributed team.
  - Does OpenFGA run in production today, or is it still being evaluated? Is the legacy (mainframe) engine still the source of truth?

## 2. Requirements matrix

| # | Requirement | Type | Priority | Your level (fill in) | Gap | Proof to show |
|---|-------------|------|----------|------------|-----|---------------|
| 1 | RBAC / ReBAC model design and implementation | Domain | Must (core, repeated) | | | Shipped authz model; can whiteboard a Zanzibar-style tuple model and its tradeoffs |
| 2 | JWT-based authorization and OAuth 2.0 flows | Domain | Must | | | Implemented token validation, scopes/claims mapping, JWKS rotation; can explain the grant types |
| 3 | Java or Go (2–4 yrs), SDLC focus | Hard skill | Must | | | Production service in Go/Java with tests and CI |
| 4 | AWS development, resilient AWS platforms (2+ yrs) | Hard skill | Must | | | Multi-AZ design, IaC, failure-mode reasoning |
| 5 | Kubernetes deployment and support (2–4 yrs), EKS | Hard skill | Must | | | Helm/Kustomize, HPA, PDBs, probes, rollout strategy, real incident stories |
| 6 | Observability: expert in one of OTel / Datadog / Splunk / OpenSearch | Hard skill | Must | | | Built dashboards, SLOs, and alerts that caught real incidents |
| 7 | Monitoring, logging, alerting for distributed systems at scale | System/scale | Must | | | SLO-based alerting, cardinality management, trace-driven debugging |
| 8 | Production support / SRE, triage and RCA under pressure (5+ yrs) | System/scale | Must | | | Incident stories with timeline, root cause, and the systemic fix |
| 9 | CI/CD, DevOps, automation | Hard skill | Must | | | Pipelines with tests, security scans, progressive delivery |
| 10 | Python / Shell scripting | Hard skill | Must | | | Ops tooling, log analysis scripts |
| 11 | Large datasets with query languages and visualization | Hard skill | Must | | | SQL/PPL/SPL queries over audit/decision logs, dashboards |
| 12 | Communication and influencing, Agile, self-starter | Soft skill | Must | | | Stories of driving adoption across teams |
| 13 | Bachelor's in CS/related; Master's (ambiguous) | Credential | Must / Strong | | | — |
| 14 | AWS / EKS certification | Credential | Nice (preferred) | | | AWS SAA or DevOps Pro cert |
| 15 | OpenFGA / Zanzibar-style ReBAC platforms* | Domain | Strong (from sibling posting) | | | Built an OpenFGA model + Check/ListObjects integration |
| 16 | Low-latency, high-QPS decision service design: caching, consistency, fail-closed* | System/scale | Strong | | | p99 numbers, cache invalidation story, the "new enemy" problem |
| 17 | Legacy→cloud authz migration: shadow mode, decision parity, strangler pattern* | System/scale | Strong | | | Shadow-eval diff pipeline with parity metrics |
| 18 | Audit and compliance for authz decisions (FINRA/SEC context)* | Domain | Strong | | | Immutable decision log, explain-why API |
| 19 | Fine-grained delegation in brokerage (advisors, POA, households, entitlements)* | Domain | Nice | | | Model these relationships in your project |

_Inferred (not stated) requirements are marked with *._ The Must items are dense. Depth matters most on #1, #2, #5, #6, and #8, because the posting repeats them.

## 3. Company & team research

- **Product / tech context:** Fidelity Brokerage is one of the largest US retail brokerages (~23M individual investors). The Authorization team is in Shared Services Engineering, so it is a **platform team** whose consumers are other engineering teams. Expect concerns about API stability, backward compatibility, onboarding, and multi-tenant SLOs.
- **Stack evidence:**
  - This posting: Go/Java, AWS EKS, OTel, Datadog/Splunk/OpenSearch.
  - The sibling **Principal Full Stack Engineer** posting (same Brokerage Authorization team) describes moving authorization **from mainframe to cloud-native architectures** and calls **OpenFGA or comparable ReBAC platforms** "highly desirable" ([link](https://jobs.fidelity.com/en/jobs/2132698/principal-full-stack-engineer/)). A **Director of Software Engineering** posting on the core authorization team also lists RBAC/ReBAC, with OpenFGA a plus ([link](https://jobs.fidelity.com/en/jobs/2132692/director-software-engineering/)). Hiring at three levels on one team suggests a funded modernization program.
  - Background: OpenFGA is a CNCF project modeled on Google's Zanzibar ([OpenFGA: Zanzibar concepts](https://openfga.dev/docs/learn/zanzibar), [Thoughtworks Radar](https://www.thoughtworks.com/radar/languages-and-frameworks/openfga)).
- **Interview process (reported):** Usually 2–4 rounds over about 3 weeks: a recruiter screen, a ~1-hr technical video call with an engineer, a resume or project deep-dive with the hiring manager, and sometimes live coding with principal engineers. Some reports mention a HireVue behavioral step. Coding is typically easy–medium DSA plus Java/OOP and SQL fundamentals ([Interview Query guide](https://www.interviewquery.com/guides/fidelity-software-engineer?exp_page=2), [Glassdoor reports](https://www.glassdoor.com/Interview/Fidelity-Investments-Interview-E2786-RVW29814049.htm)). These are anecdotal and vary by team. Expect the deep-dive to be about authz and ops for this role.
- **Recent news worth mentioning:**
  - In 2026 Fidelity reorganized ~25k roles into an "evolved Technology and Product Operating model" (effective June 1). It cut ~1,000 jobs globally while planning ~1,300 new tech/product hires by year end ([People Matters](https://www.peoplematters.in/news/strategic-hr/fidelity-to-cut-around-1000-jobs-as-it-revamps-technology-operating-model-49626)).
  - A 5-day in-office mandate started September 2026 at Boston, Merrimack, KY, and NM ([Boston.com](https://www.boston.com/news/local-news/2026/04/29/fidelity-to-bring-employees-back-to-the-office-5-days-a-week/?sfmc_id=17093515), [Allwork](https://allwork.space/2026/05/fidelity-ends-hybrid-work-for-21000-employees/)).
- **Thin spots:** I found no public Fidelity engineering blog or conference talk on their authorization platform, so stack details beyond the postings are unconfirmed.

## 4. Proposed project

### 4.1 Flagship: **Ledgerline Authz**, a Zanzibar-style authorization service for a mock brokerage

**Pitch:** A Go authorization decision service for a simulated brokerage (accounts, households, advisors, POA delegates, trading entitlements). It supports RBAC and ReBAC, validates OAuth 2.0/JWT tokens, and is deployed on EKS with full OpenTelemetry observability. It also runs a **shadow-mode migration harness** that compares decisions against a "legacy" RBAC engine. It is a small version of the exact problem this team is solving.

**Requirement coverage**

| Requirement | Where the project proves it |
|-------------|-----------------------------|
| #1 RBAC/ReBAC | `model.fga` (OpenFGA DSL): roles (`trader`, `ops_admin`) **and** relationships (`advisor of household`, `poa_delegate of account`, `member of household`). The legacy engine is pure RBAC tables. The ReBAC model must reproduce its decisions. |
| #2 JWT/OAuth 2.0 | Keycloak as IdP. The service validates JWTs via JWKS (with rotation and caching), maps `sub`/scopes/claims to FGA principals, and implements client-credentials for service-to-service plus token exchange (RFC 8693) for "advisor acting on behalf of client" |
| #3 Go, SDLC | `authz-gateway` in Go: gRPC + REST `Check`, `BatchCheck`, `ListObjects`, `Explain`. Table-driven tests, model tests, fuzzing of the policy parser |
| #4 AWS resilient platform | Terraform: VPC across 3 AZs, EKS, RDS Postgres (OpenFGA store, Multi-AZ), ElastiCache. Includes a written failure-mode analysis |
| #5 Kubernetes/EKS | Helm chart: HPA on RPS, PDB, readiness/liveness probes, topology spread, Argo Rollouts canary gated on SLO metrics |
| #6–7 Observability | OTel SDK → OTel Collector → (Grafana Tempo/Prometheus locally) **and** Datadog or OpenSearch exporters. RED metrics, decision-latency histograms, cache hit ratio, SLO burn-rate alerts |
| #8 Triage/RCA | A `chaos/` game-day script (kill pods, add RDS latency, revoke the JWKS key). Two written postmortems in `docs/incidents/` |
| #9 CI/CD | GitHub Actions: lint, test, `fga model test`, Trivy scan, build, push to ECR, Argo CD sync, canary |
| #10 Python/Shell | `tools/`: Python load generator and decision-log analyzer; shell bootstrap scripts |
| #11 Large datasets | Decision audit log (~10M synthetic decisions) in OpenSearch, with PPL/SQL queries and dashboards ("denials by consumer", "parity diffs by relation") |
| #12 Communication | ADRs in `docs/adr/` and an "onboarding guide for consuming teams" |
| #16 Low-latency decision service | Two-tier cache (in-proc LRU + Redis), consistency tokens, fail-closed default, k6 benchmarks |
| #17 Migration | `shadow/`: every request is evaluated by both legacy and ReBAC. Diffs are emitted as metrics and logs, with a parity dashboard |
| #18 Audit | Append-only decision log with an `Explain` API that returns the relationship path that granted access |
| "Full stack" title | Small React/TypeScript **Access Explorer**: search a user, see their effective permissions and the "why" graph, and view parity diffs |

**Architecture**

```
  Consumer apps (mock trading UI, account svc)
        │  Bearer JWT (Keycloak)            ┌──────────────────────┐
        ▼                                   │  Keycloak (OIDC IdP) │
 ┌─────────────────────┐   JWKS (cached)    └──────────────────────┘
 │   authz-gateway (Go)│◄──────────────────────────┘
 │  - JWT validate     │
 │  - claims→principal │──► L1 LRU ──► Redis (L2) ──► OpenFGA (Check/ListObjects)
 │  - Check/Explain    │                                   │
 │  - shadow compare ──┼──► legacy-rbac (Go, Postgres)     ▼
 └─────────┬───────────┘                           RDS Postgres (tuples)
           │ OTLP traces/metrics/logs
           ▼
   OTel Collector ──► Prometheus/Tempo/Grafana (local) | Datadog | OpenSearch
           │
   Decision audit log ──► OpenSearch (dashboards, PPL queries)

 tuple-sync worker ◄── account/household change events (SQS) ──► writes tuples
 Access Explorer (React) ──► authz-gateway /explain, /list
 All on EKS (3 AZ), Terraform + Helm + Argo CD/Rollouts, GitHub Actions CI
```

**Tech choices**

| Choice | Why (tied to posting) |
|--------|----------------------|
| Go | Named in the posting. OpenFGA itself is written in Go. A Java (Spring Boot) port of the gateway is an optional stretch if your Go is weak. |
| OpenFGA | Called "highly desirable" in the sibling posting. A Zanzibar-style ReBAC engine. |
| Keycloak | A real OAuth 2.0/OIDC server, so you exercise actual grants, JWKS rotation, and token exchange |
| EKS + Terraform | Posting names AWS + EKS. Proves "resilient AWS platform" and supports the EKS cert |
| OpenTelemetry → Datadog/OpenSearch | Posting names all three. OTel lets you show vendor-neutral instrumentation |
| Argo Rollouts canary | Shows safe delivery for a tier-0 service, a core SRE concern |
| k6 + Python tools | Measurable latency and throughput. Covers the Python scripting requirement |
| React Access Explorer | Gives a real reason for "full stack" in the title. Also useful for auditors and support |

**Repo structure**

```
ledgerline-authz/
├── cmd/authz-gateway/        # main
├── internal/
│   ├── authn/                # JWT/JWKS validation, claims mapping, token exchange
│   ├── check/                # Check/BatchCheck/ListObjects/Explain handlers
│   ├── cache/                # L1 LRU + Redis, consistency tokens
│   ├── shadow/               # legacy vs ReBAC comparison
│   └── telemetry/            # OTel setup, metrics, span attrs
├── legacy-rbac/              # mock "mainframe" RBAC engine (role tables)
├── tuple-sync/               # SQS consumer → FGA tuple writes
├── model/                    # model.fga + model tests (.fga.yaml)
├── web/access-explorer/      # React + TS
├── deploy/
│   ├── terraform/            # VPC, EKS, RDS, ElastiCache, ECR
│   ├── helm/authz-gateway/
│   └── argocd/
├── observability/            # collector config, dashboards JSON, SLO/alert defs
├── chaos/                    # game-day scripts
├── tools/                    # k6 scripts, Python loadgen + log analyzer, seed data
├── docs/adr/ docs/incidents/ docs/onboarding.md
└── .github/workflows/
```

**Milestones**

| # | Milestone | Deliverable | Est. |
|---|-----------|-------------|------|
| M1 | MVP: model + Check | `model.fga` covering accounts/households/advisors/POA/entitlements with model tests; Go gateway exposing `Check` and `Explain` against OpenFGA in docker-compose; seed data generator | 4 evenings |
| M2 | AuthN | Keycloak realm, JWT validation with JWKS caching and rotation, client-credentials + token-exchange flows, tests for expired/forged/wrong-audience tokens | 3 evenings |
| M3 | Observability + perf | OTel traces/metrics/logs, Grafana dashboards, SLOs (99.95% availability, p99 < 10 ms cached / < 50 ms uncached), k6 benchmark with caching added; README numbers | 3 evenings |
| M4 | Shadow migration | `legacy-rbac` engine, shadow mode, parity metrics and dashboard, 1M-decision replay with diffs explained | 3 evenings |
| S1 | Cloud | Terraform EKS, Helm, Argo CD + Rollouts canary, GitHub Actions pipeline, one-command deploy/teardown (keep cost low; document it) | 1 week |
| S2 | Ops game day | Chaos scenarios, burn-rate alerts firing, 2 written postmortems, decision log in OpenSearch with PPL dashboards | 3–4 evenings |
| S3 | Full stack | React Access Explorer (effective permissions, "why" path, parity diff view) | 3–4 evenings |

MVP (M1–M3) takes about 2 weeks of evenings. M4 is the differentiator for *this* team, so prioritize it before S1–S3.

**Metrics to publish**
- `Check` latency p50/p95/p99 at 1k / 5k / 10k RPS, with cache cold vs warm
- Cache hit ratio, and staleness window with vs without consistency tokens
- Shadow parity: % of decisions matching across N million replays, with diffs by category
- Availability during a game day (pod kill, AZ-like failure, Postgres latency injection), plus time-to-detect and time-to-mitigate
- CI: test coverage, pipeline duration, canary auto-rollback demonstrated
- AWS cost per hour of the demo environment

**Design decisions to be ready to defend**
1. **Fail-closed vs fail-open** when the authz engine or cache is unavailable. Brokerage means fail-closed for trades and data. Discuss degraded modes (cached allow with short TTL for read-only data?) and how you'd get business sign-off.
2. **Caching vs the "new enemy" problem.** Zanzibar zookies and OpenFGA consistency options vs TTL caches. Revocation latency (advisor removed from a household) vs p99 latency.
3. **RBAC vs ReBAC vs ABAC.** Why relationships fit households, advisors, and delegation better than role explosion. Where ABAC conditions still matter (trading hours, account restrictions); OpenFGA conditions vs a separate policy engine (OPA/Cedar).
4. **Token design.** Coarse scopes in the JWT plus fine-grained checks at runtime, vs stuffing permissions into tokens (size, staleness, revocation). JWKS caching and key rotation. Token exchange for on-behalf-of.
5. **Migration strategy.** Shadow → dual-read → cutover per consumer. What parity threshold gates cutover, how to handle intentional diffs (legacy bugs), and rollback.

### 4.2 Side projects

- **OAuth 2.0 / JWT lab** (weekend), covering #2 in depth: a mini resource server in **Java (Spring Security)**. Implement auth code + PKCE, client credentials, token introspection vs local JWT validation, and the attacks (`alg=none`, key confusion, audience mismatch, replay) with tests showing each one rejected. This also covers the "Java" side of "Java or Go".
- **Decision-log analytics** (weekend), covering #11 and #6: a Python generator for ~10M synthetic decision/access logs, ingested into OpenSearch (or Splunk Free). Write 10 investigative queries (PPL/SQL or SPL), e.g. "consumers with rising deny rates", "p99 by relation type", "suspicious bulk ListObjects", and build one dashboard. Write it up as a mini runbook.
- **AWS cert** (preferred): AWS Solutions Architect Associate, or the EKS-focused path if available. Study it alongside S1.

### 4.3 Presenting it

- README outline: problem (brokerage authz at scale + legacy migration) → demo GIF (Access Explorer "why" path; Grafana during a chaos test) → architecture → benchmarks table → parity results → design decisions/ADRs → postmortems → what's next
- Draft resume bullets:
  - Built a Zanzibar-style authorization service in Go on OpenFGA, modeling RBAC + ReBAC for accounts, households, advisors, and POA delegates. It serves **[N]k checks/sec at p99 < [X] ms** on EKS with two-tier caching.
  - Designed a shadow-mode migration harness that replayed **[N]M** legacy RBAC decisions against the ReBAC model, reaching **[Y]% parity** and classifying all remaining diffs before cutover.
  - Instrumented the service with OpenTelemetry (traces, metrics, decision audit logs → OpenSearch/Datadog) and SLO burn-rate alerts. Detected injected failures in **< [T] min** and auto-rolled back bad canaries via Argo Rollouts.

## 5. Study plan

Ranked by priority × likely gap. Adjust once you fill in "Your level". Assumes about 8–10 hrs/week alongside a full-time job.

| Week | Focus (gap) | Resources | Output / checkpoint |
|------|-------------|-----------|---------------------|
| 1 | ReBAC / Zanzibar (#1, #15, #16) | Zanzibar paper (USENIX ATC '19, "Zanzibar: Google's Consistent, Global Authorization System"); [OpenFGA docs](https://openfga.dev/docs) (modeling guides, concepts, consistency); [Auth0: ReBAC/ABAC/OpenFGA/Cedar](https://auth0.com/blog/rebac-abac-openfga-cedar/) | Project M1; explain zookies and the new-enemy problem out loud in 3 minutes |
| 2 | OAuth 2.0 / OIDC / JWT (#2) | RFC 6749, RFC 7519 (JWT), RFC 8693 (token exchange), OAuth 2.0 Security BCP (RFC 9700); *OAuth 2 in Action* (Richer & Sanso); Keycloak docs | Project M2 + side-project lab; whiteboard all major grant types |
| 3 | Observability & SRE (#6, #7, #8) | Google *SRE Book* and *SRE Workbook* (SLOs and alerting chapters, free at sre.google); [OpenTelemetry docs](https://opentelemetry.io/docs/); Datadog or OpenSearch docs for whichever you name as your "expert" tool | Project M3 with SLOs and burn-rate alerts |
| 4 | Migration + audit (#17, #18) | Martin Fowler, "StranglerFigApplication" and parallel run (martinfowler.com); review of FINRA recordkeeping concepts (high level) | Project M4: parity dashboard |
| 5 | EKS / AWS resilience (#4, #5, #14) | [EKS Best Practices Guide](https://docs.aws.amazon.com/eks/latest/best-practices/introduction.html); AWS Well-Architected Reliability Pillar; Kubernetes docs (PDB, HPA, probes, topology spread) | S1 deployed and torn down; start cert prep |
| 6 | Interview drills | LeetCode easy/medium (arrays, hashmaps, graphs/BFS, which map well to relation traversal); SQL practice; mock system design (see §6) | 2 mocks done; postmortem stories written in STAR form |

## 6. Interview prep

### Likely rounds
Recruiter screen (30 min: onsite, comp, sponsorship) → technical screen with an engineer (60 min: resume deep-dive + Go/Java + light coding) → hiring manager round (project and ops stories) → panel/live coding with principal engineers (coding + authz/system design). Possibly a HireVue behavioral step.

### Technical questions (derived from responsibilities)
- **Authorization models**
  - Q: Model "an advisor can view all accounts in households they service, and a POA delegate can trade on one specific account" in RBAC, then in ReBAC. Where does RBAC break?
  - Strong answer covers: role explosion and per-resource roles; relation tuples; computed usersets / tuple-to-userset; ListObjects for "show me my accounts"; where ABAC conditions fit.
  - Q: What's the "new enemy" problem and how does Zanzibar solve it?
  - Strong answer covers: ACL change ordering, snapshot reads, zookies / consistency tokens, cache staleness tradeoff.
- **OAuth 2.0 / JWT**
  - Q: A service receives a JWT. Walk through every validation step.
  - Strong answer covers: signature via JWKS (`kid`, cached keys, rotation), `alg` allowlist, `iss`, `aud`, `exp`/`nbf` with skew, scopes; never trust unvalidated claims; introspection vs local validation; revocation limits.
  - Q: Should fine-grained permissions go inside the JWT?
  - Strong answer covers: token size, staleness, revocation, coarse scopes + runtime checks.
  - Q: How do you propagate end-user identity across 4 microservices?
  - Strong answer covers: token exchange / on-behalf-of, audience narrowing, mTLS between services.
- **Production / SRE**
  - Q: Authz p99 jumps from 8 ms to 300 ms at market open and consumers start timing out. Walk me through triage.
  - Strong answer covers: blast radius and comms first; RED dashboards → traces → find the slow dependency (DB connection pool, cache-miss storm after a deploy, a hot tuple, GC); mitigation (scale, roll back, shed load) before root cause; RCA and the follow-up fix.
  - Q: How do you write alerts that don't page on noise?
  - Strong answer covers: SLO burn-rate multiwindow alerts, symptom over cause, cardinality control.
- **Kubernetes / AWS**
  - Q: A rolling deploy of the authz service caused 30 seconds of 5xx. Why?
  - Strong answer covers: readiness probe vs warm cache, preStop hook / connection draining, PDBs, maxUnavailable, HPA lag.
  - Q: Design for AZ failure on EKS + RDS.
  - Strong answer covers: topology spread, Multi-AZ RDS failover time, connection retry, cache warmup.
- **Coding (typical Fidelity style)**
  - Easy–medium DSA. Practice graph traversal (e.g. "does user U have relation R to object O via groups?" is BFS with cycle detection), LRU cache implementation, rate limiter, and JWT-style base64 parsing. Also expect SQL joins/aggregations and Java/Go concurrency basics (goroutines/channels, or `ExecutorService`/`CompletableFuture`).

### System design prompts
- **Design a centralized authorization service for 50+ brokerage applications (~100k checks/sec at peak, p99 < 20 ms).** Cover: API (Check/BatchCheck/ListObjects), data model (tuples), storage and sharding, caching and consistency tokens, sidecar vs central deployment, fail-closed behavior, multi-region, audit log, onboarding of consumers, SLOs.
- **Migrate authorization from a mainframe RBAC system to cloud-native ReBAC without downtime.** Cover: tuple sync from the system of record (CDC/events), shadow evaluation, parity metrics, per-consumer cutover, rollback, dual-write consistency, a decommission plan.
- **Design the observability stack for a tier-0 platform service.** Cover: OTel pipeline, sampling (tail-based for errors/slow), metric cardinality, log retention for audit vs debugging, dashboards per consumer, on-call runbooks.

### Behavioral (mapped to posting's values/responsibilities)
| Theme from posting | Question | Story to prepare (STAR) |
|--------------------|----------|-------------------------|
| Triage/RCA under pressure | Tell me about the worst production incident you handled. | Incident with timeline, your role, mitigation, and the systemic fix |
| Influencing / communication | Tell me about getting another team to adopt something they resisted. | Platform adoption or API migration story |
| Self-starter, multiple responsibilities | Describe juggling on-call with a feature deadline. | Prioritization, what you dropped, and how you communicated it |
| Curiosity / bringing new tools to developers | What tool did you introduce that changed how your team worked? | e.g. OTel rollout, a CI improvement |
| Security mindset (authz team) | Tell me about a security issue you found or prevented. | Authz bug, token handling, least-privilege fix |
| Globally distributed team | How do you hand off and collaborate across time zones? | Async docs, runbooks, handoff notes |

### Questions to ask them
- Where is the mainframe→cloud authorization migration today? What share of checks runs through the cloud-native path?
- Is OpenFGA (or another ReBAC engine) in production? What drove the choice?
- What are the service's SLOs and peak QPS, and what was the last significant incident?
- How is on-call structured across the global team?
- How do consuming teams onboard, and who owns their authorization models?
- What does "full stack" mean on this team? Is there a UI component?
- How does the 2026 technology operating model change affect this team?

## 7. Resume & application tailoring

- **Keywords to mirror (from posting):** authorization services, data and functional authorization, RBAC, ReBAC, JWT, OAuth 2.0, Go, Java, AWS, EKS, Kubernetes, CI/CD, OpenTelemetry, Datadog, Splunk, OpenSearch, monitoring/logging/alerting, distributed systems at scale, production support, SRE, root-cause analysis, resiliency, Python, Shell, Agile, brokerage. Add OpenFGA only if you've used it, e.g. via this project.
- **Bullets to rewrite / emphasize:** Lead with any authN/authZ, identity, or security-platform work. Quantify ops ownership (QPS, SLOs, MTTR, incidents led). Name the specific observability tool you'd call yourself "expert" in. Make Kubernetes and AWS years explicit (they ask for 2–4 and 2+).
- **Cover note angle:** "I build and run authorization-critical services. Most recently I built a Zanzibar-style ReBAC service with a shadow-mode harness for migrating a legacy RBAC engine, which is the same problem your team is solving moving brokerage authorization off the mainframe. I care as much about the p99 and the 3 a.m. page as about the policy model."

## 8. Timeline & checklist

- [ ] Fill in "Your level" in §2 (or add a `profile.md` at the repo root so future guides are tailored)
- [ ] Confirm the role is still open on jobs.fidelity.com (the Built In listing is 28 days old) and that you can be onsite in Westlake
- [ ] Project M1 done and pushed (week 1)
- [ ] Project M2–M3 done, with benchmark numbers in the README (week 2–3)
- [ ] Project M4 shadow migration done (week 4)
- [ ] Resume tailored with the measured numbers
- [ ] Applied (date: …)
- [ ] Referral outreach (Fidelity Westlake engineers in Shared Services / Brokerage Authorization)
- [ ] Mock interviews: technical ×2 (authz/OAuth deep-dive + coding), system design ×1 (central authz service), behavioral ×1 (incident story)
- [ ] Optional: AWS SAA / EKS certification scheduled
