# Director, Full Stack Engineering (Individual Contributor) — Fidelity Investments

> Source: https://builtin.com/job/director-full-stack-engineering-individual-contributor/12355899 ([Fidelity careers 2137505](https://jobs.fidelity.com/en/jobs/2137505/director-full-stack-engineering-individual-contributor/)) · Captured: 2026-11-27 · Location: Westlake, TX (in-office; Fidelity is phasing in full-time onsite) · Level: Director, **individual contributor** (Built In: "Expert/Leader") · Comp: not listed · No immigration sponsorship · Posted 2026-11-20, listing valid through 2026-12-20

> PERM ad check: **Not PERM**. None of the PERM signals are present: the posting names the team (Engineering Enablement, WI Digital Platforms Technology) and its mission, sells the role, says "Advanced degree preferred", uses no "foreign equivalent" or "(or closely related occupation)" wording, and isn't tagged `#LI-DNI`. That is a clear contrast with the PERM-template Fidelity postings in this repo ([Principal SWE/Developer](../fidelity-principal-software-engineer-developer/guide.md), [Principal Cloud Engineer](../fidelity-principal-cloud-engineer/guide.md)).

## 1. Role snapshot

- **What the team does:** **Engineering Enablement** within **WI (Workplace Investing) Digital Platforms Technology**. WI is Fidelity's workplace-benefits business: 401(k)/403(b) recordkeeping, the NetBenefits participant experience, and plan-sponsor (employer) digital. The team "build[s] and maintain[s] self-service platforms, automated workflows, and engineering standards" for WI's digital engineering teams. Put plainly, it is **WI's internal developer platform and engineering-excellence group**. Related WI postings show the surrounding org: a Director of Frontend Engineering on the Digital Enablement team (frontend platforms, accessibility, developer tooling, monorepo), Director Engineering – Employer Digital (plan-sponsor platforms), and enterprise roles for Code Quality & Engineering Enablement, Artifact Management Platform, and Platform Engineer – Developer Tooling.
- **What this hire will actually do day to day:**
  - Set **platform engineering strategy and software engineering standards** for WI Digital: golden paths for Java/Spring Boot microservices and web apps, secure-coding standards, quality gates.
  - Build (hands-on) **self-service capabilities**: an internal developer portal, service templates, CI/CD workflows, automated quality and security gates, environments on AWS/EKS.
  - Raise **delivery predictability** with engineering metrics (DORA/flow), trunk-based development, feature flags, and progressive delivery.
  - Embed **DevSecOps and supply-chain security** (SBOMs, signing, dependency/vulnerability management) and **SRE practices** (SLOs, observability, resiliency).
  - Lead through influence. Drive consensus across engineering leaders, unblock hard technical problems, mentor senior engineers.
- **What they're really hiring for:** (1) **A hands-on platform engineering leader who improves developer experience and delivery outcomes at org scale**, someone who has built an IDP or golden paths that teams actually adopted. (2) **Secure, standards-driven delivery for a regulated retirement business**: DevSecOps, supply chain, quality gates, SRE.
- **Red flags / open questions:**
  - "Director (IC)" is ambiguous. Ask about scope, the IC peer group (distinguished/fellow track?), whether there are any direct reports, and who owns the platform team's roadmap.
  - "Full Stack" title vs. a platform/enablement job. Ask how much the role is hands-on code versus strategy and standards.
  - Find out what exists already: Backstage or another portal, Jenkins vs. GitHub Actions, feature-flag vendor, Sonar/Snyk/Checkmarx. Public sources don't confirm Fidelity's portal choice.
  - Ask how success is measured (DORA? adoption? developer-satisfaction surveys?) and the current baseline.
  - Ask how enablement relates to enterprise-level platform teams (artifact management, code quality, observability) versus WI-specific work.
  - In-office, with full onsite phasing in. Confirm days per week.

## 2. Requirements matrix

_No `profile.md` / `resume.md` was found, so "Your level" and "Gap" are left for you to fill in. Add a `profile.md` at the repo root and re-run to get a tailored analysis._

| # | Requirement | Type | Priority | Your level (fill in) | Gap | Proof to show |
|---|-------------|------|----------|------------|-----|---------------|
| 1 | 10+ yrs SWE with technical leadership **and** hands-on development | credential | Must | | | Resume showing org-level technical leadership while still coding |
| 2 | BS CS/Eng; advanced degree | credential | Must / Strong | | | Resume |
| 3 | **Platform engineering** expertise | system | Must (core) | | | A platform you built, with adoption and outcome metrics |
| 4 | **Software engineering standards**: defining and driving adoption | soft/system | Must (core, repeated) | | | Standards you authored + how you got adoption (automation over mandates) |
| 5 | **SRE**: SLOs, reliability, incident practices | system | Must | | | SLO program, error budgets, postmortem culture you drove |
| 6 | **Secure software development** + scalable system design | system | Must | | | Secure SDLC you implemented; a system design you led |
| 7 | Enterprise-scale web apps + APIs with **Java, Spring Boot, microservices**, modern web frameworks | hard | Must (core) | | | Spring Boot 3 services + an Angular/React UI; API design depth |
| 8 | **Developer platforms, self-service, platform tooling, internal developer portals**, enablement | system | Must (core) | | | Backstage (or similar) portal with templates and scorecards; time-to-first-deploy numbers |
| 9 | Cloud-native architecture on **AWS**: modernization, resiliency, observability, security, performance | system | Must | | | A modernization (monolith → services / on-prem → AWS) with results |
| 10 | **Docker, Kubernetes/EKS**, infrastructure automation, cloud platform services | hard | Must | | | EKS golden path with IaC; multi-env provisioning |
| 11 | **DevSecOps, CI/CD, automated testing, deployment strategies, developer workflows** | system | Must (core) | | | Reusable pipelines with security and quality gates; canary/blue-green |
| 12 | **Engineering metrics** + continuous improvement | system | Must | | | DORA/flow metrics dashboard and an improvement you drove with it |
| 13 | **Secure coding standards, web/API security** (OWASP Top 10 / API Top 10) | domain | Must | | | Secure-coding standard + automated checks (SAST/DAST) |
| 14 | **Software supply chain security** (SBOM, signing, provenance, dependency policy) | domain | Must | | | SBOM + cosign signing + admission verification; SLSA level reasoning |
| 15 | **Vulnerability management** across the SDLC | system | Must | | | Triage SLAs, auto-remediation PRs, exception process, metrics |
| 16 | **Trunk-based development, feature flags, automated quality gates** | system | Must | | | Flag-driven releases; short-lived branches; gate design |
| 17 | Developer experience + engineering-excellence framework | system | Must | | | DX survey + metrics framework (DORA/SPACE/DevEx) and actions taken |
| 18 | Set org-wide standards via collaboration; culture of accountability | soft | Must | | | RFC/ADR process you ran; a standard adopted by many teams |
| 19 | Navigate competing priorities; facilitate decisions; build consensus | soft | Must | | | A contentious technical decision you brought to resolution |
| 20 | Mentoring and developing engineering talent | soft | Must | | | Mentees promoted; communities of practice you led |
| 21 | Stay ahead of emerging tech; bring new ideas | soft | Strong | | | Tech radar / evaluations you led |
| 22* | **AI-assisted development** (Copilot/agents) as part of developer experience | domain | Strong (inferred, 2026 DX norm) | | | Rollout + measured impact; guardrails for AI-generated code |
| 23* | Fleet-wide automated migrations (framework upgrades, e.g. Spring Boot 2→3 / Java 21) | system | Strong (inferred: "modernization", standards) | | | OpenRewrite recipes applied across many repos |
| 24* | Frontend platform concerns: monorepo, design system, accessibility (WCAG) | hard | Nice (inferred from sibling Digital Enablement role) | | | Nx/Turborepo monorepo; a11y checks in CI |
| 25* | Regulated-environment controls: SOX/SEC-style change management, segregation of duties, audit evidence | domain | Strong (inferred: retirement/recordkeeping) | | | Pipelines that produce audit evidence automatically |
| 26* | Platform-as-product: roadmap, adoption, user research, internal SLAs | system | Strong (inferred) | | | Platform roadmap + adoption funnel metrics |

_Inferred (not stated) requirements are marked with *._

## 3. Company & team research

- **Product / tech context:** Workplace Investing is Fidelity's retirement and workplace-benefits business (recordkeeping for employer plans; NetBenefits for participants; plan-sponsor digital tools). WI Digital Platforms Technology is the engineering org behind those digital experiences. This posting's Engineering Enablement team serves WI's dev teams. Fidelity is hiring heavily around engineering enablement at both WI and enterprise level: Director of Frontend Engineering (Digital Enablement: frontend platforms, accessibility, developer tooling, shared services, monorepo); Director of Code Quality & Engineering Enablement (enterprise code-quality strategy); Director Engineering – Artifact Management Platform; Platform Engineer – Developer Tooling (developer platforms, internal tooling, marketplaces); and a Director of Observability Platform Engineering. **Your platform will plug into enterprise-level platforms owned by other teams** (artifacts, code quality, observability), so integration and influence matter more than building everything yourself.
- **Stack evidence:** This posting: Java, Spring Boot, microservices, modern web frameworks, AWS, Docker, Kubernetes/EKS, CI/CD, feature flags. A related "Director Full Stack Engineering (Angular, TypeScript, Java)" posting suggests **Angular** is common in WI front ends. A "Director Full Stack Engineering Leader (Java, Azure, CI/CD)" posting shows some Azure elsewhere at Fidelity. **Public sources don't confirm which developer portal Fidelity uses.** Backstage is the de facto open-source standard (CNCF), so build on it and speak to alternatives (Port, Cortex, homegrown).
- **Interview process (reported):** Director-specific reports are sparse and old. Recent senior/principal reports describe a hiring-manager round (technical + behavioral) → live coding with two principal engineers → further rounds, with about 34 days average and up to about 2 months. Topics: system design, data modeling, Java, AWS, CI/CD. For a Director IC, expect **leadership/influence behaviorals, a platform strategy discussion, system design, and likely a hands-on technical round** (the posting stresses "hands-on expertise").
- **Recent news worth mentioning:** Fidelity's phased move to full-time onsite. The cluster of enablement and platform director openings (above) signals investment in developer experience. No team-specific public talks were found.
- Sources: [Fidelity careers: this role](https://jobs.fidelity.com/en/jobs/2137505/director-full-stack-engineering-individual-contributor/) · [Director, Frontend Engineering (Digital Enablement)](https://jobs.fidelity.com/en/jobs/2133780/director-frontend-engineering/) · [Director, Engineering – Employer Digital](https://jobs.fidelity.com/en/jobs/2127806/director-engineering-employer-digital/) · [Director, Code Quality & Engineering Enablement](https://jobs.fidelity.com/en/jobs/2128061/director-code-quality-engineering-enablement/) · [Director, Engineering – Artifact Management Platform](https://jobs.fidelity.com/en/jobs/2130484/director-engineering-artifact-management-platform/) · [Platform Engineer – Developer Tooling](https://jobs.fidelity.com/job-details/21366298/platform-engineer-developer-tooling) · [Director Full Stack (Angular, TypeScript, Java)](https://themuse.com/jobs/fidelityinvestments/director-full-stack-engineering-angular-typescript-java) · [Director Full Stack Leader (Java, Azure, CI/CD)](https://jobs.fidelity.com/en/jobs/2130875/director-full-stack-engineering-leader-java-azure-cicd/) · [The New Stack: Backstage at a FinServ team](https://thenewstack.io/scaling-a-backstage-developer-portal-for-a-finserv-dev-team/) · Glassdoor Fidelity interview reviews ([1](https://www.glassdoor.com/Interview/Fidelity-Investments-Interview-E2786-RVW23857600.htm), [2](https://www.glassdoor.com/Interview/Fidelity-Investments-Interview-E2786-RVW29814049.htm))

## 4. Proposed project

### 4.1 Flagship: **Paved Road**, a secure golden-path internal developer platform for Spring Boot teams, with DORA metrics

**Pitch:** A small version of what WI Engineering Enablement builds. A **Backstage** portal offers a "Spring Boot microservice + Angular/React UI" **software template**. One click creates a repo with a standards-compliant service, a **reusable CI/CD workflow** (tests, quality gates, SAST/SCA, **SBOM + cosign signing + SLSA provenance**), **feature flags via OpenFeature**, an **Argo CD + Argo Rollouts canary** deploy to **EKS** (kind locally) that only admits signed images (**Kyverno**), and baseline OTel observability with an SLO. A **scorecard** grades every service against the standards, and a **DORA metrics service** computes lead time, deploy frequency, change-failure rate, and MTTR from GitHub and Argo events. The reference app is a WI-flavored **"401(k) contribution election" API + UI**. Headline claims: **new service to production in N minutes, 100% of unsigned or vulnerable images blocked, canary auto-rollback in X seconds, and a live DORA dashboard.**

**Requirement coverage**

| Requirement | Where the project proves it |
|-------------|-----------------------------|
| #3, #8, #26 Platform engineering, IDP, self-service, platform-as-product | Backstage: software catalog, **Scaffolder template** (`spring-boot-service`), TechDocs, scorecards (Tech Insights plugin or a custom scoring backend). `docs/platform-roadmap.md` with adoption-funnel metrics |
| #7 Java / Spring Boot / microservices / web | Reference app: `contribution-service` (Spring Boot 3, Java 21, OpenAPI-first, Spring Security OAuth2 resource server, Resilience4j) + `plan-service` + Angular (or React) UI |
| #4, #18 Standards | `standards/`: secure coding, API design (versioning, errors, pagination), logging/telemetry, branching. Each standard is **enforced by automation**: template defaults, reusable workflow steps, scorecard checks, Kyverno policies |
| #11, #16 DevSecOps CI/CD, trunk-based, flags, quality gates, deployment strategies | Reusable GitHub Actions workflow (or a Jenkins shared library; see ADR): build → unit/contract tests (Pact) → coverage + SonarQube gate → Semgrep/CodeQL SAST → OWASP Dependency-Check/Trivy SCA → image build → **Syft SBOM** → **cosign sign + SLSA provenance** → push → Argo CD sync → **Argo Rollouts canary** gated on Prometheus SLO analysis. Trunk-based with short-lived PRs; **OpenFeature + flagd** for dark launches |
| #13, #14, #15 Secure coding, API security, supply chain, vuln mgmt | OWASP ZAP API scan against the OpenAPI spec in CI. **Kyverno `verifyImages`** blocks unsigned images, root containers, and `:latest`. Renovate auto-PRs for dependencies. Vulnerability SLA policy (critical 7d / high 30d) with exceptions tracked in the catalog. Demo of a vulnerable dependency blocked at the PR |
| #9, #10 AWS cloud-native, EKS, IaC, resiliency, observability, perf | Terraform/OpenTofu for EKS + ECR + RDS (or DynamoDB); kind for local. OTel Java agent auto-injected by the template → Prometheus/Grafana (or Datadog); default SLO + burn-rate alert; PDB/HPA/probes in the Helm chart; a Gatling perf test as an optional gate |
| #5 SRE | Template ships an SLO definition (OpenSLO/Sloth), a runbook skeleton, and an on-call metadata field in `catalog-info.yaml`. Canary analysis uses the SLO |
| #12, #17 Engineering metrics, DX | `dora-metrics` service (Spring Boot or Go) ingests GitHub webhooks + Argo CD notifications → lead time, deploy frequency, CFR, MTTR per service/team → Grafana + a Backstage plugin card. A 10-question DX pulse survey (DevEx framework) with results feeding the roadmap |
| #23 Fleet-wide migration | `migrations/`: OpenRewrite recipe (e.g., Spring Boot 3.x minor upgrade + a secure-coding fix) run across all catalog repos, opening PRs automatically. Measures % auto-merged |
| #22 AI-assisted dev | Template includes AI-assistant guardrails: an `AGENTS.md`/Copilot instructions file encoding the standards, plus a CI check that flags secrets and license issues in AI-suggested code (ADR on policy) |
| #1, #2, #6, #19, #20, #21 | Covered elsewhere: resume, system-design rounds, and behavioral stories. `docs/adr/` shows decision facilitation |

**Architecture**

```
 developer ──▶ Backstage portal ───────────────────────────────────────────────────────────┐
               ├─ Software Catalog (catalog-info.yaml from every repo)                    │
               ├─ Scaffolder: "Spring Boot service + UI" template ──creates──▶ GitHub repo │
               ├─ TechDocs (standards, runbooks)                                          │
               ├─ Scorecards (standards compliance per service)                           │
               └─ DORA card (from dora-metrics)                                           │
                                                                                          │
 GitHub repo ── PR (trunk-based) ──▶ reusable workflow:                                   │
   build · unit/contract tests · coverage+Sonar gate · Semgrep/CodeQL · Trivy/DepCheck     │
   · ZAP API scan · image · Syft SBOM · cosign sign + SLSA provenance ──▶ ECR / registry   │
                                                       │                                  │
                                         Argo CD (GitOps) ──▶ EKS / kind                  │
                                                       │   Kyverno: verifyImages, no root  │
                                                       ▼                                  │
                                 Argo Rollouts canary 10%→50%→100%                        │
                                   └─ analysis: Prometheus SLO (error rate, p95) ─ fail → rollback
                                                       │
   contribution-service (Spring Boot 3) · plan-service · UI   ◀── OpenFeature/flagd flags
        │ OTel Java agent ─▶ Prometheus/Tempo/Grafana (SLO + burn-rate alerts)
                                                       │
 GitHub webhooks + Argo notifications ─▶ dora-metrics ─▶ Postgres ─▶ Grafana + Backstage card
 Renovate + OpenRewrite bot ─▶ fleet-wide PRs (upgrades, secure-coding fixes)
 Terraform/OpenTofu: VPC · EKS · ECR · RDS · IAM (IRSA)
```

**Tech choices**

| Choice | Why (tied to posting) |
|--------|----------------------|
| Backstage (CNCF) | "internal developer portals", "self-service engineering capabilities"; the de facto open-source IDP |
| Spring Boot 3 / Java 21 reference service; Angular or React UI | "Java, Spring Boot, microservices architecture, and modern web application frameworks" (Angular appears in related WI postings) |
| Reusable GitHub Actions workflow (+ ADR comparing a Jenkins shared library) | "CI/CD pipelines … developer workflows"; Fidelity uses both GitHub and Jenkins |
| SonarQube, Semgrep/CodeQL, Trivy/Dependency-Check, ZAP | "automated quality gates", "secure coding standards", "web/API application security", "vulnerability management" |
| Syft + cosign + SLSA provenance + Kyverno | "software supply chain security" |
| OpenFeature + flagd | "feature flags/toggles" with vendor neutrality (swap in LaunchDarkly etc.) |
| Argo CD + Argo Rollouts | "deployment strategies", "resiliency" |
| OTel + Prometheus/Grafana, OpenSLO/Sloth | "observability", "site reliability engineering" |
| Terraform/OpenTofu + EKS | "Kubernetes/EKS, infrastructure automation", AWS |
| DORA metrics service + DevEx survey | "engineering metrics", "delivery predictability", "developer experience" |
| OpenRewrite + Renovate | "application modernization", standards at scale |

**Repo structure**

```
paved-road/
├── portal/                     # Backstage app: catalog config, plugins (scorecards, DORA card)
├── templates/
│   └── spring-boot-service/    # Scaffolder template: skeleton, Helm chart, catalog-info, SLO, AGENTS.md
├── reference-apps/
│   ├── contribution-service/   # Spring Boot 3 (401k contribution elections)
│   ├── plan-service/
│   └── participant-ui/         # Angular or React
├── ci/
│   └── .github/workflows/      # reusable secure pipeline (+ jenkins/ shared-library variant)
├── policy/                     # Kyverno policies + tests
├── gitops/                     # Argo CD apps, Rollouts, analysis templates
├── dora-metrics/               # ingest webhooks → metrics API
├── migrations/                 # OpenRewrite recipes + fleet runner
├── infra/                      # Terraform/OpenTofu for EKS etc.; kind config for local
├── standards/                  # secure coding, API, telemetry, branching (rendered via TechDocs)
└── docs/                       # ADRs, platform roadmap, DX survey + results, demo script
```

**Milestones**

| # | Milestone | Deliverable | Est. |
|---|-----------|-------------|------|
| M1 | Reference service + secure pipeline | `contribution-service` (Spring Boot 3, OpenAPI, tests); reusable workflow with tests, Sonar gate, SAST, SCA, SBOM, cosign signing | 4 evenings |
| M2 | Portal + golden-path template | Backstage with catalog + Scaffolder template generating a working repo with pipeline, Helm chart, catalog-info; TechDocs standards | 4 evenings |
| M3 | Deploy + policy + flags | kind cluster; Argo CD + Rollouts canary with Prometheus SLO analysis; Kyverno verifyImages; OpenFeature flags; OTel baseline | 4 evenings |
| M4 | Metrics + scorecards | dora-metrics service + Grafana/Backstage card; scorecard checks per service; measure time-to-first-deploy for a fresh service | 3 evenings |
| S1 | Fleet migration | OpenRewrite recipe run across 5+ generated repos with auto-PRs; % merged with green builds | stretch |
| S2 | AWS | Terraform for EKS/ECR/RDS; the same template deploys to EKS; IRSA | stretch |
| S3 | DX loop | DX pulse survey (DevEx framework) on a few peers; publish findings and the resulting roadmap change | stretch |

**Metrics to publish:**
- Time from "Create" in Backstage to first production (canary-complete) deploy: target < 15 min
- Pipeline duration p50/p95; % of time in each stage; cache effectiveness
- Security gates: vulnerable dependency / unsigned image / root container blocked (100% in tests); SBOM coverage
- Canary: time to detect and auto-roll back a bad release; error budget consumed
- DORA metrics for the reference services over a simulated 2-week trunk-based period
- Scorecard compliance across generated services; OpenRewrite auto-merge rate

**Design decisions to be ready to defend**
1. **Golden path, not golden cage.** Templates and reusable workflows are the default, with escape hatches allowed under scorecard visibility. Standards are enforced by automation (policy, gates), not review boards. Discuss how you handle teams with legitimate exceptions.
2. **Reusable centralized workflows vs. copy-in pipelines.** Central versioned workflows give fast fleet-wide security updates but risk blast radius and coupling. Discuss versioning (pinned major tags), canarying pipeline changes, and ownership.
3. **Where to enforce supply-chain controls.** CI (fast feedback) vs. admission (Kyverno, the last line) vs. registry policy. Explain why you do all three, and the SLSA level you'd target first in a regulated firm.
4. **Measuring developer productivity responsibly.** DORA + DevEx survey, not individual metrics. Team-level only, used for improvement rather than performance reviews. How you avoid Goodhart's law.
5. **Feature flags + trunk-based in a regulated release process.** Flag lifecycle and cleanup, audit of flag changes, and separating deploy from release to satisfy change management.

### 4.2 Side projects

- **Fleet modernization with OpenRewrite** (weekend), covering #9 and #23: take 5–10 public Spring Boot 2.x sample repos, apply OpenRewrite's Spring Boot 3 / Java 21 migration recipes plus one custom recipe that enforces a secure-coding rule (e.g., replace unsafe deserialization or enforce parameterized queries). Report the % compiling and passing tests after automated migration, plus the manual-fix taxonomy. Deliverable: a write-up ("what we can automate vs. not"). It's a strong director-level talking point.
- **Engineering metrics teardown** (weekend), covering #12 and #17: compute DORA-style proxies (PR lead time, review latency, revert rate) from a large public GitHub repo's API data. Build a dashboard and write a one-page "what I'd do with this if it were my org" memo, covering bottlenecks, hypotheses, and experiments.

### 4.3 Presenting it

- README outline: problem (developers lose time to toil; security and standards are inconsistent) → demo GIF (Create in Backstage → prod canary) → architecture → security-gate demos → DORA/scorecard dashboards → design decisions (ADRs) → roadmap
- Demo: a 3-minute video. Scaffold a service → PR → pipeline blocks a vulnerable dependency → fix → signed image → canary → inject an error → auto-rollback → DORA card updates.
- Draft resume bullets (these should come from your real work experience; the project backs them up):
  - Built a self-service golden path (Backstage templates, reusable CI/CD, Argo CD canaries on EKS) that cut new-service time-to-production from **[X days] to [Y minutes]** and was adopted by **[N] teams**.
  - Embedded supply-chain security (SBOM, cosign signing, SLSA provenance, admission policy) and automated vulnerability remediation across **[N] repos**, reducing critical-vulnerability MTTR by **[Z]%**.
  - Introduced DORA and developer-experience metrics with trunk-based development and feature flags, improving deploy frequency **[A]x** and cutting change-failure rate to **[B]%**.

## 5. Study plan

Evenings and weekends alongside full-time work, about 4 weeks. At director level, the gap is usually less about tools and more about **articulating a platform strategy with outcomes**. Weight prep accordingly.

| Week | Focus (gap) | Resources | Output / checkpoint |
|------|-------------|-----------|---------------------|
| 1 | Platform engineering strategy + IDPs (#3, #8, #26) | *Team Topologies* (Skelton & Pais), platform team and thinnest viable platform; CNCF Platforms White Paper + Platform Engineering Maturity Model; Backstage docs (catalog, Scaffolder, TechDocs); *Platform Engineering* (Fournier & Nowland, O'Reilly) | M1 + a one-page platform strategy for "WI Digital" |
| 2 | Supply chain + secure SDLC (#13–15) | SLSA spec (slsa.dev); Sigstore/cosign docs; NIST SSDF (SP 800-218); OWASP Top 10 + OWASP API Security Top 10; OpenSSF Scorecard; Kyverno docs (verifyImages) | M2 + a secure-coding standard draft |
| 3 | Delivery practices + SRE (#5, #11, #16) | trunkbaseddevelopment.com; OpenFeature docs; Argo Rollouts docs (analysis); Google SRE Book (SLOs, error budgets) + SRE Workbook; *Continuous Delivery* (Humble & Farley) refresher | M3 |
| 4 | Metrics + DX (#12, #17) + modernization (#9, #23) | *Accelerate* (Forsgren, Humble, Kim); the annual DORA State of DevOps report; "DevEx: What Actually Drives Productivity" (Noda, Storey, Forsgren, Greiler, ACM Queue 2023); SPACE framework paper; OpenRewrite docs; Spring Boot 3 migration guide | M4 + side project 1 |
| — | Influence and leadership as an IC (#18–20) | *Staff Engineer* (Will Larson); *The Staff Engineer's Path* (Tanya Reilly); write 2 ADRs + an RFC template for the project | Behavioral story bank (STAR) |

## 6. Interview prep

### Likely rounds
Recruiter screen → hiring manager (likely a senior director/VP in WI Digital Platforms Technology): strategy + behavioral → technical deep dive / system design (platform or Java microservices) → hands-on technical round (code review, coding, or architecture whiteboard with principal engineers) → peer-leader panel (consensus, influence) → final with a senior leader.

### Technical questions (derived from responsibilities)
- **Platform strategy / IDP**
  - Q: You join and find 40 teams with 40 different pipelines. What do you do in your first 90 days?
  - What a strong answer covers: listen first (DX survey, interviews, pipeline inventory); baseline metrics; pick the highest-pain, highest-leverage golden path; build with 2–3 design-partner teams; make it the easiest path; measure adoption and outcomes; deprecation plan; avoid big-bang mandates.
  - Q: Backstage: build vs. buy (Port, Cortex, Roadie)? What goes in the portal first?
  - What a strong answer covers: total cost of ownership (Backstage needs a dedicated team, TypeScript plugin maintenance); catalog-first vs. template-first; integration with existing enterprise platforms; adoption metrics.
- **Standards**
  - Q: How do you set engineering standards across teams you don't manage, and make them stick?
  - What a strong answer covers: RFC process with representation; "paved road" defaults; enforcement via automation and scorecards; exceptions with expiry; communities of practice; measuring compliance and outcomes.
- **Supply chain / DevSecOps**
  - Q: Design supply-chain controls for a Java/Spring Boot fleet. What's your SLSA target and why?
  - What a strong answer covers: dependency hygiene (Renovate, allow-lists, internal artifact proxy); SBOM generation and storage; signing + provenance from hardened build runners; admission verification; vulnerability SLAs + exceptions; incident playbook (e.g., a Log4Shell-style event: SBOM query → blast radius in minutes).
  - Q: A critical CVE drops in a transitive dependency used by 300 services. Walk me through the next 48 hours.
  - What a strong answer covers: SBOM search; prioritize by exposure (internet-facing, data sensitivity); WAF or feature-flag mitigation; automated PRs via Renovate/OpenRewrite; pipeline fast lane; tracking dashboard; communication; retrospective and process changes.
- **Delivery practices**
  - Q: How do you move a regulated org to trunk-based development and continuous delivery without breaking change-management requirements?
  - What a strong answer covers: feature flags to separate deploy from release; automated evidence (tests, approvals, scans) attached to each deploy as audit trail; small batches; progressive delivery; flag governance; partnering with risk/compliance early.
- **Java / microservices / AWS**
  - Q: Review this Spring Boot service design (likely handed to you). What would you change for resiliency and security?
  - What a strong answer covers: timeouts/retries/circuit breakers (Resilience4j); idempotency; input validation; authN/Z with OAuth2 resource server; secrets management; observability; graceful shutdown; connection pools; API versioning.
- **Metrics / DX**
  - Q: Leadership asks you to prove the platform team is worth its cost. How?
  - What a strong answer covers: DORA deltas for adopting teams vs. a baseline; developer hours saved (toil removed × teams); security outcomes (vulnerability MTTR); DX survey trends; adoption funnel; avoid vanity metrics; tie to business outcomes (faster participant-facing features).
- **Hands-on warm-ups:** Java/Spring code review (find concurrency, security, and resiliency issues); write a small Spring Boot endpoint with tests; a CI YAML debugging exercise; a SQL/data-model question (e.g., contribution elections with effective dating).

### System design prompts
- **"Design an internal developer platform for WI Digital's ~N hundred engineers building Java microservices and Angular apps on AWS/EKS."** Key points: personas; golden paths; portal + catalog; reusable pipelines; environments-as-a-service; secrets; observability defaults; security gates; scorecards; metrics; platform team topology; roadmap and adoption; integration with enterprise platforms (artifacts, observability, code quality).
- **"Design the participant 401(k) contribution-change flow end to end."** Key points: API design; effective-dated elections; idempotency; validation against plan rules; payroll-integration batch cutoffs; audit trail; resiliency; feature-flagged rollout; SLOs during peak enrollment periods. This shows the full-stack depth in the WI domain.

### Behavioral (mapped to posting's values/responsibilities)
| Theme from posting | Question | Story to prepare (STAR) |
|--------------------|----------|-------------------------|
| Lead through influence | Drove a major change across teams with no authority over them. | Coalition, pilot, data, adoption |
| Build consensus / facilitate decisions | Resolved a contentious architecture debate. | Options framing, decision record, outcome |
| Competing priorities | Said no (or "not yet") to a senior stakeholder. | Tradeoff framing, alternative offered |
| Delivery predictability | Improved a team's or org's predictability. | Metrics before/after, practices changed |
| Hands-on technical leader | A hard technical problem you personally solved recently. | Deep technical detail, impact |
| Accountability / ownership culture | Handled a production incident caused by a platform change. | Ownership, blameless review, systemic fix |
| Mentoring | Grew a senior engineer to staff/principal. | What you did, their outcome |
| Continuous learning / innovation | Brought in a new technology that stuck (or one you killed). | Evaluation and rollout |

### Questions to ask them
- What does success look like for this role at 6 and 12 months, and how is it measured today?
- What does WI Digital's platform look like now (portal, pipelines, flags, security tooling), and where's the most friction?
- How does Engineering Enablement split ownership with enterprise platform teams (artifacts, code quality, observability)?
- What's the IC director's scope? Any direct reports, and who sets the enablement roadmap?
- How are standards decided and enforced today?
- What's the appetite for AI-assisted development, and what are the guardrails?

## 7. Resume & application tailoring

- **Keywords to mirror (from posting):** platform engineering, engineering enablement, developer experience, delivery predictability, continuous improvement, software engineering standards, site reliability engineering (SRE), secure software development, scalable system design, Java, Spring Boot, microservices, modern web application frameworks, enterprise-scale web applications and APIs, developer platforms, self-service, platform tooling, internal developer portals, cloud-native, AWS, application modernization, resiliency, observability, performance optimization, Docker, Kubernetes, EKS, infrastructure automation, DevSecOps, CI/CD, automated testing, deployment strategies, developer workflows, engineering metrics, secure coding standards, web/API security, software supply chain security, vulnerability management, trunk-based development, feature flags, automated quality gates, engineering excellence, lead through influence, consensus, mentoring.
- **Bullets to rewrite / emphasize:** Lead with **org-scale outcomes** (teams adopting, DORA deltas, time-to-production, vulnerability MTTR) rather than tasks. Show influence without authority (standards adopted across N teams). Keep one or two **hands-on technical** bullets so "IC" is credible. Make security and supply chain explicit.
- **Cover note angle:** "I build paved roads that developers choose: golden paths, self-service pipelines, and standards enforced by automation rather than review boards. I measure success in delivery and security outcomes. Paved Road (link) is a small version: a Backstage golden path for Spring Boot on EKS with supply-chain security, canary releases, and DORA metrics built in."

## 8. Timeline & checklist

- [ ] Add `profile.md` and fill in "Your level / Gap" in §2
- [ ] Apply early (listing valid through 2026-12-20); also review the related WI Digital Enablement / Frontend Engineering director roles
- [ ] Write a one-page "first 90 days: WI Digital platform strategy" (doubles as interview prep)
- [ ] Project M1–M2: secure pipeline + Backstage golden path (weeks 1–2)
- [ ] M3–M4: canary + policy + flags + DORA/scorecards; README + demo video (weeks 3–4)
- [ ] Side project: OpenRewrite fleet modernization write-up
- [ ] Resume tailored: outcome metrics, influence, hands-on bullets
- [ ] Referral outreach (WI Digital Platforms Technology, Engineering Enablement)
- [ ] Mock interviews: platform strategy ×1, system design ×1 (IDP), Java code review / hands-on ×1, behavioral/influence ×2
