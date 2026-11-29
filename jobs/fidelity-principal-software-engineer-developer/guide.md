# Principal Software Engineer/Developer — Fidelity Investments

> Source: https://builtin.com/job/principal-software-engineer-developer/12313759 · Captured: 2026-11-27 · Location: Westlake, TX (in-office; Fidelity is phasing in full-time onsite) · Level: Principal (Built In: "Senior level") · Comp: not listed · No immigration sponsorship · Posted 2026-11-18, listing valid through 2026-12-18

> ⚠️ PERM ad check: **Likely PERM**. Matched signals:
> 1. Degree wording "(or foreign education equivalent)" and experience "as a Principal Software Engineer/Developer **(or closely related occupation)**", which is the job-offered-or-related-occupation formula.
> 2. Alternative requirements of **Bachelor's + 5 years or Master's + 3 years**, the standard PERM structure.
> 3. A "Candidate must also possess: Demonstrated Expertise…" block with an **exhaustive, oddly specific tool list** (Perl, AngularJS, Jenkins, CloudFormation, ElastiCache, Unittest), and no preferred section, team name, or selling of the role.
> 4. **Many near-identical "Principal Software Engineer/Developer" postings at Westlake** with the same template and different tool lists (Camunda, Java/Selenium, Spring Boot, …). Verified via search ([jobs.fidelity.com 21242935](https://jobs.fidelity.com/job-details/21242935), [Built In 8987624](https://builtin.com/job/principal-software-engineer-developer/8987624), [The Muse listings](https://themuse.com/jobs/fidelityinvestments/principal-software-engineerdeveloper-54aac0)).
> 5. `#LI-DNI` (not distributed to LinkedIn) and no salary range.
>
> The "will not provide immigration sponsorship" line doesn't rule PERM out, since PERM ads are for an existing employee. **Confirm with the recruiter that this is an open headcount before investing heavily**, or target a non-PERM Fidelity role. For example, the [Senior Full Stack Engineer (Authorization)](../fidelity-senior-full-stack-engineer-authorization/guide.md) guide already in this repo covers a role at the same Westlake campus.

## 1. Role snapshot

- **What the team does:** The phrases "enhances **Analytics Calculation Engines**", "data distribution and report development", and "time-series and transactional workloads" match a prior Westlake Python posting from **FFIO (Fidelity Fund & Investment Operations) technology**. That group supports accounting and investment-management services for Fidelity's funds and shareholders ([prior posting](https://builtin.com/job/senior-software-engineer/4275251)). The most likely domain is **fund analytics**: performance, returns, exposures, and risk-style calculations over holdings, prices, and transactions, distributed via APIs and reports. This is inferred, not stated.
- **What this hire will actually do day to day:**
  - Extend a Python (NumPy/Pandas) calculation engine over time-series fund data, with performance tuning and concurrency.
  - Own data access across Oracle (PL/SQL for transactional data) and Snowflake (warehouse/history), with Redis/ElastiCache in front for hot reads.
  - Build Flask/Django REST APIs that distribute calculated data to downstream consumers and a React (some legacy AngularJS) UI.
  - Deploy on AWS (EKS, EC2, serverless) via CloudFormation and Jenkins with DevSecOps scanning.
  - Act as a principal: application architecture, test strategy and QA readiness, project plans and estimates, risk management, business liaison, mentoring.
- **What they're really hiring for:** (1) **High-performance Python data/calculation engineering on financial time series** (NumPy/Pandas plus concurrency, Oracle and Snowflake) and (2) **principal-level delivery ownership**: architecture, planning, QA readiness, risk management, and stakeholder liaison.
- **Red flags / open questions:**
  - **Likely PERM** (see above). This is the first question to settle.
  - **Perl and AngularJS** point to a legacy estate. Ask whether the work is maintenance or modernization (Perl → Python, AngularJS → React).
  - The posting reads more like **delivery lead** than deep IC (budgets, schedules, assignments). Clarify the split between IC and project management.
  - No comp listed. Fidelity principal roles typically include bonus and profit sharing, so ask about base and bonus targets.
  - Onsite expectations are "likely to evolve". Confirm the current days per week.

## 2. Requirements matrix

_No `profile.md` / `resume.md` was found, so "Your level" and "Gap" are left for you to fill in. Add a `profile.md` at the repo root and re-run to get a tailored analysis._

_PERM note: PERM tool lists are exhaustive by design. They describe the incumbent's résumé. Depth matters on the **core** items (Python data engineering, Oracle/Snowflake, AWS/EKS, REST APIs, testing). Working familiarity is enough for the peripheral ones (Perl, AngularJS, CloudFormation specifics)._

| # | Requirement | Type | Priority | Your level (fill in) | Gap | Proof to show |
|---|-------------|------|----------|------------|-----|---------------|
| 1 | BS + 5 yrs / MS + 3 yrs as principal-level engineer in **financial services** | credential | Must | | | Resume: financial-domain systems and tenure |
| 2 | Python, JavaScript, SQL in a financial services environment | hard | Must | | | Production code in all three; a finance-domain project |
| 3 | Enterprise Python services + **REST APIs with Flask or Django** | hard | Must (core) | | | Versioned Flask API with pagination, auth, OpenAPI, error contracts |
| 4 | OO design, modular architecture, structured error handling, HA | system | Must | | | Clean package layout, domain exceptions → HTTP error mapping, health checks, retries |
| 5 | **Perl** applications and services | hard | Must (listed) / peripheral | | | Can read and maintain Perl; a Perl → Python migration with parity tests |
| 6 | **Oracle PL/SQL**: schema design, packages, procedures | hard | Must (core, repeated) | | | PL/SQL package for position/transaction logic; explain plans; indexing |
| 7 | **Snowflake** cloud data warehousing | hard | Must (core, repeated) | | | Warehouse model, clustering, tasks/streams, cost-aware queries |
| 8 | Relational + NoSQL data stores | hard | Must | | | Know when Redis/DynamoDB fits vs. Oracle |
| 9 | AWS platform with **DevSecOps + IaC** | system | Must | | | CloudFormation stacks; SAST/dependency/image scans gating the pipeline |
| 10 | Docker + **Kubernetes (EKS)** microservices | hard | Must | | | Containerized services deployed to EKS (or kind) with probes, HPA |
| 11 | **Jenkins** CI/CD | hard | Must | | | Declarative Jenkinsfile: test → scan → build → deploy |
| 12 | AWS serverless + storage (Lambda, S3) via **CloudFormation (CFT)** | hard | Must | | | Lambda + S3 ingestion defined in CFT |
| 13 | **High-performance analytics engines for time-series + transactional workloads** | system | Must (core) | | | Vectorized engine with benchmarks; explain the time-series data model |
| 14 | **NumPy/Pandas pipelines with concurrency controls** | hard | Must (core) | | | Partitioned parallel compute (processes/threads), backpressure, measured speedup |
| 15 | **Redis caching with ElastiCache** | hard | Must | | | Cache-aside with TTL/invalidation tied to data loads; hit ratio and p95 latency |
| 16 | EC2-based scalable processing and distribution | hard | Must | | | Batch workers sized and benchmarked; cost per run |
| 17 | Responsive UI: HTML/JS, **React**, **AngularJS** | hard | Must | | | React dashboard on your API; can explain AngularJS (1.x) digest/scope basics |
| 18 | **TDD** with Unittest / PyTest; functional, integration, scalability tests | hard | Must | | | Test pyramid, coverage report, golden-file tests for calculations, load test |
| 19 | Application-level architecture; architecture design teams | system | Must (resp.) | | | Design docs / ADRs you authored |
| 20 | Test-tool recommendation, test-plan review, **QA readiness** | soft | Must (resp.) | | | A release-readiness checklist / quality gates you introduced |
| 21 | Project life-cycle plans, schedules, on-time/on-budget, **risk management** | soft | Must (resp.) | | | A multi-team project you planned, with risks and outcome |
| 22 | Business-unit liaison; advise senior management on tech strategy | soft | Must (resp.) | | | Stories of translating business asks into technical plans |
| 23 | Mentor junior engineers | soft | Must (resp.) | | | Mentoring examples with outcomes |
| 24* | Fund/investment domain: NAV, positions, returns (TWR), benchmarks, corporate actions | domain | Strong (inferred) | | | Correctly computed returns and analytics with reconciliation tests |
| 25* | Numerical correctness in finance: decimal precision, calendars, missing data, as-of/bitemporal data | domain | Must (inferred) | | | Golden datasets; documented precision and calendar rules |
| 26* | Data lineage, auditability, reproducible recalculation (SEC/FINRA-regulated environment) | system | Strong (inferred) | | | Versioned inputs; rerun any date and get identical outputs |
| 27* | Legacy modernization (Perl/AngularJS/on-prem Oracle → Python/React/AWS/Snowflake) | system | Strong (inferred) | | | Strangler-pattern migration story or project |

_Inferred (not stated) requirements are marked with *._

## 3. Company & team research

- **Product / tech context:** Westlake, TX is one of Fidelity's largest technology campuses. The "Analytics Calculation Engines" wording appears in a prior Westlake Python posting from FFIO technology, which supports fund accounting and investment-management services. Fidelity runs an **Enterprise Analytics Platform on Snowflake** and has publicly described using **Snowpark** for parallel Python feature engineering without Spark.
- **Stack evidence:** This posting: Python/NumPy/Pandas, Flask/Django, Perl, Oracle PL/SQL, Snowflake, Redis/ElastiCache, AWS (EKS, EC2, serverless, CloudFormation), Jenkins, React/AngularJS, PyTest. A current Westlake *Senior Software Engineer (Cloud, Snowflake, Python)* posting and a *Principal Data Engineer* posting (Python, SQL, Snowflake, SnapLogic, AWS/Azure) confirm that Python + Snowflake is the dominant pattern there.
- **Interview process (reported):** The earlier Fidelity guide in this repo covers the general Fidelity loop. If this is a PERM ad there may be **no external loop at all**. If it's real, expect a recruiter screen, a technical screen (Python + SQL), and a panel with coding, system design, and behavioral rounds. Findings for this specific team are thin.
- **Recent news worth mentioning:** Fidelity's phased move to full-time onsite (stated in the posting itself). Nothing team-specific was found.
- Sources: [prior FFIO-style posting](https://builtin.com/job/senior-software-engineer/4275251) · [Fidelity + Snowpark ML (Snowflake blog on Medium)](https://medium.com/snowflake/fidelity-optimizes-feature-engineering-with-snowpark-ml-551228325eef) · [Senior SWE (Cloud, Snowflake, Python)](https://builtin.com/job/senior-software-engineer-cloud-snowflake-python/3981547) · [Principal Data Engineer](https://builtin.com/job/principal-data-engineer/8581241) · sibling PERM-template postings linked in the callout above

## 4. Proposed project

### 4.1 Flagship: **FundLens**, a fund performance & risk analytics calculation engine

**Pitch:** A small version of an analytics calculation engine. It ingests synthetic fund holdings, transactions, prices, and benchmark data. Transactional "book of record" data lives in **Oracle** (PL/SQL packages for positions), and history lives in **Snowflake**. A **vectorized, partition-parallel NumPy/Pandas engine** computes daily NAV, time-weighted returns, rolling volatility, drawdown, tracking error, and sector exposures. Results are distributed through a **Flask REST API** with a **Redis cache** and shown in a **React** dashboard. It deploys to **EKS via CloudFormation and a Jenkins pipeline** with security scans and TDD-gated calculation tests. Headline claims: **N fund-days/sec, Xx speedup over a naive loop, p95 API latency Y ms at Z% cache hit ratio, and recalculation that is bit-for-bit reproducible.**

**Requirement coverage**

| Requirement | Where the project proves it |
|-------------|-----------------------------|
| #3, #4 Flask REST APIs, OO/modular design, error handling, HA | `api/` Flask app factory with blueprints, `/v1/funds/{id}/performance?from&to`, pagination, OpenAPI spec, domain exceptions mapped to RFC 7807 errors, readiness/liveness probes |
| #6 Oracle PL/SQL | Oracle Free (container) schema for securities/transactions/positions. `pkg_positions` PL/SQL package that derives daily positions from transactions (handles splits/corporate actions). Explain-plan notes and indexes |
| #7 Snowflake | History star schema (fact_daily_analytics, dim_fund, dim_security). Load via S3 stage + `COPY INTO`. Clustering key on (fund_id, as_of_date). One calculation pushed down as SQL / Snowpark and compared against pandas |
| #8 Relational + NoSQL | Oracle + Snowflake + Redis. ADR on why not DynamoDB |
| #13, #14 Time-series engine, NumPy/Pandas, concurrency | `engine/`: vectorized calcs, partitioned by fund across a `ProcessPoolExecutor`, bounded queue, per-partition retries, memory caps. Benchmark naive vs. vectorized vs. parallel |
| #15 Redis / ElastiCache | Cache-aside on API reads, keyed by (fund, metric, range, data_version). Invalidation on a new load version. Hit ratio exported as a metric |
| #9, #12 DevSecOps + IaC + serverless | CloudFormation stacks: VPC, EKS, ElastiCache, S3, a Lambda that triggers ingestion on S3 upload. cfn-lint / cfn-nag, bandit, pip-audit, Trivy in the pipeline |
| #10, #16 Docker, EKS, EC2 | Images for api/engine/ui. Helm chart with HPA. Engine batch runs as a K8s Job on an EC2 node group (with cost per run reported) |
| #11 Jenkins | Declarative `Jenkinsfile`: lint → pytest (unit + golden) → security scans → build/push → deploy to dev → smoke test |
| #17 React + AngularJS | React + charting dashboard (performance vs. benchmark, drawdown, exposures). One small AngularJS 1.x page consuming the same API, to show you can maintain it |
| #18 TDD, functional + scalability testing | Tests written first for every calc. **Golden-file tests** against hand-verified spreadsheets. Hypothesis property tests (e.g., chained returns = cumulative return). Locust load test on the API |
| #24, #25, #26 Finance correctness and reproducibility | Business-day calendar, decimal handling for money vs. float for analytics (documented), as-of data versioning, `recalc --as-of` reproduces identical output hashes |
| #19–#23 Principal responsibilities | `docs/`: architecture doc + ADRs, test strategy & QA readiness checklist, a project plan with risk register (shows how you'd run it). Mentoring is covered by experience stories |
| #1, #2 | Covered elsewhere: resume / experience |
| #5 Perl | Covered by side project 1 |

**Architecture**

```
 synthetic data generator ──▶ S3 (raw drops) ──S3 event──▶ Lambda (validate, register load version)
                                                   │
                     ┌─────────────────────────────┴───────────────────────────┐
                     ▼                                                         ▼
          Oracle (book of record)                                   Snowflake (history)
          securities, txns, prices                                  COPY INTO from S3 stage
          PL/SQL pkg_positions ─▶ daily positions                   fact_daily_analytics
                     │                                                         ▲
                     ▼                                                         │ write results
        calc engine (K8s Job on EC2 nodes) ─────────────────────────────────────┘
        partition by fund → ProcessPool(N) → vectorized NumPy/Pandas
        NAV · TWR · rolling vol · drawdown · tracking error · exposures
                     │
                     ▼ publish load version
        Flask REST API (EKS, HPA) ◀──cache-aside──▶ Redis (ElastiCache)
                     │
            ┌────────┴─────────┐
            ▼                  ▼
     React dashboard     AngularJS legacy page        downstream consumers (CSV/JSON reports)

 Jenkins: lint → pytest (unit/golden/property) → bandit/pip-audit/Trivy/cfn-nag → build → Helm deploy
 CloudFormation: VPC · EKS · node groups · ElastiCache · S3 · Lambda · IAM (least privilege)
```

**Tech choices**

| Choice | Why (tied to posting) |
|--------|----------------------|
| Python 3.12, NumPy, Pandas (+ optional Polars comparison) | "high-throughput computation and transformation pipelines in Python (NumPy and Pandas)" |
| `concurrent.futures` ProcessPool + bounded queue | "concurrency controls to optimize performance at scale" |
| Flask (app factory, blueprints, marshmallow/pydantic) | "RESTful APIs using Python frameworks (Flask or Django)" |
| Oracle Database Free container + PL/SQL packages | "relational schemas and database logic in Oracle (PL/SQL)" |
| Snowflake (trial account) + S3 stage | "cloud data warehousing solutions on Snowflake" |
| Redis (local) → ElastiCache in CFT | "Redis-based caching with AWS ElastiCache" |
| CloudFormation (not Terraform) | "AWS CloudFormation Templates (CFT)", named explicitly |
| Jenkins (Docker-run locally) | "CI/CD pipelines with Jenkins", named explicitly |
| EKS (stretch; kind locally) + Helm | "Docker and Kubernetes (EKS)" |
| React + one AngularJS page | "React and AngularJS" |
| PyTest + Hypothesis + Locust | "TDD… Unittest or PyTest… scalability validation through test automation" |

**Repo structure**

```
fundlens/
├── datagen/                # synthetic funds, securities, txns, prices, corporate actions, benchmarks
├── db/
│   ├── oracle/             # DDL, pkg_positions.pks/.pkb, utPLSQL tests (stretch)
│   └── snowflake/          # DDL, stages, COPY INTO, pushdown SQL
├── engine/
│   ├── calcs/              # returns.py, risk.py, exposures.py (pure, vectorized)
│   ├── runner.py           # partitioning, process pool, retries, load versions
│   └── bench/              # naive vs vectorized vs parallel benchmarks
├── api/                    # Flask app factory, blueprints, schemas, cache layer, errors
├── ui/
│   ├── react/              # dashboard
│   └── angularjs/          # legacy page on the same API
├── tests/                  # unit, golden (expected CSVs), property, integration, locust/
├── infra/
│   ├── cfn/                # network, eks, elasticache, s3-lambda stacks
│   └── helm/
├── Jenkinsfile
└── docs/                   # architecture, ADRs, test strategy, QA readiness, project plan + risk register
```

**Milestones**

| # | Milestone | Deliverable | Est. |
|---|-----------|-------------|------|
| M1 | Calc core (TDD) | Datagen; TWR, NAV, rolling vol, drawdown with golden + property tests; naive vs. vectorized benchmark | 3 evenings |
| M2 | Data layer | Oracle schema + `pkg_positions` PL/SQL; Snowflake schema + S3 load; engine reads Oracle, writes Snowflake | 4 evenings |
| M3 | Parallel engine + API + cache | ProcessPool partitioning with benchmarks; Flask API; Redis cache-aside with versioned keys; Locust p95 numbers | 4 evenings |
| M4 | UI + pipeline | React dashboard; Jenkinsfile with tests + security scans; Docker Compose for everything | 3 evenings |
| S1 | AWS | CloudFormation stacks; EKS (or kind) via Helm; S3-triggered Lambda; ElastiCache; cost per run | stretch |
| S2 | Reproducibility + audit | As-of load versions; `recalc` with output hashes; lineage table | stretch |
| S3 | Legacy UI | AngularJS page + short "AngularJS → React migration plan" doc | stretch |

**Metrics to publish:**
- Fund-days computed per second: naive loop vs. vectorized vs. parallel (with core count)
- End-to-end batch time for e.g. 500 funds × 10 years of daily data; peak memory
- API p50/p95 latency cold vs. warm cache; cache hit ratio under a Locust workload
- PL/SQL vs. Python position derivation time; Snowflake pushdown vs. pandas time and credits used
- Test count / coverage; number of golden scenarios; pipeline duration
- Recalculation reproducibility (hash match across reruns)

**Design decisions to be ready to defend**
1. **Where calculations live (PL/SQL vs. Snowflake SQL vs. Python).** Set-based position derivation goes in Oracle, near the transactional data. Heavy analytics go in vectorized Python. Show the benchmark and discuss data movement cost, testability, and team skills.
2. **Process vs. thread parallelism and partitioning by fund.** The GIL and NumPy releasing it; pickling overhead; skewed partitions (one giant fund); memory backpressure.
3. **Cache invalidation via data versions** rather than TTL alone. Keys include the load version, so a new load can never serve stale analytics. Tradeoff: cold-cache spike after each load, mitigated by pre-warming the top N funds.
4. **Numerical policy.** Use `Decimal` (or integer cents) for money and float64 for analytics, with tolerance-based golden tests. Discuss compounding error and how you'd reconcile against the fund accounting system.
5. **CloudFormation + Jenkins as the posting requires**, and when you'd advocate Terraform/CDK or GitHub Actions. This is a chance to show principal-level judgment without fighting the company standard.

### 4.2 Side projects

- **Perl → Python parity migration** (weekend), covering #5 and #27: take a small Perl feed parser (write one, or use a public CPAN-style script) that turns a fixed-width price file into CSV. Port it to Python and prove equivalence with a **diff-based parity test harness** over generated inputs. Deliverable: repo + a short "strangler migration" write-up. It's also a strong interview story for legacy modernization.
- **Snowflake performance notebook** (weekend), covering #7 and #13: load about 100M synthetic price rows and compare clustering keys, result caching, and warehouse sizes on time-series queries (rolling windows with `QUALIFY`, `ASOF JOIN`). Deliverable: a results table of seconds vs. credits.

### 4.3 Presenting it

- README outline: problem (fund analytics at scale, correctness first) → demo GIF (dashboard + API) → architecture → benchmarks → correctness & testing strategy → design decisions (ADRs) → what's next
- Demo: a 2-minute video of a data drop to S3 → Lambda → engine run → API/dashboard updates, with cache hit ratio and latency on screen.
- Draft resume bullets:
  - Built a fund performance and risk analytics engine in Python (NumPy/Pandas, process-pool partitioning) over Oracle and Snowflake, computing **[N] fund-days/sec**, a **[X]x speedup** over the baseline implementation.
  - Delivered Flask REST APIs with Redis/ElastiCache cache-aside keyed on data versions, achieving **p95 [Y] ms** at **[Z]% hit ratio** under load-tested traffic.
  - Automated AWS provisioning (CloudFormation: EKS, ElastiCache, S3/Lambda) and a Jenkins DevSecOps pipeline with TDD golden-file calculation tests, cutting release validation from **[A]** to **[B]**.

## 5. Study plan

Evenings and weekends alongside full-time work, about 4 weeks. **Do the recruiter check (PERM) before week 2.**

| Week | Focus (gap) | Resources | Output / checkpoint |
|------|-------------|-----------|---------------------|
| 1 | Vectorized time-series compute + finance calcs (#13, #14, #24, #25) | *Python for Data Analysis* (Wes McKinney, 3rd ed.), time-series chapters; NumPy and pandas user guides (window ops, `groupby`, performance); CFA Institute GIPS overview for time-weighted return concepts | M1 with golden tests |
| 2 | Oracle PL/SQL + Snowflake (#6, #7) | Oracle Database PL/SQL Language Reference (packages, bulk collect/FORALL); Oracle SQL Tuning Guide (execution plans); Snowflake docs: clustering keys, micro-partitions, `COPY INTO`, Snowpark for Python | M2; explain-plan notes |
| 3 | APIs, caching, concurrency (#3, #4, #15) | Flask docs (application factory, blueprints, error handling); Redis docs (caching patterns); Python `concurrent.futures` and `multiprocessing` docs; *Designing Data-Intensive Applications* ch. 1–3 | M3 + Locust numbers |
| 4 | AWS IaC + Jenkins + EKS + UI (#9–#12, #17, #18) | AWS CloudFormation User Guide; Amazon EKS User Guide; Jenkins Pipeline (declarative) docs; React docs (react.dev); AngularJS developer guide (scopes, digest cycle) for legacy reading; pytest docs + Hypothesis docs | M4 + S1 started |
| — | Principal delivery skills (#19–#23) | *Staff Engineer* (Will Larson); PMI-style risk register template; write 2 ADRs and a QA readiness checklist for FundLens | docs/ folder complete |

## 6. Interview prep

### Likely rounds
Recruiter screen (ask about headcount here) → technical phone screen (Python + SQL) → panel: coding (Python/pandas), SQL/PL/SQL, system design (calculation/data distribution), and behavioral/leadership with the hiring manager. The Fidelity process for a principal role may add an architecture presentation.

### Technical questions (derived from responsibilities)
- **Analytics engines / NumPy-Pandas**
  - Q: Compute daily and cumulative time-weighted returns for 1,000 funds with external cash flows. Vectorize it.
  - What a strong answer covers: sub-period returns around flows; geometric linking via `cumprod`; `groupby` by fund; avoiding row loops; NaN and holiday handling; complexity and memory.
  - Q: Your batch takes 3 hours and must finish in 30 minutes. Walk me through it.
  - What a strong answer covers: profile first (cProfile, line_profiler, memory); push set-based work to the DB; vectorize; dtype optimization; partition parallelism; I/O batching (array fetch size, Snowflake unload); incremental recalculation of only changed dates.
- **Concurrency**
  - Q: Threads, processes, or asyncio for this engine? What are the "concurrency controls"?
  - What a strong answer covers: GIL behavior with NumPy; process pools for CPU-bound work; bounded queues for backpressure; DB connection pool limits; idempotent partitions; locking or advisory locks so two runs don't overwrite the same as-of date.
- **Oracle / PL/SQL**
  - Q: Derive daily positions from 50M transactions. In PL/SQL or in Python?
  - What a strong answer covers: set-based SQL with analytic functions (`SUM() OVER (PARTITION BY … ORDER BY …)`); BULK COLLECT/FORALL when procedural code is needed; indexing; partitioning by date; explain plans; when to move data out.
- **Snowflake**
  - Q: Time-series queries on a 5B-row table are slow and expensive. What do you look at?
  - What a strong answer covers: pruning via clustering keys; query profile; warehouse sizing vs. multi-cluster; result cache; materialized views; avoiding `SELECT *`; cost attribution.
- **APIs / caching**
  - Q: Design the API for distributing analytics to downstream teams and reports.
  - What a strong answer covers: resource design, versioning, pagination for large ranges, async export jobs for bulk pulls (S3 presigned URLs), ETags, cache-aside with versioned keys, rate limits, entitlements.
- **AWS / DevSecOps**
  - Q: What's in your Jenkins pipeline for a regulated financial app, and what blocks a release?
  - What a strong answer covers: unit/golden tests, SAST (bandit), dependency scanning, image scanning, IaC linting (cfn-nag), approvals/segregation of duties, artifact immutability, rollback.
- **Testing / QA readiness**
  - Q: How do you prove a calculation change didn't alter historical results?
  - What a strong answer covers: golden datasets, tolerance policy, shadow runs comparing old vs. new engine output across all funds and dates, diff reports signed off by business users.
- **Coding warm-ups:** rolling max drawdown in O(n); merge as-of prices onto trades (`merge_asof`); a simple LRU/TTL cache; parsing a fixed-width file with error reporting; SQL with window functions (running balance, top-N per group).

### System design prompts
- **"Design an analytics calculation platform for 5,000 funds that computes performance/risk nightly and serves results intraday."** Key points: ingestion from the book of record; as-of data versioning; partitioned batch compute on EC2/EKS; incremental recalc on late corrections; Snowflake for history; API + cache for distribution; SLAs and monitoring; reproducibility and audit; DR.
- **"Modernize a Perl + Oracle + AngularJS analytics app to Python + Snowflake + React on AWS without downtime."** Key points: strangler pattern; parity testing / shadow runs; data migration and dual writes; feature flags; sequencing and risk register; team skilling. This also covers the principal "project life-cycle plan" responsibility.

### Behavioral (mapped to posting's values/responsibilities)
| Theme from posting | Question | Story to prepare (STAR) |
|--------------------|----------|-------------------------|
| On time and on budget; project plans | Tell me about a complex project you planned across multiple teams or platforms. | Plan, milestones, slippage, how you recovered |
| Risk assessment / management | Describe a risk you identified early that others missed. | Risk → mitigation → outcome |
| QA readiness | A time you stopped or delayed a release. | Evidence, stakeholder pushback, result |
| Business liaison | Translating a vague business request into a delivered solution. | Requirements discovery, alternatives study |
| Advise senior management on strategy | A technical recommendation you made to leadership. | Options, tradeoffs, decision, impact |
| Mentoring | How you grew a junior engineer. | Specific coaching and their measurable growth |

### Questions to ask them
- Is this an open headcount on the team, and who would I be working with day to day?
- Which calculation engines does the team own, and who consumes the outputs?
- What share of the work is Perl/AngularJS maintenance versus modernization?
- What's the split between hands-on engineering and project management for this principal role?
- What are the batch SLAs, and what's the biggest performance or correctness pain today?
- How are calculation changes validated and signed off with the business?

## 7. Resume & application tailoring

- **Keywords to mirror (from posting):** full-stack, Agile, REST APIs, data consumption and distribution, cloud-native, Analytics Calculation Engines, Python, NumPy, Pandas, Java, Perl, Flask, Django, object-oriented design, modular architecture, structured error handling, high availability, Oracle PL/SQL, Snowflake, NoSQL, AWS, DevSecOps, infrastructure as code, CloudFormation (CFT), Docker, Kubernetes, EKS, Jenkins, CI/CD, serverless, EC2, Redis, ElastiCache, time-series, transactional workloads, concurrency, React, AngularJS, HTML, JavaScript, TDD, PyTest, Unittest, QA readiness, risk management, architecture, mentoring, financial services.
- **Bullets to rewrite / emphasize:** Quantify calculation and pipeline performance (rows/sec, batch time, speedups). Name Oracle and Snowflake explicitly. Show principal-level delivery (multi-project plans, budgets, risk, release readiness). Show financial-domain correctness work. Mention any Perl or AngularJS maintenance, even briefly.
- **Cover note angle:** "I build Python calculation engines where correctness and speed both matter: vectorized NumPy/Pandas over Oracle and Snowflake, served through cached REST APIs, and shipped through tested, scanned pipelines on AWS. FundLens (link) is a small fund-analytics engine that shows the approach end to end, with benchmarks and reproducible recalculation."

## 8. Timeline & checklist

- [ ] **Confirm with the recruiter that this is an open headcount** (Likely PERM), or find a non-PERM version of the role (e.g. the Fidelity Authorization team guide in this repo, or other Westlake Python/Snowflake postings)
- [ ] Add `profile.md` and fill in "Your level / Gap" in §2
- [ ] Project M1 done and pushed (week 1)
- [ ] M2–M3: Oracle/Snowflake data layer + parallel engine + API/cache benchmarks (weeks 2–3)
- [ ] M4: React UI + Jenkins pipeline; README with metrics + demo video (week 4)
- [ ] Side project: Perl → Python parity migration
- [ ] Resume tailored with keywords + measured bullets
- [ ] Applied (date: …), before the listing's 2026-12-18 expiry
- [ ] Referral outreach (FFIO / Westlake Python + Snowflake engineers)
- [ ] Mock interviews: technical ×2 (pandas + SQL/PL/SQL), system design ×1 (calc platform), behavioral ×1 (delivery/risk)
