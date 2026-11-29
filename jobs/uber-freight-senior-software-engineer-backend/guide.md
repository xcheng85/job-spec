# Senior Software Engineer (Backend) — Uber Freight

> Source: https://builtin.com/job/senior-software-engineer-backend/12001108 · Captured: 2026-11-27 · Location: Frisco, TX 75034 (posting body: "Hybrid"; Built In tag: "In-Office") · Level: Senior (5+ yrs) · Comp: not listed (bonus and equity eligibility mentioned) · Req #3593 · Reposted 2026-11-02, listing valid through **2026-12-02** (apply now)

> PERM ad check: **Not PERM**. No PERM signals: the posting has a team description, a role pitch, a preferred-qualifications section, benefits, and an ATS requisition, with no salary and no "foreign equivalent" or "related occupation" wording. "Reposted" usually means the role is still unfilled, not a PERM ad.

## 1. Role snapshot

- **What the team does:** Uber Freight runs a **logistics marketplace and managed-transportation platform**: the Carrier app, high-throughput **Shipper enterprise portals**, internal **operations tooling**, and **core pricing, matching, and forecasting engines**. It works with about 1 in 3 Fortune 500 shippers and manages about $17B–20B in freight. In Sept 2025 (announced at a **Frisco** event) it launched a **rebuilt, AI-powered TMS** ("module by module") with **Insights AI** and **30+ AI agents** automating execution across the shipment lifecycle, trained on data from 24M+ loads. This posting doesn't name the team; "Senior Backend Engineer" could land on any of these areas, so ask.
- **What this hire will actually do day to day:**
  - Design and build **high-throughput, low-latency microservices** (Go/Java/Python/C++) for freight workflows: loads, tenders, carrier matching, pricing, tracking, billing.
  - Own **architecture, data models, and API contracts** for fault-tolerant services.
  - Scope complex logistics features with Product and Operations, and make the trade-offs explicit.
  - Pay down tech debt and remove scaling bottlenecks (likely tied to the TMS rebuild).
  - Mentor engineers, run code and design reviews, own **production health** (on-call, troubleshooting distributed failures, blameless postmortems).
- **What they're really hiring for:** (1) **Strong distributed-systems backend engineering**: services that stay correct and available under real-world messiness (double bookings, late events, partial failures). (2) **Senior-level ownership**: driving architecture and delivery with Product/Ops, plus operational excellence.
- **Red flags / open questions:**
  - The listing expires **2026-12-02** and was reposted. Apply immediately, and ask the recruiter why it's open again (backfill vs. growth).
  - Hybrid vs. in-office: confirm the days per week at the Frisco office.
  - Which team: carrier, shipper portals, ops tooling, pricing/matching, or TMS/AI agents? This changes the prep a lot.
  - Ask about the language stack. Uber's backends were historically Go-heavy, and Freight's TMS lineage includes acquired platforms (e.g., Transplace).
  - Ask about the on-call expectations and incident volume.
  - Leadership: Lior Ron was quoted as CEO in Sept 2025 coverage. Check current leadership before interviews.

## 2. Requirements matrix

_No `profile.md` / `resume.md` was found, so "Your level" and "Gap" are left for you to fill in. Add a `profile.md` at the repo root and re-run to get a tailored analysis._

| # | Requirement | Type | Priority | Your level (fill in) | Gap | Proof to show |
|---|-------------|------|----------|------------|-----|---------------|
| 1 | BS/MS/PhD CS or equivalent; **5+ yrs** SWE | credential | Must | | | Resume |
| 2 | Strong coding in **Go, Java, Python, or C++** | hard | Must (core) | | | Production services in one of them; clean, idiomatic, tested code |
| 3 | **Build and scale microservices + distributed systems with APIs** | system | Must (core) | | | A service you scaled: QPS, latency, failure modes handled |
| 4 | **System performance** | system | Must | | | Profiling and optimization story with before/after numbers |
| 5 | **API design** (contracts, versioning, idempotency) | system | Must (core) | | | gRPC/REST APIs you designed and evolved |
| 6 | **Data modeling** | system | Must (core) | | | Schemas for a complex domain; migrations at scale |
| 7 | Backend testing: **unit, integration, E2E** | hard | Must | | | Test pyramid in CI; testcontainers; contract tests |
| 8 | High-throughput, **low-latency**, fault-tolerant services | system | Must (resp.) | | | p99 targets met; retries/timeouts/circuit breakers; graceful degradation |
| 9 | Engineering excellence: testing, **security**, maintainability, deployment pipelines | system | Must (resp.) | | | CI/CD + security practices you championed |
| 10 | Scope and ship complex features with Product/Ops; manage trade-offs | soft | Must (resp.) | | | A feature you scoped with non-engineers, with the trade-offs made explicit |
| 11 | Shape the technical roadmap: identify debt, bottlenecks, architectural limits | system | Must (resp.) | | | A tech-debt or scalability proposal you drove |
| 12 | Mentor across levels; rigorous code and design reviews; operational ownership | soft | Must (resp.) | | | Mentees, review culture, on-call improvements |
| 13 | **Production health**: troubleshoot distributed failures, monitoring, **blameless postmortems** | system | Must (resp.) | | | Incident you led + postmortem + follow-up fixes |
| 14 | **Data structures & algorithms** applied practically | hard | Strong (preferred; also the coding rounds) | | | LeetCode medium/hard fluency; applied example (geospatial index, scheduling) |
| 15 | **MySQL / SQL Server / Oracle** | hard | Strong | | | Schema, indexing, EXPLAIN, transactions/isolation, replication |
| 16 | Leading technical projects + mentoring | soft | Strong | | | Tech-lead story on a multi-engineer project |
| 17 | **Logistics / transportation domain** | domain | Strong | | | Vocabulary: shipper, carrier, broker, load, lane, tender, FTL/LTL, deadhead, detention, TMS, ELD, EDI 204/214/990 |
| 18* | Correctness under concurrency: idempotency, exactly-once effects, no double-booking of loads | system | Must (inferred: marketplace) | | | Tender acceptance race handled with conditional writes / optimistic locking |
| 19* | Event-driven architecture (Kafka), outbox pattern, sagas | system | Must (inferred: real-time marketplace) | | | Outbox → Kafka; consumer idempotency; replay |
| 20* | Geospatial + time handling (H3/geohash, ETAs, time zones, appointment windows) | domain | Strong (inferred) | | | Nearest-carrier search; ETA computation; tz-correct scheduling |
| 21* | Integrations with shippers/carriers (EDI, APIs, webhooks) and their failure modes | system | Strong (inferred: enterprise portals) | | | Webhook delivery with retries/DLQ; EDI message handling |
| 22* | Observability: metrics, tracing, SLOs, alerting | system | Must (inferred: "monitor service health") | | | OTel + Prometheus/Grafana dashboards; SLO burn-rate alerts |
| 23* | Integrating AI agents/LLM features into backend workflows | hard | Nice (inferred: Insights AI, 30+ agents) | | | A backend endpoint safely invoking an LLM with guardrails |

_Inferred (not stated) requirements are marked with *._

## 3. Company & team research

- **Product / tech context:** Uber Freight connects shippers and carriers (brokerage marketplace) and sells **managed transportation + TMS software** to enterprises. Its Sept 2025 launch, announced in **Frisco**, rebuilt the TMS module by module and added **Insights AI** (reportedly a proprietary freight-trained LLM) plus **30+ AI agents** automating shipment-lifecycle execution. Reported scale: 24M+ loads managed and 6,000+ brands, with managed freight reported at $17B (this posting) to $20B (FreightWaves).
- **Stack evidence:** This posting: Go/Java/Python/C++, microservices, APIs, MySQL/SQL Server/Oracle (the SQL Server/Oracle mention hints at **enterprise TMS lineage**). Uber Engineering posts: Freight **upfront pricing** uses a **Markov Decision Process** framework to generate price sequences for tens of thousands of loads per day (2021). A 2018 Uber Engineering profile says Uber backends are typically **Go microservices**, with Freight matching shippers and carriers analogously to riders and drivers (dated, so verify). Uber's blog also describes shared platform building blocks across verticals including freight.
- **Interview process (reported):** No Freight-specific reports were found; generic Uber senior SWE reports apply as a baseline. Recruiter call → **1-hour technical phone screen** (coding) → onsite of **4–5.5 hours**: typically **2 coding** (LeetCode medium/hard), **1–2 system design**, and **behavioral / collaboration & leadership** (sometimes hiring-manager or "bar raiser"-style). Expect to be grilled on your past projects.
- **Recent news worth mentioning:** The AI-powered TMS + Insights AI + agent launch (Sept 2025); the "rebuilt TMS module by module" framing (likely the source of the tech-debt and architecture work in this posting). I didn't verify a 2026 headline claiming a data breach, so don't raise it unless it comes up.
- Sources: [FreightWaves: rebuilt TMS, procurement, AI](https://www.freightwaves.com/news/uber-freights-new-solutions-rebuilt-tms-procurement-wide-ai-use) · [FreightWaves: $20B managed freight](https://www.freightwaves.com/news/uber-freight-announces-new-tech-offerings-reaches-20b-in-managed-freight) · [Logistics Management: AI-powered TMS](https://www.logisticsmgmt.com/article/uber_freight_launches_ai_powered_tms_platform) · [Digital Commerce 360: agentic AI](https://www.digitalcommerce360.com/2025/09/16/uber-freight-agentic-ai/) · [Uber Eng: Freight MDP pricing](https://www.uber.com/blog/freight-markov) · [Uber Eng: Freight engineer profile (2018)](https://www.uber.com/at/en/blog/sylvain-francois-uber-freight/) · [Uber Engineering blog](https://eng.uber.com/) · [interviewing.io: Uber interview](https://interviewing.io/uber-interview-questions) · Glassdoor Uber interview reviews ([1](https://www.glassdoor.com/Interview/Uber-Interview-E575263-RVW12902511.htm), [2](https://www.glassdoor.com/Interview/Uber-Interview-E575263-RVW82213870.htm))

## 4. Proposed project

### 4.1 Flagship: **Lanewise**, a freight load-matching and tendering backend in Go

**Pitch:** A small version of Uber Freight's core marketplace backend. Shippers post loads through a **Shipper API**. A **matching service** ranks carriers by deadhead distance (H3 geospatial index), equipment, lane history, and price. A **tender service** offers the load to carriers in waves with expiry, guaranteeing that **exactly one carrier wins** even under concurrent accepts. A **tracking service** ingests GPS pings, computes ETAs, and emits geofence events (arrived/departed). Services are **Go microservices** with gRPC + REST APIs on **MySQL**, using the **transactional outbox → Kafka** for events, and are tested at **unit, integration (testcontainers), and E2E** levels. They're load-tested, chaos-tested, and observed with OpenTelemetry. Each chaos game day gets a **blameless postmortem**. Headline claims: **matching p99 X ms at N loads/s, 0 double-tendered loads across M concurrent accept storms, P GPS pings/s ingested, and recovery within Y s after a pod or broker failure.**

**Requirement coverage**

| Requirement | Where the project proves it |
|-------------|-----------------------------|
| #2, #3, #8 Go microservices, distributed, high-throughput/low-latency | 5 Go services (`load`, `carrier`, `match`, `tender`, `tracking`) + an API gateway. Per-service p99 SLOs; connection pooling; context deadlines everywhere; bounded worker pools |
| #5 API design | Protobuf/gRPC between services, REST (OpenAPI via grpc-gateway) for shippers/carriers. **Idempotency keys** on create/accept. Cursor pagination. Versioning policy (`v1` → `v2` field deprecation demo). Error model |
| #6, #15 Data modeling + MySQL | MySQL 8 schemas: loads (stops, appointment windows, equipment, status state machine), carriers (equipment, lanes, compliance), tenders (offers, responses, expiry), outbox. Indexes justified with `EXPLAIN ANALYZE`. Optimistic locking (`version` column) and conditional updates for the accept race. Migrations with gh-ost-style online DDL notes |
| #18, #19 Correctness, events | **Transactional outbox** → Kafka (Redpanda locally). Idempotent consumers (processed-event table). The tender acceptance race is solved via `UPDATE ... WHERE status='OFFERED' AND version=?` with an accept-storm test of 1,000 concurrent accepts and 0 double bookings. Dead-letter topics |
| #14, #20 DSA + geospatial | Matching uses an **H3 index** of carrier locations in Redis (k-ring search) + a scoring heap (top-K). Benchmark vs. a naive scan and MySQL spatial index. ETA from a simple speed model + time-zone-correct appointment windows |
| #7 Testing | Unit (table-driven Go tests, fakes); integration with **testcontainers-go** (MySQL, Redpanda, Redis); **E2E** with docker-compose: post load → match → tender → accept → tracking events; contract tests on protobufs (buf breaking-change check) |
| #4 Performance | k6 load tests (loads/s, accepts/s, pings/s); pprof profiles and one documented optimization (e.g., batch outbox polling, prepared statements, allocation reduction) with before/after |
| #9 Security, maintainability, pipelines | GitHub Actions: lint (golangci-lint), tests, `govulncheck`, image scan (Trivy), buf breaking check, build/push. AuthN via JWT (shipper/carrier scopes), per-tenant authorization on loads |
| #13, #22 Production health, observability, postmortems | OpenTelemetry traces across gRPC + Kafka; Prometheus RED metrics + Kafka consumer lag; Grafana dashboards; SLO burn-rate alerts. **Chaos game days** (kill a `tender` pod mid-accept, pause the Kafka broker, inject MySQL latency) with **blameless postmortems** in `docs/postmortems/` |
| #10, #11 Scoping, roadmap | `docs/rfc-001-tendering.md` (scope, trade-offs, phased rollout). `docs/tech-debt-register.md` with prioritized bottlenecks found in load tests |
| #21 Integrations | Webhook notifier (carrier/shipper status updates) with retries, exponential backoff, signing, DLQ. An EDI 204 (load tender) → JSON adapter stub |
| #17 Domain | Load lifecycle state machine (posted → tendered → covered → in transit → delivered → invoiced). `docs/domain-primer.md` |
| #23 AI (stretch) | `insights` endpoint: an LLM summarizes a load's event timeline into an exception note, with strict input scoping (S3) |
| #1, #12, #16 | Covered elsewhere: resume and behavioral stories |

**Architecture**

```
 Shipper portal / API client ──REST──▶ API gateway (grpc-gateway, JWT, rate limit, idempotency keys)
 Carrier app ─────────────────REST──▶        │ gRPC
                                             ▼
   ┌─────────────┐   ┌──────────────┐   ┌─────────────┐   ┌──────────────┐   ┌───────────────┐
   │ load-svc    │   │ carrier-svc  │   │ match-svc   │   │ tender-svc   │   │ tracking-svc  │
   │ loads,stops │   │ equipment,   │   │ H3 k-ring + │   │ waves,expiry │   │ GPS ingest,   │
   │ state mach. │   │ lanes,comp.  │   │ top-K score │   │ exactly-one  │   │ ETA, geofence │
   └──────┬──────┘   └──────┬───────┘   └──────┬──────┘   │ accept (OCC) │   └──────┬────────┘
          │ MySQL + outbox  │ MySQL            │ Redis    └──────┬───────┘          │ Redis (latest pos)
          ▼                 ▼                  ▲ (H3 index)      │ MySQL + outbox   │
   ────────────────────────── Kafka (Redpanda): load.posted · tender.offered · tender.accepted ·
                              shipment.position · shipment.arrived · notifications ──────────────
          │                                                        │
          ▼                                                        ▼
   webhook-notifier (retries, signing, DLQ)               ETA / exception events → (S3: insights LLM)

 Observability: OTel traces (gRPC + Kafka headers) → Tempo/Jaeger · Prometheus + Grafana · SLO alerts
 Testing: unit · integration (testcontainers-go) · E2E (compose) · k6 load · chaos game days → postmortems
 CI: golangci-lint · go test · govulncheck · buf breaking · Trivy · build/push
```

**Tech choices**

| Choice | Why (tied to posting) |
|--------|----------------------|
| Go | First listed language; Uber's historical backend default |
| gRPC + REST via grpc-gateway, buf | "API contracts"; breaking-change detection enforces API discipline |
| MySQL 8 | Preferred DB (MySQL/SQL Server/Oracle); show transactions, isolation, indexing |
| Transactional outbox + Kafka (Redpanda) | Reliable event publication for a real-time marketplace |
| Redis + H3 | Low-latency geospatial matching; practical DSA |
| testcontainers-go, docker-compose E2E, k6 | "unit, integration, and end-to-end" testing + performance |
| OpenTelemetry, Prometheus, Grafana | "monitor service health"; troubleshoot distributed failures |
| Chaos experiments + postmortem template | "drive blameless post-mortems" |
| GitHub Actions + govulncheck + Trivy | "security … deployment pipelines" |

**Repo structure**

```
lanewise/
├── proto/                   # buf module: load, carrier, match, tender, tracking (v1)
├── services/
│   ├── gateway/             # grpc-gateway, auth, idempotency middleware
│   ├── load/                # domain, repo (MySQL), outbox publisher
│   ├── carrier/
│   ├── match/               # h3 index, scoring, top-K
│   ├── tender/              # waves, expiry scheduler, OCC accept
│   ├── tracking/            # ping ingest, ETA, geofences
│   └── notifier/            # webhooks, retries, DLQ
├── pkg/                     # shared: outbox, kafka, otel, idempotency, errors
├── migrations/              # MySQL schema migrations
├── test/
│   ├── integration/         # testcontainers-go suites
│   ├── e2e/                 # full-flow scenarios
│   ├── load/                # k6 scripts + results
│   └── chaos/               # failure-injection scripts
├── deploy/                  # docker-compose, Helm (kind)
├── observability/           # dashboards, alert rules
├── .github/workflows/
└── docs/                    # RFCs, ADRs, domain primer, tech-debt register, postmortems/, perf notes
```

**Milestones**

| # | Milestone | Deliverable | Est. |
|---|-----------|-------------|------|
| M1 | Load + carrier services | Protos, MySQL schemas + migrations, gateway with JWT + idempotency keys, unit + testcontainers integration tests, CI | 4 evenings |
| M2 | Matching | H3 index in Redis, top-K scoring, benchmark vs. naive/MySQL spatial; match p99 under k6 | 3 evenings |
| M3 | Tendering + events | Outbox → Kafka; tender waves with expiry; OCC accept; **accept-storm test (0 double bookings)**; idempotent consumers; DLQ | 4 evenings |
| M4 | Tracking + E2E + observability | GPS ingest, ETA, geofence events; E2E full-flow test; OTel traces across gRPC + Kafka; Grafana dashboards + SLO alerts | 4 evenings |
| S1 | Chaos + postmortems | 3 chaos game days with blameless postmortems and the resulting fixes | stretch |
| S2 | Integrations | Webhook notifier with signing/retries/DLQ; EDI 204 adapter stub | stretch |
| S3 | AI insights | LLM-generated exception summaries from event timelines, with strict input scoping and an eval set | stretch |

**Metrics to publish:**
- Matching p50/p99 latency and throughput (loads/s) with 10K/100K carriers; H3 vs. naive vs. MySQL spatial
- Tender accept storm: concurrent accepts per load and **double-booking count (target 0)**; accept p99
- Tracking ingest: pings/s per instance; end-to-end event latency (ping → geofence event)
- Recovery: time to resume after killing a pod or pausing the broker; consumer lag drain time
- Test pyramid counts; CI duration; buf breaking-change checks passed
- One profiling-driven optimization with before/after (CPU, allocations, p99)

**Design decisions to be ready to defend**
1. **Exactly-one tender acceptance.** Optimistic concurrency on MySQL vs. distributed lock (Redis) vs. a single-writer partition (Kafka key = load_id). Correctness, latency, failure behavior, and why you chose what you did.
2. **Transactional outbox vs. dual writes vs. CDC (Debezium).** Atomicity, ordering per aggregate, operational cost, and duplicate handling with idempotent consumers.
3. **Matching index design.** H3 resolution choice, k-ring radius expansion, staleness of carrier positions, top-K scoring complexity, and when you'd move to a precomputed or ML ranking.
4. **API contracts.** gRPC internal and REST external; idempotency keys for client retries; versioning and deprecation; backward-compatible protobuf evolution enforced by buf.
5. **Failure handling.** Timeouts, retries with jitter, circuit breakers, bulkheads, and graceful degradation (e.g., when matching is down, fall back to the last known carrier list) without breaking correctness.

### 4.2 Side projects

- **Geospatial nearest-carrier benchmark** (weekend), covering #14 and #20: implement and benchmark nearest-K search over 1M simulated truck positions using a naive scan, geohash buckets, H3 k-rings, a k-d tree, and MySQL spatial indexes. Report latency, memory, and update cost. Deliverable: a Go repo + results table + write-up. It doubles as a DSA story for interviews.
- **MySQL load-board tuning lab** (weekend), covering #6 and #15: a 10M-row synthetic loads table with the queries a load board needs (by origin/destination region, equipment, pickup window, status). Iterate on composite indexes, covering indexes, partitioning by pickup date, and keyset pagination with `EXPLAIN ANALYZE` at each step. Add one isolation-level experiment showing a lost-update anomaly and its fix. Deliverable: a notebook-style README with timings.

### 4.3 Presenting it

- README outline: problem (match freight to carriers fast, never double-book, track reliably) → architecture → demo GIF (post load → match → tender storm → one winner → tracking events) → benchmarks → correctness proofs (accept storm, idempotency) → chaos results + postmortems → design decisions (ADRs)
- Demo: a 3-minute video. Run the E2E flow, fire 1,000 concurrent accepts to show a single winner, kill the `tender` pod mid-flow, and show recovery in Grafana and the trace view.
- Draft resume bullets:
  - Built a Go microservices freight-matching and tendering backend (gRPC, MySQL, Kafka outbox, Redis/H3) that matches loads at **p99 [X] ms for [N] loads/s** and guarantees **zero double-tendered loads** under [M] concurrent accepts.
  - Designed API contracts with idempotency keys and buf-enforced backward compatibility, and a test pyramid (unit, testcontainers integration, E2E, k6 load) gating every merge.
  - Ran chaos game days with OpenTelemetry tracing and blameless postmortems, cutting recovery time after broker or pod failures to **[Y] s**.

## 5. Study plan

Evenings and weekends alongside full-time work, about 4 weeks. **Apply today (the listing expires 2026-12-02).** Uber-style loops weigh coding heavily, so keep **daily LeetCode** running throughout.

| Week | Focus (gap) | Resources | Output / checkpoint |
|------|-------------|-----------|---------------------|
| 1 | Coding interview fluency (#14) + Go depth (#2) | NeetCode 150 / Blind 75 (graphs, heaps, intervals, sliding window, union-find, Dijkstra); *Learning Go* (Jon Bodner, 2nd ed.); Go blog on concurrency patterns and context | 25 problems; M1 |
| 2 | Distributed systems + data (#3, #6, #18, #19) | *Designing Data-Intensive Applications* ch. 5, 7, 8, 9, 11; microservices.io patterns (outbox, saga, idempotent consumer); MySQL 8 Reference Manual (InnoDB locking, isolation levels, EXPLAIN) | 20 problems; M2 + M3 |
| 3 | System design practice (#5, #8, #11) | Alex Xu, *System Design Interview* Vol. 1 & 2 (proximity service, ride-hailing-style matching, notification system, payment system); Uber Engineering blog posts (H3, Freight pricing MDP) | 3 timed mock designs; M4 |
| 4 | Reliability + domain + behavioral (#13, #17, #22) | Google SRE Book (monitoring, postmortem culture, handling overload); OpenTelemetry Go docs; freight basics (FreightWaves explainers; FMCSA basics; EDI 204/214/990 overviews) | Chaos game day + postmortem; STAR story bank |

## 6. Interview prep

### Likely rounds
Recruiter call → technical phone screen (about 60 min, 1–2 coding problems) → onsite/virtual loop (about 4–5 hrs): coding ×2 (medium/hard), system design ×1–2 (logistics-flavored likely), behavioral / collaboration & leadership (and/or hiring manager), with deep dives into your past projects.

### Technical questions (derived from responsibilities)
- **Coding (DSA)**
  - Typical patterns: graph shortest path (route/ETA), interval scheduling (appointment windows, dock doors), heap top-K (best carriers), union-find (grouping lanes), sliding window (GPS ping smoothing), design-an-LRU/rate limiter.
  - Q (practice): Given carriers' locations and capacities and a stream of loads, assign each load to the nearest available carrier within a radius. Discuss complexity and data structures.
- **Distributed systems / correctness**
  - Q: Two carriers accept the same load at the same millisecond. Guarantee one winner.
  - What a strong answer covers: conditional update / OCC with version, or a single-writer partition by load_id; idempotency keys for retried accepts; how the loser is informed; behavior during DB failover; tests that prove it.
  - Q: Publishing "load covered" to Kafka sometimes fails after the DB commit. Fix it.
  - What a strong answer covers: transactional outbox or CDC; at-least-once delivery + idempotent consumers; ordering per key; monitoring outbox lag.
- **API design / data modeling**
  - Q: Design the API and data model for loads with multiple stops, appointment windows, and status changes.
  - What a strong answer covers: aggregate boundaries; a stops table with sequence; time zones (store UTC + IANA tz); a status state machine with an audit/history table; optimistic locking; indexes for the common queries; idempotent create; webhooks for status.
- **Performance**
  - Q: p99 latency of the quote/match endpoint jumped from 80 ms to 400 ms after a deploy. Investigate.
  - What a strong answer covers: compare traces before/after; DB query plans (missing index, N+1); lock contention; GC/allocations (pprof); downstream latency; connection pool exhaustion; rollback first, then root cause.
- **Production health**
  - Q: Kafka consumer lag for tracking events is growing and customers see stale ETAs. What do you do?
  - What a strong answer covers: mitigate (scale consumers up to the partition count, shed non-critical work), find the cause (hot partition, slow DB writes, poison message), DLQ, communication, a postmortem with action items.
- **Testing**
  - Q: How do you test a tendering flow that spans 3 services and Kafka?
  - What a strong answer covers: unit tests on domain logic; integration tests with real MySQL/Kafka via testcontainers; contract tests on protobufs/events; a small number of E2E tests; deterministic time (fake clocks for expiry); concurrency tests.

### System design prompts
- **"Design Uber Freight's load-matching and tendering system."** Key points: shipper load intake, carrier supply (location, equipment, preferences), the matching/ranking pipeline (geo index + scoring, possibly ML), tender waves/expiry, exactly-one acceptance, pricing integration, notifications, scale and hot spots (end of quarter, peak lanes), observability, failure modes.
- **"Design real-time shipment tracking and ETA for millions of active loads."** Key points: ingestion from ELDs/apps/APIs; Kafka partitioning; dedupe/ordering of late pings; storage (hot latest position vs. cold history); ETA computation; geofence detection; customer push (webhooks/websockets); SLAs; cost.
- **"Design a shipper enterprise portal API used by Fortune 500 integrations."** Key points: multi-tenancy, auth (OAuth2 client credentials), rate limits, idempotency, bulk endpoints, webhooks, versioning, EDI coexistence, SLAs.

### Behavioral (mapped to posting's values/responsibilities)
| Theme from posting | Question | Story to prepare (STAR) |
|--------------------|----------|-------------------------|
| Lead system architecture | An architectural decision you drove and its long-term impact. | Options, data, decision, outcome |
| Scope and deliver with Product/Ops | A complex feature where you renegotiated scope. | Trade-offs, communication, delivery |
| Shape the roadmap / tech debt | Convincing the team to invest in tech debt. | Evidence (incidents, latency), plan, payoff |
| Mentor and review | How you've raised the bar via reviews or mentoring. | Specific mentee or review practice |
| Own production health | The worst incident you handled; the postmortem. | Detection, mitigation, blameless follow-ups |
| Engineering excellence | A testing or deployment practice you introduced. | Before/after metrics |

### Questions to ask them
- Which team is this (carrier, shipper portals, ops tooling, pricing/matching, TMS/AI agents), and what's the first project?
- What's the language and data stack for this team (Go/Java; MySQL/SQL Server; Kafka)?
- How is the TMS rebuild progressing, and which architectural limits are you hitting?
- What does on-call look like, and how many incidents per month?
- How do engineers work with Operations day to day?
- Why was the role reposted (backfill or growth)? What's the hybrid policy in Frisco?

## 7. Resume & application tailoring

- **Keywords to mirror (from posting):** scalable backend services, microservices, distributed systems, APIs, high-throughput, low-latency, Go, Java, Python, C++, system architecture, data models, API contracts, resilient, fault-tolerant, automated backend testing (unit, integration, end-to-end), security, code maintainability, deployment pipelines, technical scope, trade-offs, technical roadmap, technical debt, bottlenecks, mentoring, code and system design reviews, operational ownership, production health, reliability, troubleshooting, monitoring, blameless post-mortems, availability, system performance, data modeling, data structures and algorithms, MySQL/SQL Server/Oracle, logistics and transportation.
- **Bullets to rewrite / emphasize:** Lead with **scale + latency + correctness** numbers for services you built. Show API and data-model ownership. Include one incident/postmortem bullet and one mentoring/tech-lead bullet. Add any marketplace, logistics, or real-time matching experience prominently.
- **Cover note angle:** "I build backend systems that stay correct when the real world is messy: concurrent accepts, late events, partial failures. They're observable enough to fix fast. Lanewise (link) is a small Go freight-matching and tendering backend with zero double-bookings under load, outbox-driven events, and chaos-tested recovery."

## 8. Timeline & checklist

- [ ] **Apply today** (listing valid through 2026-12-02; reposted, so likely still open)
- [ ] Add `profile.md` and fill in "Your level / Gap" in §2
- [ ] Daily LeetCode (medium/hard) for 4 weeks
- [ ] Project M1–M2: load/carrier services + matching benchmark (weeks 1–2)
- [ ] M3–M4: tendering with outbox + accept storm, tracking, E2E, observability; README + demo (weeks 3–4)
- [ ] Side project: geospatial nearest-carrier benchmark (or MySQL tuning lab)
- [ ] Resume tailored with keywords + measured bullets
- [ ] Referral outreach (Uber Freight engineers in Frisco / Chicago)
- [ ] Mock interviews: coding ×3, system design ×2 (matching, tracking), behavioral ×1
