# Principal Cloud Engineer — Fidelity Investments

> Source: https://builtin.com/job/principal-cloud-engineer/12064178 · Captured: 2026-11-27 · Location: Westlake, TX (in-office; Fidelity is phasing in full-time onsite) · Level: Principal (Built In: "Senior level") · Comp: not listed · No immigration sponsorship · Posted 2026-11-04, listing valid through 2026-12-04

> ⚠️ PERM ad check: **Likely PERM**. Matched signals:
> 1. "(or foreign education equivalent)" and "five (5) years of experience as a Principal Cloud Engineer **(or closely related occupation)**": the job-offered-or-related-occupation formula.
> 2. **Bachelor's + 5 yrs / Master's + 3 yrs** alternative requirements.
> 3. A "Candidate must also possess: Demonstrated Expertise…" block with an **exhaustive, incumbent-specific tool list** (CloudBees Jenkins, Artifactory, HashiCorp Vault, OpenTofu, Sonar, Datadog, Splunk, PrivateLink, ALB/NLB…), and no preferred section, team name, or selling of the role.
> 4. **About 20 near-identical "Principal Cloud Engineer" postings** on the same template with different tool lists, several of them at Westlake ([2137729](https://jobs.fidelity.com/en/jobs/2137729/principal-cloud-engineer/), [2137728](https://jobs.fidelity.com/en/jobs/2137728/principal-cloud-engineer/), [2134230](https://jobs.fidelity.com/en/jobs/2134230/principal-cloud-engineer/), [The Muse](https://themuse.com/jobs/fidelityinvestments/principal-cloud-engineer-7765fd), [Built In Austin](https://www.builtinaustin.com/job/principal-cloud-engineer/9874905)).
> 5. `#LI-DNI` and `#PE1M2` tags, and no salary. This is the **same template** as the [Principal Software Engineer/Developer guide](../fidelity-principal-software-engineer-developer/guide.md) in this repo.
>
> **Confirm with the recruiter that this is an open headcount before investing heavily**, or target a non-PERM Fidelity role. The [Senior Full Stack Engineer (Authorization)](../fidelity-senior-full-stack-engineer-authorization/guide.md) guide covers a non-PERM role on the same campus that overlaps on EKS, OTel, Datadog, and Splunk. Fidelity's [Director, Observability Platform Engineering](https://jobs.fidelity.com/en/jobs/2125288/director-observability-platform-engineering-technical-lead/) posting suggests an observability org whose other openings may be real.

## 1. Role snapshot

- **What the team does:** The position description says it outright: **"Coordinates and operates Open Telemetry platform to provide reliable and secure access to logs, metrics, and traces across the hybrid cloud environment (AWS and Rancher)"**, plus Datadog dashboards and monitors. This is an **observability platform team**. It runs the OTel collection layer for workloads on AWS (EKS, Lambda, EC2) and on-prem Rancher-managed Kubernetes, and exports to Datadog and Splunk. It also owns the CI/CD, IaC, and onboarding path that app teams use to migrate onto AWS/K8s. Fidelity engineers have spoken publicly about OTel-based observability (vendor-neutral collection, with Grafana/OpenSearch in one stack). A vendor case study lists Datadog, Splunk, AppDynamics, and Dynatrace in Fidelity's estate.
- **What this hire will actually do day to day:**
  - Operate and evolve the **OpenTelemetry Collector fleet** (agents + gateways) across AWS accounts and Rancher clusters: pipelines, processors, sampling, routing to Datadog/Splunk, reliability, security.
  - Build Python/Go services and automation. Ship them through **GitHub → CloudBees Jenkins → Sonar → Artifactory**, with secrets in **Vault** and infrastructure in **OpenTofu/Terraform**.
  - Onboard and migrate application teams to AWS and Kubernetes: operational-readiness reviews, standard production practices, dashboards.
  - Handle multi-account AWS networking for telemetry and apps (ALB/NLB, **PrivateLink**), data stores (DynamoDB, S3), and **DR exercises**.
  - Act as a principal: architecture, test and QA readiness, project plans, risk management, business liaison, mentoring.
- **What they're really hiring for:** (1) **Running OpenTelemetry as a platform** across hybrid, multi-account infrastructure into Datadog and Splunk. (2) **Regulated-enterprise delivery automation**: Jenkins + Sonar + Artifactory + Vault + OpenTofu golden paths and operational readiness for teams migrating to AWS/K8s.
- **Red flags / open questions:**
  - **Likely PERM.** Settle this first.
  - The principal responsibilities are the shared Fidelity boilerplate (budgets, schedules). Ask how much of the job is hands-on platform engineering versus project coordination.
  - Ask about scale: how many clusters, accounts, and services, and what telemetry volume.
  - Ask about the split between OTel and vendor agents (Datadog Agent vs. OTel Collector), and whether there is a cost-reduction mandate.
  - Onsite expectations are evolving. Confirm days per week.

## 2. Requirements matrix

_No `profile.md` / `resume.md` was found, so "Your level" and "Gap" are left for you to fill in. Add a `profile.md` at the repo root and re-run to get a tailored analysis._

_PERM note: PERM tool lists are exhaustive by design. They mirror the incumbent's résumé. Go deep on the **core** items (OpenTelemetry, EKS/Kubernetes, CI/CD + IaC, Datadog/Splunk, AWS networking). Working familiarity is enough for vendor specifics (CloudBees flavor of Jenkins, Sonar, Artifactory)._

| # | Requirement | Type | Priority | Your level (fill in) | Gap | Proof to show |
|---|-------------|------|----------|------------|-----|---------------|
| 1 | BS + 5 yrs / MS + 3 yrs at principal level: continuous automation for AWS workloads (CI/CD, EKS, Vault, Artifactory, GitHub) | credential | Must | | | Resume: AWS automation platforms you owned |
| 2 | **Operate an OpenTelemetry platform** (logs, metrics, traces) across **hybrid AWS + Rancher** | system | Must (core) | | | Collector agent/gateway deployment across ≥2 clusters with pipelines, sampling, HA |
| 3 | Instrument, generate, collect, export telemetry to analyze performance and behavior | hard | Must (core) | | | OTel SDK instrumentation in Go and Python; semantic conventions; trace-to-log correlation |
| 4 | **Datadog** dashboards and monitors | hard | Must (repeated) | | | Dashboards and monitors as code (Terraform Datadog provider), SLOs |
| 5 | **Splunk** observability | hard | Must | | | HEC ingestion from OTel; SPL searches; a dashboard |
| 6 | Multi-account AWS observability | system | Must | | | Telemetry from workload accounts to a central observability account |
| 7 | App migration and onboarding strategy to AWS and Kubernetes with architecture teams | system | Must | | | An onboarding golden path (template + checklist) and a migration story |
| 8 | **Operational readiness assessments**; standard production practices in regulated enterprises | system | Must | | | ORR checklist with automated checks (probes, alerts, runbooks, DR, scans) |
| 9 | GitHub + **CloudBees Jenkins** + **Artifactory** + **HashiCorp Vault** + **OpenTofu** | hard | Must (core, repeated) | | | Jenkinsfile pipeline publishing to Artifactory, secrets from Vault, infra via OpenTofu |
| 10 | Applications in **Python and Go** | hard | Must | | | A Go service + Python tooling, tested and instrumented |
| 11 | Build/release automation with **Sonar** static analysis + Artifactory | hard | Must | | | Quality gate in the pipeline; versioned, immutable artifacts |
| 12 | Shell scripting + IaC (**Terraform or OpenTofu**) for deployment and config | hard | Must | | | Modules, remote state, per-env/account composition |
| 13 | Cloud-native services on **EKS, Lambda, EC2, API Gateway** | hard | Must | | | One service on EKS behind ALB, one Lambda behind API Gateway |
| 14 | Dashboards of metrics and logs for AWS-deployed apps | hard | Must | | | Service dashboards (RED metrics + logs) in Datadog/Splunk |
| 15 | **DynamoDB** + **S3** integration | hard | Must | | | Key design, conditional writes, TTL; S3 lifecycle; telemetry archive to S3 |
| 16 | **ALB, NLB, PrivateLink** networking | hard | Must | | | NLB-backed VPC endpoint service exposing the OTel gateway to other accounts |
| 17 | **Disaster recovery** activities | system | Must | | | DR drill: RTO/RPO measured; region failover of collectors and app data |
| 18 | API deployment with integrated security and testing | system | Must | | | Pipeline: unit + contract tests, SAST, image scan, signed artifacts |
| 19 | IaaS and PaaS cloud development | hard | Must | | | Mix of EC2/EKS and managed services |
| 20 | Architecture, QA readiness, documentation, project plans, risk, liaison, mentoring | soft | Must (resp.) | | | ADRs, readiness checklists, project and risk plans, mentoring stories |
| 21* | OTel Collector internals: receivers/processors/exporters, tail sampling, memory limiter, persistent queues, OCB custom builds | hard | Must (inferred) | | | A custom collector distribution built with OCB; a load-tested config |
| 22* | Telemetry cost and cardinality management (sampling, metric cardinality, log volume) | system | Strong (inferred) | | | Volume and cost before/after sampling and filtering |
| 23* | Telemetry security: PII redaction, mTLS, least-privilege tokens, data residency | system | Must (inferred: regulated) | | | Redaction processor tests; mTLS between agents and gateways; Vault-issued tokens |
| 24* | Rancher / RKE2 / Fleet multi-cluster management | hard | Strong (inferred) | | | Same Helm chart rolled to EKS + an RKE2/k3s cluster via Fleet or Argo CD |
| 25* | SLOs and alerting strategy (burn rates), incident response | system | Strong (inferred) | | | SLO monitors with multi-window burn-rate alerts |

_Inferred (not stated) requirements are marked with *._

## 3. Company & team research

- **Product / tech context:** Fidelity runs a large hybrid estate (on-prem plus AWS, with some Azure). Westlake, TX is a major technology campus. Public Fidelity engineering talks describe **OpenTelemetry for vendor-neutral collection** (one stack using Grafana and OpenSearch for Kafka observability), and a Fidelity Principal Cloud Engineer has presented on OTel. Fidelity is hiring a **Director, Observability Platform Engineering** to lead integrations with Datadog, OpenTelemetry, and Prometheus, which confirms a central observability platform org.
- **Stack evidence:** This posting: OTel, AWS (EKS, Lambda, EC2, API Gateway, DynamoDB, S3, ALB/NLB, PrivateLink), Rancher, Datadog, Splunk, GitHub, CloudBees Jenkins, Artifactory, Vault, OpenTofu/Terraform, Sonar, Python, Go, Shell. A BigPanda case study (vendor marketing) lists AppDynamics, Datadog, Dynatrace, Splunk, and ServiceNow at Fidelity. The non-PERM Fidelity Authorization posting in this repo also names OTel, Datadog, Splunk, and OpenSearch on EKS.
- **Interview process (reported):** See the [Fidelity Authorization guide](../fidelity-senior-full-stack-engineer-authorization/guide.md) for the general Fidelity loop. If this is a PERM ad there may be no external loop. If it's real, expect a recruiter screen, a technical screen (AWS/K8s/IaC + scripting), and a panel with system design (observability/platform), troubleshooting, and behavioral rounds.
- **Recent news worth mentioning:** The phased move to full-time onsite (stated in the posting). Nothing team-specific was found.
- Sources: [Kafka observability with OTel, Confluent Current](https://current.confluent.io/post-conference-videos-26/from-blind-spots-to-full-visibility-kafka-observability-with-opentelemetry-ldn26) · [Fidelity engineer's OTel session (Sessionize)](https://sessionize.com/s/dipanjan-haldar6495/unlocking-full-visibility-supercharge-your-observa/104050) · [Director, Observability Platform Engineering](https://jobs.fidelity.com/en/jobs/2125288/director-observability-platform-engineering-technical-lead/) · [BigPanda: Fidelity case study](https://www.bigpanda.io/fidelity/) · sibling PERM postings linked in the callout above

## 4. Proposed project

### 4.1 Flagship: **Lighthouse**, a hybrid, multi-account OpenTelemetry platform with a regulated onboarding golden path

**Pitch:** A small version of what this team runs. An **OpenTelemetry Collector platform** with node-level agents and an HA gateway tier collects logs, metrics, and traces from **EKS** and a **Rancher-managed RKE2/k3s "on-prem" cluster**, plus Lambda. A workload account sends telemetry to a central observability account over **PrivateLink (NLB endpoint service)**. The gateway applies PII redaction, tail sampling, and routing, then exports to **Datadog** and **Splunk** (with an S3 archive), with persistent queues so a backend outage loses nothing. Everything is provisioned with **OpenTofu**, built and released through **GitHub → Jenkins → Sonar → Artifactory**, and uses secrets from **Vault**. App teams onboard through a template plus an automated **operational-readiness check**, and a **DR drill** fails the gateway tier over to a second region. Headline claims: **0 spans lost through a 10-minute Datadog outage, X% telemetry cost cut via tail sampling at equal error visibility, a new service onboarded in N minutes, and gateway RTO of Y minutes.**

> Cost control: the free tiers cover most of it (Datadog 14-day trial; Splunk Enterprise trial or free container locally; k3d/RKE2 locally for the "on-prem" side). Keep EKS and the PrivateLink setup in tear-down-able OpenTofu stacks and run them only for benchmarks and demo recording.

**Requirement coverage**

| Requirement | Where the project proves it |
|-------------|-----------------------------|
| #2, #21 OTel platform, hybrid, collector internals | Agent DaemonSet (filelog, kubeletstats, OTLP) + gateway Deployment (HPA, PDB, multi-AZ) on EKS. The same Helm chart runs on an RKE2/k3s cluster registered in Rancher. Processors: `memory_limiter`, `k8sattributes`, `resourcedetection`, `transform` (redaction), `tail_sampling`, `batch`. `file_storage` persistent sending queues. Custom distribution built with **OCB** |
| #3, #10 Instrument + Python/Go | Demo "brokerage quotes" app: Go service (orders API) + Python service (quote enricher) + Python Lambda, all OTel-instrumented with trace/log correlation and semantic conventions |
| #4, #14, #25 Datadog dashboards/monitors, SLOs | Datadog dashboards, monitors, and SLOs **as code** (Terraform/OpenTofu Datadog provider): RED per service, collector health (refused/dropped/queue size), multi-window burn-rate alerts |
| #5 Splunk | Gateway `splunk_hec` exporter → Splunk index; saved SPL searches (error spikes by service, trace_id lookups); one dashboard |
| #6, #16 Multi-account + PrivateLink, ALB/NLB | Two AWS accounts (Organizations). Workload VPC → **interface endpoint** → observability account **NLB-backed endpoint service** → gateway. App ingress via ALB (AWS Load Balancer Controller) |
| #13, #19 EKS, Lambda, EC2, API Gateway, IaaS/PaaS | Go service on EKS behind ALB; Python Lambda behind API Gateway (OTel Lambda layer → gateway); one EC2-hosted legacy-style service with a host collector |
| #15 DynamoDB + S3 | Orders in DynamoDB (conditional writes, TTL, PITR). Telemetry archive to S3 via `awss3` exporter with lifecycle to Glacier |
| #9, #11, #12, #18 GitHub/Jenkins/Sonar/Artifactory/Vault/OpenTofu | Jenkins (CloudBees-compatible declarative `Jenkinsfile`; Jenkins LTS in Docker locally): test → **SonarQube quality gate** → build → image scan → push to **Artifactory** (JFrog Artifactory OSS or JCR) → deploy via Helm. **Vault** issues the Datadog API key / Splunk HEC token via the Vault Agent injector or External Secrets, plus the Kubernetes auth method. OpenTofu modules per account/env with remote state |
| #7, #8 Onboarding + operational readiness | `onboarding/` cookiecutter: service template (OTel SDK preconfigured, Helm chart, Jenkinsfile, dashboards-as-code). `orr-check` CLI (Go) scores a service: probes, resource limits, PDB, SLO monitor exists, runbook link, Sonar gate passed, Vault-sourced secrets only, DR tier declared |
| #17 DR | Secondary-region gateway stack in OpenTofu; Route 53 failover (or endpoint switch); DynamoDB global table or PITR restore; S3 CRR for the archive. **Drill script** measures RTO/RPO, written up as a runbook |
| #22, #23 Cost, cardinality, security | Tail sampling (keep errors + slow + 5% baseline); drop high-cardinality attributes; PII redaction with unit-tested `transform` rules; mTLS agent → gateway; least-privilege IAM via IRSA |
| #24 Rancher | Rancher manages the k3s/RKE2 cluster; Fleet (or Argo CD) deploys the collector chart to both clusters from one Git repo |
| #20, #1 | Covered elsewhere: `docs/` (ADRs, ORR template, project plan + risk register) and resume/experience |

**Architecture**

```
 ┌──────── Workload account (AWS) ────────────┐        ┌────────── Observability account (AWS) ───────────┐
 │ API GW → Lambda (py, OTel layer) ───┐      │        │  NLB endpoint service ──▶ OTel GATEWAY (EKS)      │
 │ ALB → EKS: orders (Go) ─▶ DynamoDB  │      │ Private│   memory_limiter · k8sattributes · transform(PII)│
 │          quotes (py)               ├─OTLP─▶ Link ──▶│   tail_sampling · batch · file_storage queues    │
 │ EC2 legacy svc + host collector ───┤      │ (VPCe) │   HPA · PDB · multi-AZ                           │
 │ OTel AGENT DaemonSet (filelog,      │      │        │        │            │             │              │
 │   kubeletstats, OTLP) ──────────────┘      │        │        ▼            ▼             ▼              │
 └────────────────────────────────────────────┘        │    Datadog     Splunk HEC     S3 archive (CRR)    │
 ┌──── "On-prem": RKE2/k3s managed by Rancher ─┐        │  (dash/monitors/SLOs as code) (SPL dashboards)   │
 │ same agent Helm chart via Fleet ───OTLP/mTLS──────────▶ (via ingress / VPN in demo)                    │
 └──────────────────────────────────────────────┘        └──────── DR: secondary-region gateway + failover ─┘

 Delivery: GitHub ─▶ Jenkins (Jenkinsfile) ─▶ unit/contract tests ─▶ SonarQube gate ─▶ build + scan
           ─▶ Artifactory (images, Helm charts, OCB collector binary) ─▶ Helm deploy (Fleet / Argo CD)
 Secrets:  Vault (k8s auth) ─▶ Datadog API key · Splunk HEC token · mTLS certs (PKI engine)
 Infra:    OpenTofu modules: org/accounts · VPC · EKS · NLB+endpoint service · DynamoDB · S3 · Route 53
 Onboarding: cookiecutter template + `orr-check` CLI (operational readiness score gates prod deploy)
```

**Tech choices**

| Choice | Why (tied to posting) |
|--------|----------------------|
| OpenTelemetry Collector (contrib + custom OCB build) | "Coordinates and operates Open Telemetry platform"; "instruments, generates, collects, and exports telemetry" |
| Agent + gateway topology | The standard pattern for hybrid, multi-account fleets. Central policy (sampling, redaction, routing) lives in one tier |
| EKS + RKE2/k3s under Rancher | "hybrid cloud environment (AWS and Rancher)" |
| Datadog + Splunk exporters, Datadog via the Terraform provider | "Deploys dashboards and monitors on Datadog"; "observability using Datadog and Splunk" |
| PrivateLink (NLB endpoint service) | "AWS Private Link", "NLB", "multi account AWS environments" |
| OpenTofu (Terraform-compatible) | "Open Tofu", "IaC (Terraform or OpenTofu)" |
| Jenkins declarative pipelines + SonarQube + Artifactory | "CloudBees Jenkins, Artifactory", "sonar (static analysis)" |
| HashiCorp Vault (k8s auth, KV, PKI) | "Hashi Corp Vault" |
| Go (orders service, `orr-check`, OCB components) + Python (quotes, Lambda, tooling) | "building applications in Python, Go" |
| DynamoDB + S3 | Named explicitly |
| Fleet or Argo CD | Consistent multi-cluster rollout (Rancher-native via Fleet) |

**Repo structure**

```
lighthouse/
├── apps/
│   ├── orders-go/              # Go API on EKS, DynamoDB, OTel SDK
│   ├── quotes-py/              # Python service, OTel SDK
│   └── lambda-py/              # API Gateway + Lambda, OTel layer
├── collector/
│   ├── builder-config.yaml     # OCB custom distribution
│   ├── agent/ gateway/         # collector configs + Helm values
│   └── tests/                  # redaction/transform rule tests, load test (telemetrygen)
├── infra/tofu/
│   ├── modules/                # vpc, eks, nlb-endpoint-service, vpce, dynamodb, s3, route53
│   └── live/{workload,observability}/{primary,dr}/
├── observability-as-code/
│   ├── datadog/                # dashboards, monitors, SLOs (tofu)
│   └── splunk/                 # saved searches, dashboards
├── platform/
│   ├── vault/                  # policies, k8s auth roles, PKI setup
│   ├── jenkins/                # shared library, Jenkinsfile templates
│   └── fleet/                  # multi-cluster GitRepo bundles
├── onboarding/
│   ├── template/               # cookiecutter service skeleton
│   └── orr-check/              # Go CLI: operational readiness scoring
├── dr/                         # drill scripts + results
├── Jenkinsfile
└── docs/                       # architecture, ADRs, ORR template, runbooks, project plan + risk register
```

**Milestones**

| # | Milestone | Deliverable | Est. |
|---|-----------|-------------|------|
| M1 | Local OTel platform | k3d clusters; Go + Python apps instrumented; agent + gateway collectors; export to Jaeger/Prometheus locally **and** Datadog trial; redaction + tail sampling with tests | 4 evenings |
| M2 | Delivery chain | Jenkins + SonarQube + Artifactory + Vault in Docker Compose; Jenkinsfile: test → Sonar gate → build → push → Helm deploy; secrets only from Vault | 4 evenings |
| M3 | AWS multi-account | OpenTofu: two accounts, EKS in each, NLB endpoint service + interface endpoint (PrivateLink), DynamoDB, S3 archive, Lambda behind API Gateway; Splunk HEC export; Datadog dashboards/monitors as code | 5 evenings |
| M4 | Reliability + onboarding | Persistent-queue outage test (kill the Datadog route for 10 minutes → 0 loss); telemetrygen load test; `orr-check` CLI + onboarding template; onboard a third service and time it | 4 evenings |
| S1 | DR | Secondary-region gateway; failover drill with measured RTO/RPO; runbook | stretch |
| S2 | Rancher hybrid | RKE2/k3s registered in Rancher; Fleet deploys the same chart to both clusters; mTLS via Vault PKI | stretch |
| S3 | Cost study | Volume and estimated $ before/after tail sampling + attribute drops; cardinality report | stretch |

**Metrics to publish:**
- Collector throughput (spans/s and logs/s per vCPU) and added p99 export latency, from a telemetrygen load test
- Data loss during a 10-minute backend outage: without vs. with `file_storage` queues
- Telemetry volume and estimated cost reduction from tail sampling and filtering, with error traces retained at 100%
- Onboarding time for a new service using the template (minutes), and ORR score before/after
- DR drill: gateway RTO, DynamoDB/S3 RPO
- Pipeline: build-to-deploy time; Sonar gate failures caught

**Design decisions to be ready to defend**
1. **OTel Collector vs. vendor agents (Datadog Agent / Splunk OTel distribution).** Vendor neutrality, one pipeline feeding two backends, central redaction and sampling, versus vendor-specific features and support. Discuss running both during a migration.
2. **Agent + gateway, with tail sampling at the gateway.** Tail sampling needs all spans of a trace on one instance, so use a load-balancing exporter keyed by trace ID. Tradeoffs: an extra hop, gateway memory, and the sampling-policy design.
3. **PrivateLink vs. VPC peering / Transit Gateway** for cross-account telemetry. One-directional, no CIDR overlap issues, and per-consumer authorization, versus cost per endpoint/AZ and NLB constraints.
4. **Persistent queues + backpressure.** `file_storage` sizing, `memory_limiter` behavior, which signals you drop first under pressure (debug logs before error traces), and how you alert on collector health.
5. **Golden path + automated ORR, rather than review meetings.** Readiness as code (`orr-check` gating prod deploy) scales across many app teams in a regulated enterprise. Discuss exceptions and waivers.

### 4.2 Side projects

- **Custom OTel Collector component in Go** (weekend), covering #21 and #10: write a small processor, for example a regulated-data redaction processor driven by a YAML rule set or an attribute-cardinality limiter. Build it into a distribution with OCB, add unit tests and a benchmark, and publish the binary to Artifactory from Jenkins. Deliverable: repo + README with benchmark numbers. It's a strong signal of Go + OTel depth.
- **Splunk investigation pack** (weekend), covering #5: send a day of synthetic app and audit logs through the collector to Splunk. Write 10 SPL investigations (error-budget burn, slow endpoints by trace_id, auth failures by account) and one dashboard, then pair them with the matching Datadog monitors. Deliverable: saved searches + a short runbook.

### 4.3 Presenting it

- README outline: problem (one telemetry pipeline for hybrid, multi-account infrastructure in a regulated firm) → demo GIF → architecture → reliability & cost benchmarks → onboarding and readiness flow → DR drill results → design decisions (ADRs) → what's next
- Demo: a 3-minute video. Onboard a new service from the template → Jenkins pipeline (Sonar gate) → deployed → traces appear in Datadog and logs in Splunk → cut the Datadog route → queue fills → restore → backlog drains with 0 loss → DR failover.
- Draft resume bullets:
  - Built a hybrid, multi-account OpenTelemetry platform (agent + gateway collectors on EKS and Rancher-managed Kubernetes, PrivateLink ingress) exporting to Datadog and Splunk, with **0 data loss through [N]-minute backend outages** and **[X]% lower telemetry volume** via tail sampling.
  - Automated delivery with GitHub, Jenkins, SonarQube, Artifactory, Vault, and OpenTofu, plus an operational-readiness CLI gating production, cutting new-service onboarding to **[Y] minutes**.
  - Designed and drilled DR for the telemetry gateway and app data (DynamoDB, S3 CRR), achieving **RTO [A] min / RPO [B] min**.

## 5. Study plan

Evenings and weekends alongside full-time work, about 4 weeks. **Do the recruiter check (PERM) before week 2.**

| Week | Focus (gap) | Resources | Output / checkpoint |
|------|-------------|-----------|---------------------|
| 1 | OpenTelemetry deep dive (#2, #3, #21) | opentelemetry.io docs: Collector (architecture, deployment patterns agent/gateway, scaling, resiliency), tail sampling processor, OCB; OTel Go and Python SDK docs; *Learning OpenTelemetry* (Young & Parker, O'Reilly) | M1; collector load test |
| 2 | Delivery chain in regulated enterprise (#9, #11, #12) | Jenkins Pipeline docs (declarative, shared libraries); SonarQube quality gates docs; JFrog Artifactory docs (repos, promotion); Vault docs (Kubernetes auth, Agent injector, PKI); OpenTofu docs | M2 |
| 3 | AWS multi-account networking + services (#6, #13, #15, #16) | AWS PrivateLink guide (endpoint services); Elastic Load Balancing docs (ALB vs. NLB); EKS Best Practices Guide (networking, observability, reliability); DynamoDB Developer Guide (key design, PITR, global tables); Alex DeBrie, *The DynamoDB Book* | M3 |
| 4 | Datadog/Splunk, SLOs, DR (#4, #5, #17, #25) | Datadog docs (OTel ingestion, monitors, SLOs, Terraform provider); Splunk docs (HEC, SPL search reference); Google SRE Workbook (alerting on SLOs, burn rates); AWS Well-Architected Reliability Pillar + *Disaster Recovery of Workloads on AWS* whitepaper | M4 + S1 |
| — | Rancher + principal skills (#20, #24) | Rancher docs (cluster registration, Fleet); RKE2 docs; *Staff Engineer* (Will Larson); write ADRs + ORR template | S2; docs folder |

## 6. Interview prep

### Likely rounds
Recruiter screen (ask about headcount) → technical screen (AWS, Kubernetes, IaC, scripting) → panel: observability platform system design, a troubleshooting scenario, CI/CD and security, and behavioral/leadership with the hiring manager. Possibly a live coding exercise in Python or Go (automation, log parsing).

### Technical questions (derived from responsibilities)
- **OpenTelemetry platform**
  - Q: Design the collector topology for 50 EKS clusters, on-prem Rancher clusters, and Lambda across 200 AWS accounts.
  - What a strong answer covers: agents (DaemonSet/sidecar/Lambda layer) → regional gateways; load-balancing exporter for tail sampling; PrivateLink ingress; central config management (OpAMP, GitOps); HA, autoscaling, and backpressure; tenancy and routing per business unit; security (mTLS, auth extension).
  - Q: Traces are missing spans intermittently. Debug it.
  - What a strong answer covers: context propagation breaks (async, messaging, mixed header formats); sampling inconsistency (head vs. tail; tail sampling without trace-ID affinity); collector drops (`otelcol_processor_refused_spans`, exporter queue full, memory limiter); clock skew; SDK batch limits.
  - Q: The Datadog bill doubled. What do you do?
  - What a strong answer covers: measure by source/service/signal; custom metric cardinality; log volume and indexing vs. archive; tail sampling; dropping debug logs at the agent; retention tiers; governance (budgets per team, onboarding standards).
- **CI/CD + security in a regulated enterprise**
  - Q: Walk through a pipeline from commit to production for an API on EKS.
  - What a strong answer covers: GitHub PR checks; Jenkins shared library; unit/contract tests; Sonar gate; SCA and image scan; immutable artifacts in Artifactory with promotion; secrets from Vault (no static credentials); IaC plan/apply with approvals; progressive deploy; audit trail and segregation of duties.
  - Q: How do pods get secrets from Vault, and how do you rotate them?
  - What a strong answer covers: Kubernetes auth method, Vault Agent injector vs. CSI vs. External Secrets; dynamic secrets and leases; PKI for mTLS; rotation without restarts; break-glass.
- **AWS networking / services**
  - Q: Expose a service in account A to consumers in 30 other accounts privately.
  - What a strong answer covers: NLB + VPC endpoint service + allowed principals + acceptance; per-AZ endpoints; DNS (private DNS names); vs. Transit Gateway / peering; security groups on NLB; cost.
  - Q: ALB vs. NLB: when would you use each for EKS ingress?
  - What a strong answer covers: L7 routing, WAF, and OIDC auth vs. L4 performance, static IPs, PrivateLink, and gRPC/TCP passthrough; the AWS Load Balancer Controller; target type IP vs. instance.
  - Q: Design a DynamoDB table for orders with lookups by account and by status.
  - What a strong answer covers: PK/SK design, GSIs, hot partitions, conditional writes for idempotency, TTL, streams, PITR / global tables for DR.
- **DR / operational readiness**
  - Q: What's on your operational readiness checklist before a migrated app goes live on EKS?
  - What a strong answer covers: probes, requests/limits, PDB/HPA, multi-AZ, dashboards + SLO monitors, runbooks, on-call, log retention, DR tier with tested RTO/RPO, security scans, Vault secrets, capacity test, rollback plan.
  - Q: Run a DR drill for the telemetry platform. What do you measure?
  - What a strong answer covers: RTO/RPO per component, data loss during failover, DNS/endpoint switch time, config parity via IaC, failback, communication plan.
- **Coding warm-ups:** a Go or Python script that parses collector metrics and flags dropped data; a Shell script for an EKS context and namespace audit; JSON log parsing with aggregation; a small Go HTTP service with OTel instrumentation.

### System design prompts
- **"Design Fidelity's observability platform for hybrid AWS + Rancher, sending to Datadog and Splunk."** Key points: collection tiers; multi-account ingress (PrivateLink); routing rules (security logs → Splunk, APM → Datadog, everything → S3 archive); sampling and cost governance; PII redaction for regulated data; HA, DR, and backpressure; onboarding and self-service; collector fleet management (OpAMP/GitOps); SLOs for the platform itself.
- **"Design an onboarding and migration program to move 100 on-prem apps to EKS."** Key points: assessment and wave planning; golden-path templates; ORR gates; Vault and Artifactory integration; observability on day 1; risk register; rollback; metrics for program progress. This covers the principal responsibilities.

### Behavioral (mapped to posting's values/responsibilities)
| Theme from posting | Question | Story to prepare (STAR) |
|--------------------|----------|-------------------------|
| Operational readiness / QA readiness | A time you held a go-live because it wasn't ready. | Evidence, negotiation, outcome |
| Migration and onboarding with architecture teams | Lead a migration across teams you didn't own. | Strategy, standards, adoption |
| Risk management | A risk you identified that changed a project plan. | Detection → mitigation → result |
| DR | Tell me about a DR test or real outage you participated in. | What failed, what you fixed |
| Advise senior management | A platform or tool recommendation you made to leadership. | Options, cost, decision |
| Mentoring | Growing an engineer into owning a platform component. | Concrete coaching and outcome |

### Questions to ask them
- Is this an open headcount, and what's the team's charter: observability platform, cloud enablement, or both?
- What's the current scale (clusters, accounts, telemetry volume), and what's the biggest pain?
- How are the OTel Collector and vendor agents split today? Is there a cost-reduction mandate?
- How is collector configuration managed across the fleet (GitOps, OpAMP)?
- What does the onboarding and operational-readiness process look like, and how is it enforced?
- How often are DR drills run, and what was the last finding?

## 7. Resume & application tailoring

- **Keywords to mirror (from posting):** OpenTelemetry, logs, metrics, traces, instrumentation, telemetry, hybrid cloud, AWS, Rancher, Datadog dashboards and monitors, Splunk, multi-account AWS, EKS, Lambda, EC2, API Gateway, Kubernetes, containerized, cloud-native, APIs, CI/CD, continuous automation, GitHub, CloudBees Jenkins, Artifactory, HashiCorp Vault, OpenTofu, Terraform, IaC, Sonar static analysis, Shell scripting, Python, Go, DynamoDB, S3, ALB, NLB, AWS PrivateLink, disaster recovery, migration, onboarding, operational readiness, production best practices, regulated enterprise, IaaS, PaaS, architecture, QA readiness, risk management, mentoring.
- **Bullets to rewrite / emphasize:** Lead with observability platform ownership (scale, volume, reliability, cost). Name OTel Collector specifics. Show the delivery chain exactly as the posting lists it (GitHub/Jenkins/Sonar/Artifactory/Vault/OpenTofu). Quantify migrations and onboarding (apps moved, time saved). Include DR drill outcomes and PrivateLink/multi-account work.
- **Cover note angle:** "I run telemetry as a platform: OpenTelemetry collectors across hybrid, multi-account infrastructure, feeding Datadog and Splunk reliably and affordably, with onboarding and readiness automated so app teams migrate safely. Lighthouse (link) is a small version of that platform, with outage, cost, and DR results measured."

## 8. Timeline & checklist

- [ ] **Confirm with the recruiter that this is an open headcount** (Likely PERM), or find a non-PERM version: the Fidelity observability org (Director, Observability Platform Engineering posting), the Authorization team role in this repo, or other Westlake cloud postings without the PERM template
- [ ] Add `profile.md` and fill in "Your level / Gap" in §2
- [ ] Project M1 done and pushed (week 1)
- [ ] M2–M3: delivery chain + AWS multi-account with PrivateLink, Datadog/Splunk as code (weeks 2–3)
- [ ] M4: outage, load, and onboarding benchmarks; README + demo video (week 4)
- [ ] Side project: custom OTel Collector processor in Go
- [ ] Resume tailored with keywords + measured bullets
- [ ] Applied (date: …), before the listing's 2026-12-04 expiry
- [ ] Referral outreach (Fidelity observability / cloud platform engineers in Westlake)
- [ ] Mock interviews: technical ×2 (OTel + AWS networking/IaC), system design ×1 (observability platform), behavioral ×1 (readiness/risk/DR)
