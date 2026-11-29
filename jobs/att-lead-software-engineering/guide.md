# Lead Software Engineering — AT&T

> Source: https://builtin.com/job/lead-software-engineering/12515155 · Captured: 2026-11-26 · Location: Plano, TX (2900 W. Plano Pkwy), in-office 5 days/week, no relocation · Level: Senior / Lead IC · Comp: $168,104 – $237,400

> ⚠️ PERM ad check: **Likely PERM** — "Bachelor's degree, or foreign equivalent degree… 5 years of progressive, post-baccalaureate experience in the job offered or a related occupation"; all-caps `JOB TITLE:` / `JOB LOCATION:` / `DUTIES:` / `REQUIREMENTS:` labels; an exhaustive tool list repeated word for word; an exact street address and "no relocation"; salary stated to the dollar; several near-identical Plano listings on att.jobs. Confirm with the recruiter that this is an open headcount before investing heavily.

## 1. Role snapshot

- **What the team does:** The posting doesn't name the team. "Java-based high-volume and high-transaction e-commerce applications" plus Built In's *Retail / Mobile* tags point to AT&T's consumer digital commerce: att.com shopping, device and plan ordering, cart and checkout, and order management. Treat this as inferred and confirm it with the recruiter.
- **What this hire will actually do day to day:**
  - Lead design of Spring/REST microservices on commerce flows (catalog → cart → checkout → order → fulfillment) and review other engineers' designs and code.
  - Build event-driven integrations (Kafka, MQ, RabbitMQ) between commerce services and back-office systems (billing, provisioning, inventory).
  - Own quality: unit, functional, and BDD automation (JUnit/Spock/Mockito, Cucumber, Selenium), Sonar gates, and Jenkins/Maven/Nexus pipelines.
  - Do performance tuning, monitoring, deployments, and production support, including peak events like iPhone launch day.
  - Deploy to a hybrid estate: AWS, Azure, and on-prem OpenStack, with Docker/Kubernetes and Terraform/Ansible/Chef.
- **What they're really hiring for:** (1) **A Java/Spring engineer who has run high-transaction commerce systems in production**, meaning correctness under concurrency, resilience, and peak-traffic tuning. (2) **A hands-on tech lead** who sets design and quality standards for a Scrum/Kanban team.
- **Red flags / open questions:**
  - **This looks like a PERM labor-certification posting.** The wording ("Bachelor's degree, or foreign equivalent… 5 years of progressive, post-baccalaureate experience in the job offered or a related occupation"), the full list of every tool, and the exact street address are typical of ads AT&T must run for green-card sponsorship of an existing employee. Several near-identical Plano "Lead Software Engineering" listings appear on att.jobs. **Before investing heavily, ask the recruiter whether this is an open headcount**, or search att.jobs for a non-PERM version of the same role.
  - The role requires 5 days in office with no relocation, so the posting effectively requires you to live near Plano.
  - Which team is it: consumer commerce, business (B2B) ordering, or retail-store systems?
  - What is the real stack? A list of 35+ tools means nobody uses all of them. Which messaging layer (Kafka vs. IBM MQ vs. RabbitMQ) and which cloud (Azure vs. AWS vs. OpenStack) carry production traffic?
  - What does "Lead" mean here: number of reports or mentees, and how much of the job is coding vs. coordination?

## 2. Requirements matrix

_No `profile.md` or `resume.md` was found, so "Your level" and "Gap" are left for you to fill in. Add a `profile.md` at the repo root and re-run to get a tailored analysis._

| # | Requirement | Type | Priority | Your level (fill in) | Gap | Proof to show |
|---|-------------|------|----------|------------|-----|---------------|
| 1 | Java-based high-volume, high-transaction **e-commerce** applications | domain | Must | | | A commerce system you shipped: TPS, peak-day numbers, an oversell or double-charge bug you prevented |
| 2 | Web apps with Java + Spring + REST | hard | Must | | | Spring Boot 3 services: validation, error model, versioning, OpenAPI |
| 3 | Microservices architecture design | system | Must | | | Service boundaries, data ownership, sagas, and API contracts you designed and can defend |
| 4 | Async messaging, stream processing, event-driven computing (Kafka, MQ, RabbitMQ) | system | Must | | | Outbox pattern, idempotent consumers, DLQs, Kafka Streams aggregation, consumer-lag runbook |
| 5 | NoSQL: Cassandra, MongoDB | hard | Must | | | Query-first Cassandra data model; Mongo document design for a catalog |
| 6 | Cloud + containers: AWS, Azure, OpenStack, Docker, Kubernetes | hard | Must | | | Helm/k8s manifests with probes, HPA, resource limits; deploy to at least one cloud |
| 7 | IaC / config mgmt: Terraform, Ansible, Chef | hard | Must | | | Terraform modules (remote state, environments); an Ansible playbook; know Chef concepts |
| 8 | Build + CI/CD: GitHub, Maven, Jenkins, Nexus, Sonar | hard | Must | | | Declarative Jenkinsfile: build → test → Sonar quality gate → publish to Nexus → deploy |
| 9 | Testing: JUnit, Spock, Mockito, JMock, Selenium, Cucumber, SoapUI, Postman | hard | Must | | | Test pyramid in one repo: JUnit 5/Mockito units, Spock specs, Cucumber BDD, Selenium E2E, Postman/Newman contracts |
| 10 | Tuning, monitoring, deployment, production support | system | Must | | | Load-test results before and after tuning; dashboards; a production incident story |
| 11 | Technical leadership of software engineers; cross-functional design | soft | Must | | | Design docs or RFCs you led; mentoring; leading a team through a migration |
| 12 | Front end: HTML5, JavaScript frameworks, CSS3 | hard | Must (light) | | | A small checkout UI (React or Vue) that the Selenium tests drive |
| 13 | Groovy | hard | Must (light) | | | Spock tests and Jenkins pipelines are both Groovy, so this comes for free |
| 14 | Unix/Linux CLI | hard | Must | | | Debugging live JVMs: `jcmd`, `jstack`, `top -H`, `ss`, `journalctl`, log grepping |
| 15 | Agile: Scrum and Kanban | soft | Must | | | How you ran ceremonies or WIP limits; how you handled estimation and interrupt work |
| 16 | BS in CS / IS / EE + 5 years progressive experience | credential | Must | | | Resume |
| 17* | Payment and order correctness: idempotency keys, exactly-once *effects*, distributed transactions (saga) | system | Must (inferred) | | | Proof of no double charge or oversell under concurrent load and retries |
| 18* | Resilience at peak: rate limiting, circuit breakers, bulkheads, caching (Redis) | system | Must (inferred) | | | Resilience4j config plus a chaos test showing graceful degradation |
| 19* | JVM performance: GC tuning, thread pools, connection pools, virtual threads (Java 21) | hard | Strong (inferred) | | | Flame graph or JFR before and after; p99 improvement |
| 20* | Observability: metrics, tracing, logs (Micrometer, OpenTelemetry, Grafana, Splunk or Dynatrace) | system | Strong (inferred) | | | Trace of one checkout spanning 4+ services |
| 21* | Telecom commerce domain: device + plan + port-in + credit check + installment billing | domain | Nice (inferred) | | | Model a "phone + plan" order in the project |
| 22* | Security: OAuth2/JWT, PCI-DSS awareness, secrets management | domain | Strong (inferred) | | | Spring Security resource server; no card data stored (tokenized) |

_Inferred (not stated) requirements are marked with *._

**Reading the list:** PERM-style postings list every tool anyone on the team has touched. In interviews, depth matters for rows 1–4, 9–11, and 17–18. For rows 6–8, working fluency is enough. For JMock, SoapUI, Chef, and OpenStack, knowing the concepts and being able to say "used it / would ramp in a week" is usually enough.

## 3. Company & team research

- **Product / tech context:** AT&T sells devices, wireless plans, and fiber through att.com, the myAT&T app, and retail stores. These are the "high-transaction e-commerce" systems. Traffic is very spiky (device launches, Black Friday). Orders are unusually complex for retail: a single checkout can include device financing, a credit check, a number port-in, plan provisioning, and a trade-in.
- **Stack evidence:** No public AT&T engineering write-up of the att.com commerce stack was found, so Kafka or Cassandra use there is unconfirmed. Other AT&T Plano "Lead Software Engineer" listings name **Java 11/17, Spring, and Kafka** for async processing. An AT&T Principal System Engineer posting for digital architecture (eCommerce) mentions commerce/catalog and personalization platforms. AT&T's innovation blog has long described microservices as its foundation for new systems. Separately, AT&T has an Azure-first cloud strategy (it moved network cloud workloads to Azure in 2021), so expect Azure + on-prem as much as AWS.
- **Interview process (reported, thin data):** Glassdoor's small sample shows a recruiter screen, a phone or technical interview, and sometimes a panel. One Dallas senior candidate described a technical conversation with a Lead SWE and **no live coding**, followed by a hiring-manager chat. Another reported a take-home "build a REST API" task. Average time to hire was about 26 days. Prepare for both a conversational deep-dive and a possible HackerRank or take-home.
- **Recent news worth mentioning:** AT&T is heavily investing in fiber and 5G, and runs large-scale agentic AI (about 500 production workflows; see `jobs/att-principal-ai-agent-engineer/guide.md`). AI-assisted ordering or care touching commerce flows is a reasonable "where is this going" question to ask.
- Sources:
  - [Built In posting](https://builtin.com/job/lead-software-engineering/12515155)
  - Similar AT&T Plano listings: [att.jobs Lead Software Engineer](https://att.jobs/job/plano/lead-software-engineer/117/80140773344) · [att.jobs Lead Software Engineering](https://www.att.jobs/job/plano/lead-software-engineering/117/90370626912) · [att.jobs Lead Software Engineering](https://www.att.jobs/job/plano/lead-software-engineering/117/87851892320)
  - [Monster: AT&T Principal System Engineer — Digital Architecture (eCommerce)](https://www.monster.com/job-openings/principal-system-engineer-digital-architecture-ecommerce-atlanta-ga--d05b2945-784e-4b36-81ed-e371dc607d0a)
  - [AT&T Innovation Blog: building-block approach / microservices](https://about.att.com/innovationblog/building_block_appro)
  - Glassdoor AT&T interview reviews: [1](https://www.glassdoor.com/Interview/AT-and-T-Interview-E613-RVW93069074.htm) · [2](https://www.glassdoor.com/Interview/AT-and-T-Interview-E613-RVW269304.htm) · [3](https://www.glassdoor.ca/Interview/AT-and-T-Interview-E613-RVW19639294.htm)

## 4. Proposed project

### 4.1 Flagship: **LaunchDay** — a telecom device-and-plan checkout that survives a launch-day spike

**Pitch:** A small att.com-style commerce platform. A customer buys a phone with a plan and a trade-in, and the order flows through Spring Boot microservices using Kafka sagas. The project's claim is measured: **zero oversells and zero double charges at N orders/sec with injected failures**. That is the core problem of the job's "high-volume, high-transaction e-commerce" requirement.

**Requirement coverage**

| Requirement | Where the project proves it |
|-------------|-----------------------------|
| #1 High-transaction e-commerce | Inventory reservation with no oversell under concurrent checkout of a limited device SKU; the launch-day load test |
| #2 Java + Spring + REST | 5 Spring Boot 3 (Java 21) services with OpenAPI specs, RFC 7807 problem responses, and versioned APIs |
| #3 Microservices | Database per service, a choreographed saga (order → inventory → payment → provisioning), and an API gateway |
| #4 Async / stream / event-driven (Kafka, RabbitMQ, MQ) | Transactional outbox → Kafka; idempotent consumers with retry topics and a DLQ; a **Kafka Streams** job computing live sell-through per SKU; **RabbitMQ** for notification work queues; IBM MQ covered in the study plan (or the `ibmcom/mq` dev container as a stretch) |
| #5 Cassandra, MongoDB | **Cassandra**: order history by customer and order event log (query-first tables). **MongoDB**: product catalog (device variants, plan bundles as documents). Postgres for inventory and payment, where strong transactions matter |
| #6 Docker, Kubernetes, cloud | Docker images (Jib), Helm chart, runs on `kind` locally; stretch deploy to AKS or EKS |
| #7 Terraform, Ansible | Terraform for the cloud cluster and managed Kafka/DB; an Ansible playbook that provisions a load-generator VM |
| #8 GitHub, Maven, Jenkins, Nexus, Sonar | Maven multi-module build; `Jenkinsfile` (in Docker Compose with Nexus + SonarQube) with a **quality gate that fails the build**; GitHub Actions mirror |
| #9 Testing toolchain | JUnit 5 + Mockito units; **Spock** specs for saga logic; Testcontainers integration tests (Kafka/Cassandra/Mongo); **Cucumber** checkout scenarios; **Selenium** E2E on the UI; **Postman/Newman** API collection in CI |
| #10 Tuning, monitoring | Gatling or k6 load test; Micrometer → Prometheus/Grafana; OpenTelemetry traces; a documented tuning pass (pool sizes, virtual threads, GC) with before/after numbers |
| #11 Leadership | Covered by `docs/adr/` (architecture decision records) and a CONTRIBUTING/code-review guide, which shows the "set standards" side; real leadership stories come from existing experience |
| #12, #13 HTML5/JS/CSS, Groovy | A minimal React (or Vue) checkout page; Groovy via Spock + Jenkinsfile |
| #14 Linux | A runbook (`docs/runbook.md`) using `jcmd`/`jstack`/`kubectl`/`kafka-consumer-groups` to diagnose a stuck consumer |
| #15 Agile | Covered elsewhere (behavioral stories); optionally a GitHub Projects Kanban board for the build |
| #17*, #18* Correctness and resilience | Idempotency-Key header on checkout; outbox; Resilience4j circuit breaker + bulkhead on the payment gateway; chaos script that kills pods during load |

**Architecture**

```
          React checkout UI  (Selenium E2E)
                    │ HTTPS
            ┌───────▼────────┐
            │  API Gateway   │  Spring Cloud Gateway: rate limit, JWT, Idempotency-Key
            └──┬─────┬────┬──┘
     REST      │     │    │
   ┌───────────▼┐ ┌──▼────────┐ ┌▼────────────┐
   │ catalog-svc│ │ order-svc │ │inventory-svc│
   │  MongoDB   │ │ Cassandra │ │  Postgres   │  (SELECT … FOR UPDATE / conditional decrement)
   └────────────┘ └──┬───▲────┘ └──▲──────┬───┘
                     │   │ outbox  │      │ outbox
            ═════════▼═══╪═════════╪══════▼══════════  Kafka
            order.created│  inventory.reserved / .rejected
            payment.*    │  order.confirmed / .cancelled (compensation)
            ═════════╤═══╪═══════════════════════════
                     │   │
             ┌───────▼───┴┐    ┌────────────────────┐
             │payment-svc │    │ salesboard-streams │  Kafka Streams: sell-through/SKU,
             │ Postgres + │    │  (stream process.) │  orders/sec, rejection rate
             │ mock PSP w/│    └────────────────────┘
             │ fault inj. │
             └─────┬──────┘
                   │ order.confirmed
            ┌──────▼──────────┐   RabbitMQ work queue   ┌──────────────┐
            │ notification-svc│ ──────────────────────▶ │ email/SMS    │
            └─────────────────┘                         │ workers (x3) │
                                                        └──────────────┘
  Observability: Micrometer → Prometheus/Grafana · OTel → Jaeger/Tempo
  CI/CD: GitHub → Jenkins → Maven → Sonar gate → Nexus → Helm → kind / AKS
```

**Tech choices**

| Choice | Why (tied to posting) |
|--------|----------------------|
| Java 21 + Spring Boot 3 | "Java, Spring, and REST". Java 21 virtual threads give a tuning story |
| Kafka + transactional outbox | "asynchronous message processing… event-driven computing". Outbox is the standard answer to the dual-write problem |
| Kafka Streams | "stream processing", the posting's one stream-specific ask |
| RabbitMQ for notifications | Posting names "Rabbit". Using it for a *work queue* (competing consumers, per-message ack) rather than an event log shows you know when each fits |
| Cassandra for orders, Mongo for catalog, Postgres for inventory/payment | Posting names Cassandra and Mongo. Each store's job matches its strengths, and you can defend why inventory is *not* in Cassandra |
| Spock + JUnit + Mockito + Cucumber + Selenium + Postman | Covers almost the entire testing list in one codebase |
| Jenkins + Nexus + Sonar (docker-compose) | Exact CI stack named. GitHub Actions alone would miss the keywords |
| Helm on kind, Terraform for AKS | Kubernetes + Terraform + Azure; AT&T leans Azure |

**Repo structure**

```
launchday/
├── pom.xml                      # Maven parent (BOM, Jib, Sonar, JaCoCo)
├── common-events/               # Avro/JSON schemas, outbox lib
├── gateway/
├── catalog-service/             # Mongo
├── order-service/               # Cassandra, saga orchestration state
├── inventory-service/           # Postgres, reservation logic
├── payment-service/             # Postgres, mock PSP with fault injection
├── notification-service/        # RabbitMQ producer + workers
├── salesboard-streams/          # Kafka Streams topology
├── web/                         # React checkout UI
├── tests/
│   ├── bdd/                     # Cucumber features + steps
│   ├── e2e/                     # Selenium (Groovy or Java)
│   ├── postman/                 # collection + Newman env
│   └── load/                    # Gatling or k6 scenarios
├── deploy/
│   ├── docker-compose.yml       # local full stack
│   ├── ci/                      # Jenkins + Nexus + SonarQube compose
│   ├── helm/launchday/
│   ├── terraform/{aks,eks}/
│   └── ansible/loadgen.yml
├── Jenkinsfile
├── docs/
│   ├── adr/                     # 0001-outbox.md, 0002-inventory-store.md, …
│   ├── runbook.md
│   └── benchmarks.md
└── README.md
```

**Milestones**

| # | Milestone | Deliverable | Est. |
|---|-----------|-------------|------|
| M1 | Happy-path checkout | catalog/order/inventory/payment services, REST + Kafka saga, docker-compose up, JUnit/Mockito + Testcontainers | 4–5 evenings |
| M2 | Correctness | Outbox, idempotent consumers, Idempotency-Key, compensation on payment failure, Spock specs proving no oversell | 3 evenings |
| M3 | Quality pipeline | Jenkinsfile + Nexus + Sonar gate, Cucumber + Postman/Newman + Selenium on a minimal UI | 3 evenings |
| M4 | Launch-day benchmark | Gatling/k6 spike test, Grafana dashboard, tuning pass, `benchmarks.md` | 2–3 evenings |
| S1 | Stream + Rabbit | Kafka Streams salesboard; RabbitMQ notification workers with DLQ | 2 evenings |
| S2 | Kubernetes + cloud | Helm on kind, HPA, chaos (kill pods mid-load); Terraform AKS deploy (destroy after recording) | 1 weekend |
| S3 | Telecom realism | Plan bundles, trade-in credit, port-in step as a long-running saga with timeouts | 1 weekend |

**Metrics to publish:**
- Sustained and peak checkout throughput (orders/sec) on a stated machine; p50/p95/p99 latency for `POST /checkout`.
- **Oversell count = 0** and **double-charge count = 0** across N concurrent buyers of a 100-unit SKU, with 10% injected payment timeouts and client retries.
- Recovery time and consumer lag after killing a consumer pod mid-test.
- Before/after the tuning pass (for example platform threads vs. virtual threads, or Hikari pool size), with p99 delta.
- Test counts by layer and Sonar coverage %; CI pipeline duration.

**Design decisions to be ready to defend**
1. **Choreography vs. orchestration saga.** Choreography decouples services but hides the flow. Orchestration (order-service owns a state machine) makes timeouts and compensation explicit. Pick one, and say when you'd switch.
2. **Where inventory lives.** Postgres conditional decrement (`UPDATE … SET qty = qty-1 WHERE qty > 0`) vs. Redis Lua vs. a Cassandra LWT. Tradeoffs: contention on hot SKUs, latency, correctness, sharding a hot row.
3. **Exactly-once.** Kafka EOS covers Kafka→Kafka only. External side effects (the payment) need idempotency keys plus dedup tables. Explain at-least-once + idempotency as the real guarantee.
4. **Kafka vs. RabbitMQ vs. IBM MQ.** Log vs. queue semantics; replay; ordering per partition; per-message ack/TTL/priority; when an enterprise sticks with MQ (mainframe/back-office integration, XA).
5. **Cassandra data modeling.** Partition key `customer_id` with clustering `order_ts DESC`; why you don't query by status without a second table; tombstones and TTL.

### 4.2 Side projects

- **Hybrid-cloud IaC kit** (weekend). Covers #6/#7: the same small Spring service deployed with **Terraform** to Azure (AKS or App Service) *and* AWS (ECS/EKS) from one module interface; **Ansible** configures a Linux VM (JDK, systemd unit, log rotation); an equivalent **Chef** recipe for the same VM, with a short README comparing push (Ansible) vs. pull (Chef). Read OpenStack Heat/Terraform provider docs for talking points.
- **Jenkins shared library for Java teams** (weekend). Covers #8/#11 and the "set standards" lead angle: a Groovy shared library (`javaServicePipeline()`) that every service can call, with Maven build, JaCoCo, Sonar quality gate, Nexus publish with semver, container scan, and Spock tests for the library itself. It doubles as a leadership story: "I standardized CI for N services."

### 4.3 Presenting it

- README outline: problem ("launch day: 100 phones, 10,000 buyers, flaky payment provider") → demo GIF of the load test and Grafana → architecture → benchmarks table → ADRs → what's next.
- Demo: 60–90s screen recording. Start Gatling, Grafana spikes, kill a pod, lag recovers, final tally shows 100 sold, 0 oversold, 0 double-charged.
- Draft resume bullets (replace bracketed numbers with your measurements):
  - Designed an event-driven checkout platform (Java 21, Spring Boot, Kafka sagas, transactional outbox) that sustained **[X] orders/sec at p99 [Y] ms** with **zero oversells or double charges** under 10% injected payment failures.
  - Built a Jenkins/Maven/Nexus/SonarQube pipeline with a layered test suite (JUnit/Mockito, Spock, Cucumber, Selenium, Postman), reaching **[Z]% coverage** and blocking merges on quality-gate failure.
  - Cut checkout p99 latency by **[N]%** through JVM and connection-pool tuning (virtual threads, Hikari sizing), validated with Gatling spike tests and OpenTelemetry tracing on Kubernetes.

## 5. Study plan

Order is (priority × likely gap). Adjust once you fill in §2. Assumes ~8–10 hrs/week alongside a full-time job.

| Week | Focus (gap) | Resources | Output / checkpoint |
|------|-------------|-----------|---------------------|
| 1 | Microservices data patterns: saga, outbox, idempotency, CQRS | Chris Richardson, *Microservices Patterns* (ch. 3–4, 6–7); microservices.io pattern pages; Kleppmann, *Designing Data-Intensive Applications* ch. 7, 9, 11 | Project M1; can whiteboard outbox + saga with failure cases |
| 2 | Kafka in depth + Kafka Streams; RabbitMQ vs. MQ | *Kafka: The Definitive Guide* (2nd ed.); Confluent docs on idempotent producer / EOS; Kafka Streams docs; RabbitMQ tutorials 1–6; IBM MQ "concepts" docs | M2; explain partitions, consumer groups, rebalancing, ISR, `acks=all` |
| 3 | Testing toolchain + CI | Spock docs; Cucumber JVM docs; Selenium WebDriver docs; Testcontainers docs; Jenkins Pipeline syntax docs; SonarQube quality-gate docs | M3: green Jenkins pipeline with Sonar gate |
| 4 | Performance + observability | Spring Boot Actuator/Micrometer docs; JDK Flight Recorder / Mission Control; Gatling docs; *Java Performance* (Scott Oaks, 2nd ed.); JEP 444 (virtual threads) | M4 + `benchmarks.md` |
| 5 | Cassandra + MongoDB modeling | DataStax "Data Modeling" docs; *Cassandra: The Definitive Guide* (3rd ed.) ch. 5; MongoDB schema design patterns docs | ADR on store choice; 3 Cassandra tables for order queries |
| 6 | Cloud/IaC/k8s: Terraform, Ansible, Chef, Helm, AKS | Terraform tutorials (HashiCorp); Ansible "Getting Started"; Chef "Learn Chef" basics; Kubernetes docs (probes, HPA, PDB); Helm docs | S2 + side project 1 |
| 7 | System design + coding refresh | *System Design Interview* vol. 1–2 (Alex Xu): ticketing, payment, and e-commerce chapters; LeetCode medium in Java (hashmaps, heaps, concurrency) | 2 mock system designs (see §6) |
| 8 | Leadership stories + mocks | Will Larson, *Staff Engineer* (archetypes, writing design docs); prepare STAR stories (§6) | Mock loop: technical, design, behavioral |

## 6. Interview prep

### Likely rounds
Recruiter screen (confirm headcount, team, and onsite requirement) → possibly an online assessment or REST API take-home → technical deep dive with a Lead/Principal SWE (often conversational: Java, Spring, microservices, Kafka, past projects) → hiring manager (leadership, Agile, production support) → sometimes a panel. Bring architecture diagrams of past systems.

### Technical questions (derived from responsibilities)
- **Java / Spring**
  - Q: How does `@Transactional` work, and why might it silently not apply? *Covers: proxies, self-invocation, propagation, checked vs. runtime exception rollback.*
  - Q: Explain `HashMap` vs. `ConcurrentHashMap` internals; what's `CompletableFuture` good for in an aggregator endpoint? *Covers: bins/treeification, CAS, thread pools, timeouts, avoiding the common pool.*
  - Q: When would virtual threads help a Spring Boot service and when not? *Covers: I/O-bound blocking, pinning with `synchronized`, connection pool as the real limit.*
- **High-transaction commerce**
  - Q: Two customers click "buy" on the last iPhone at the same moment. Walk me through how your system ensures only one gets it. *Covers: atomic conditional update, optimistic locking, reservation with TTL, hot-row contention.*
  - Q: The client times out on checkout and retries. How do you avoid charging twice? *Covers: Idempotency-Key, dedup table, PSP idempotency, response replay.*
- **Event-driven**
  - Q: How do you publish an event *and* update the DB atomically? *Covers: dual-write problem, outbox + CDC (Debezium) or a poller, ordering.*
  - Q: Consumer lag is growing during a launch. How do you diagnose it? *Covers: `kafka-consumer-groups`, partitions vs. consumers, slow downstream, rebalance storms, `max.poll.interval.ms`, poison messages → DLQ.*
  - Q: Kafka vs. RabbitMQ vs. IBM MQ: pick for (a) order events, (b) email sending, (c) mainframe billing integration.
- **Data**
  - Q: Design Cassandra tables for "orders by customer, newest first" and "orders by status for ops". *Covers: query-first modeling, denormalization, avoiding ALLOW FILTERING, partition size.*
- **Testing / CI/CD**
  - Q: What belongs in unit vs. integration vs. BDD vs. E2E for checkout, and how do you keep the suite fast? *Covers: pyramid, Testcontainers, contract tests, flaky Selenium mitigation.*
  - Q: Design a pipeline from PR to prod for 20 microservices. *Covers: shared library, quality gates, artifact versioning in Nexus, blue/green or canary, rollback.*
- **Production support / tuning**
  - Q: p99 latency doubled after a deploy and CPU is fine. What do you check? *Covers: thread dumps, pool exhaustion, GC pauses, downstream latency via traces, N+1 queries.*
- **Coding (if an OA happens):** Java mediums such as LRU cache, rate limiter (token bucket), top-K with a heap, merging intervals, or a thread-safe inventory counter.

### System design prompts
- **Design att.com checkout for an iPhone launch** (100× normal traffic for 2 hours). Hit: waiting room / queue-based admission, CDN + cached catalog, inventory reservation, async order pipeline, payment idempotency, graceful degradation (disable recommendations), capacity planning, and a pre-launch load-test plan.
- **Design an order-management system for "phone + plan + port-in + trade-in"**: a long-running saga with human or external steps (credit check, carrier port), timeouts, compensation, a status API for the customer, and event sourcing for audit.
- **Migrate a monolithic order system to microservices without downtime**: strangler fig, CDC from the legacy DB, dual-run and reconciliation, feature flags.

### Behavioral (mapped to posting's values/responsibilities)
| Theme from posting | Question | Story to prepare (STAR) |
|--------------------|----------|-------------------------|
| "Provide functional and technical leadership" | Tell me about a time you set technical direction the team initially disagreed with. | A design decision you drove with an RFC or ADR; how you got buy-in; outcome |
| "Production support" | Describe the worst production incident you owned. | Detection → mitigation → root cause → what you changed (alerts, tests, runbook) |
| "Tuning, monitoring" | When did you significantly improve performance? | Before/after metrics, how you found the bottleneck |
| "Cross-functional, multi-platform" | How did you coordinate a change across teams that depended on your API? | Versioning, deprecation, communication plan |
| "Automated testing and validation" | How did you raise quality on a team that was shipping bugs? | Introduced gates, tests, or reviews; defect-rate change |
| "Agile, Scrum, Kanban" | When did you move a team between Scrum and Kanban, or fix a broken process? | Why, what changed, results |
| Mentoring (implied by "Lead") | Tell me about growing a junior engineer. | Specific coaching, their outcome |

### Questions to ask them
- Is this an open headcount I'd be competing for, and which team does it sit on?
- What does peak traffic look like (orders/sec on launch day), and what broke last time?
- Which messaging and cloud stack carries production traffic today, and what's being retired?
- How is "Lead" measured: team delivery, architecture ownership, people development?
- What does on-call and production support look like for this team?
- How is AI (agentic workflows, coding assistants) changing the commerce teams' work?

## 7. Resume & application tailoring

- **Keywords to mirror (from posting):** Java, Spring, REST, microservices architecture, high-volume / high-transaction e-commerce, asynchronous message processing, stream processing, event-driven, Kafka, RabbitMQ, MQ, Cassandra, MongoDB, AWS, Azure, OpenStack, Docker, Kubernetes, Terraform, Ansible, Chef, GitHub, Maven, Jenkins, Nexus, Sonar, JUnit, Spock, Mockito, JMock, Selenium, Cucumber, SoapUI, Postman, Groovy, HTML5, CSS3, JavaScript, Unix/Linux, CI/CD, tuning, monitoring, production support, Agile, Scrum, Kanban, technical leadership. ATS screens for PERM-style postings often match tools literally, so list every one you have genuinely used in a skills section.
- **Bullets to rewrite / emphasize:** Put transaction volume (TPS, orders/day, GMV, peak events) on every commerce or backend bullet. Name the pattern (saga, outbox, idempotency) and not just the tool. Add a leadership bullet per role (led N engineers, owned design for X). Add a quality bullet (coverage, pipeline, defect reduction) and a production bullet (MTTR, incidents, on-call improvements).
- **Cover note angle:** "I build Java/Spring commerce systems that stay correct under peak load: event-driven, idempotent, and heavily tested. I want to help AT&T's commerce platform handle launch-day traffic, and to lead the team in the engineering practices that make that routine." Link the LaunchDay repo and its benchmark numbers.

## 8. Timeline & checklist

- [ ] Ask recruiter / check att.jobs: is this an open (non-PERM) headcount? Which team?
- [ ] Confirm commute or relocation feasibility to Plano (5 days onsite, no relocation offered)
- [ ] Fill in §2 "Your level" (or add `profile.md` and re-run)
- [ ] LaunchDay M1–M2 done and pushed (week 2)
- [ ] M3–M4 with benchmark numbers in README (week 4)
- [ ] Resume tailored with measured numbers from LaunchDay
- [ ] Applied (date: …)
- [ ] Referral outreach (AT&T Plano Java/commerce engineers on LinkedIn)
- [ ] Mock interviews: technical ×2 (Java/Spring + Kafka), system design ×1 (launch-day checkout), behavioral ×1
