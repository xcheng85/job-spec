# Senior Cloud Engineer — Public Storage

> Source: https://builtin.com/job/senior-cloud-engineer/12190101 ([SmartRecruiters listing](https://smartrecruiters.com/PublicStorage/744000028461706)) · Captured: 2026-11-27 · Location: Frisco, TX (new HQ), **onsite 5 days/week** with up to 3 flexible remote days/month · Level: Senior (5+ yrs, 3+ on GCP; 8 preferred) · Comp: not listed · No sponsorship (incl. no OPT/STEM OPT support) · On-call / after-hours as needed · Posted 2026-11-12, listing valid through 2026-12-12

> PERM ad check: **Not PERM**. Only one weak signal: "8 years of **progressively responsible** … experience" (listed as *preferred*, not required). Against it: a company pitch, preferred certifications, ATS distribution (SmartRecruiters/Built In), no salary, no "foreign equivalent" or "related occupation" wording, and an explicit no-sponsorship statement.

## 1. Role snapshot

- **What the team does:** Public Storage's infrastructure/cloud team, which runs the company's **GCP estate** plus the **Windows Server / Active Directory** layer that corporate IT and thousands of facilities depend on. Public Storage is the largest self-storage owner-operator (S&P 500 REIT) and is moving its HQ from Glendale, CA to **Frisco, TX**. Its "PS4.0" strategy (Feb 2026) centers on **PS Next**, a digital/data-science operating platform with more than 85% of customers using self-service tools. Related postings show a Digital Technology team building PublicStorage.com and the mobile app, and an Associate Cloud Engineer role "managing and optimizing Public Storage's GCP infrastructure." This role is the senior IC on that cloud platform.
- **What this hire will actually do day to day:**
  - Design and operate GCP foundations: Compute Engine, Cloud Storage, VPC, load balancing, **Cloud CDN** (likely in front of PublicStorage.com/app assets), and serverless (Cloud Run, Functions, Pub/Sub). Data services (BigQuery, Cloud SQL…) are at a familiarity level.
  - Run **GKE** environments and onboard development teams' apps onto them.
  - Administer **Windows Server + Active Directory** integrated with cloud (authentication, DNS, availability).
  - Monitor with **Datadog** and GCP tools. Handle incidents, capacity, and **cost** optimization.
  - Automate with IaC, **GitOps**, PowerShell, Python, Bash, **Ansible**, and CI/CD in **Bitbucket/Jenkins**.
  - Own backup, DR, and business continuity. Lead project milestones and documentation, and mentor IT teammates. Some on-call.
- **What they're really hiring for:** (1) **A hands-on GCP + GKE platform engineer** who can design, automate, and operate production infrastructure reliably and cost-effectively. (2) **Someone comfortable spanning cloud-native and traditional enterprise IT** (Windows/AD, DR, incidents). That hybrid profile is less common than pure Kubernetes engineers.
- **Red flags / open questions:**
  - **5 days onsite** in Frisco plus after-hours/on-call. Clarify the on-call rotation size and frequency.
  - **Leadership churn**: new CEO (Tom Boyle, April 2026), new chair, and a report that the Chief Digital & Transformation Officer is departing in January. Ask how technology priorities and reporting lines are shifting.
  - The HQ relocation is ongoing. Ask how much of the team is already in Frisco versus Glendale.
  - Ask how the infrastructure team splits work with Digital Technology (app teams) and security.
  - Ask the GKE scale (clusters, workloads), whether GitOps is in place (Config Sync / Argo CD / Flux), and the IaC tool (Terraform likely).
  - The GKE requirement says "minimum 5 years … GKE or comparable" while the GCP minimum is 3 years. Expect them to probe Kubernetes depth.

## 2. Requirements matrix

_No `profile.md` / `resume.md` was found, so "Your level" and "Gap" are left for you to fill in. Add a `profile.md` at the repo root and re-run to get a tailored analysis._

| # | Requirement | Type | Priority | Your level (fill in) | Gap | Proof to show |
|---|-------------|------|----------|------------|-----|---------------|
| 1 | 5+ yrs cloud infra / systems / platform engineering; **3+ yrs GCP** | credential | Must | | | Resume with GCP production ownership |
| 2 | **5+ yrs GKE** or comparable enterprise Kubernetes | hard | Must (core) | | | Clusters you ran: upgrades, networking, autoscaling, incidents |
| 3 | GCP core: **Compute Engine, Cloud Storage, VPC, Cloud Load Balancing, Cloud CDN** | hard | Must (core, repeated) | | | Terraform for a global HTTPS LB + CDN + Cloud Armor; Shared VPC design |
| 4 | GCP serverless + data: **Cloud Run, Cloud Functions, Pub/Sub, BigQuery** | hard | Must | | | An event flow (Pub/Sub → Run/Functions → BigQuery) in production or a project |
| 5 | **Windows Server + Active Directory**: design, admin, troubleshooting, integration, authentication | hard | Must (core, repeated) | | | AD DS on GCP (or Managed Microsoft AD), DNS integration, domain join automation, DC recovery |
| 6 | Cloud networking, **IAM**, encryption, security controls, compliance | system | Must | | | Least-privilege IAM, org policies, CMEK, firewall/Cloud Armor, audit logging |
| 7 | **Backup, DR, business continuity** | system | Must (repeated) | | | DR plan + drill with measured RTO/RPO across GKE, Cloud SQL, Windows VMs |
| 8 | Monitoring/logging/capacity/performance/**cost** with GCP tools + **Datadog** | system | Must (repeated) | | | Datadog dashboards/monitors as code; billing export analysis; savings delivered |
| 9 | **IaC, GitOps, PowerShell, Python, Bash, Ansible, CI/CD, Bitbucket, Jenkins** | hard | Must (core) | | | Terraform + Config Sync/Argo CD; Ansible for Windows; Bitbucket Pipelines |
| 10 | **DevSecOps**: security controls integrated into pipelines | system | Must | | | IaC scanning, image scanning, Binary Authorization, policy checks in CI |
| 11 | Complex incident resolution: evaluate causes and recovery options, escalate | system | Must (resp.) | | | Incident stories with root cause and prevention |
| 12 | Analyze ambiguous issues, compare alternatives, assess risk, recommend architecture | soft | Must | | | ADRs; a design choice with risk analysis |
| 13 | Project management: milestones, stakeholder communications, documentation, guidance to IT team | soft | Must | | | A project you led end to end; runbooks you wrote |
| 14 | Partner with dev, security, and IT teams | soft | Must | | | Onboarding app teams to GKE; security reviews |
| 15 | Google Cloud Professional certification (PCA, etc.) | credential | Strong (preferred) | | | Professional Cloud Architect (or similar) |
| 16 | Datadog certification or hands-on Datadog | credential | Strong (preferred) | | | Datadog Fundamentals cert or a Datadog-as-code repo |
| 17 | 8 yrs enterprise cloud/infra; 8 yrs Windows/AD/networking/security/automation/CI/CD/backup/DR | credential | Strong (preferred) | | | Resume breadth |
| 18 | GCP databases: **Cloud SQL, Spanner, AlloyDB, Bigtable, BigQuery** | hard | Nice (familiarity) | | | Know when to use each; Cloud SQL HA/PITR hands-on |
| 19* | Hybrid connectivity to HQ/facilities (HA VPN / Interconnect, Cloud DNS forwarding) | system | Strong (inferred: thousands of sites, AD) | | | HA VPN + DNS forwarding to AD DNS |
| 20* | Identity federation: AD ↔ Google Cloud Identity / Entra (GCDS, SAML/OIDC SSO) | system | Strong (inferred) | | | Explain the GCDS/SSO setup; workforce identity federation |
| 21* | **PCI-DSS** awareness (payment card data for rentals/autopay) | domain | Strong (inferred: "compliance requirements") | | | Segmentation, encryption, logging controls mapped to PCI |
| 22* | GKE operations: upgrades/release channels, Workload Identity, private clusters, Autopilot vs. Standard, network policy | hard | Must (inferred) | | | Upgrade runbook; private cluster with Workload Identity |
| 23* | FinOps on GCP: committed-use discounts, rightsizing (Recommender), GKE cost allocation, labels | system | Strong (inferred: "cost-effective" repeated) | | | Cost dashboard + savings plan |

_Inferred (not stated) requirements are marked with *._

## 3. Company & team research

- **Product / tech context:** Public Storage (NYSE: PSA) has thousands of facilities across the US and Europe and 170M+ net rentable sq ft. **PS4.0** (Feb 2026): Tom Boyle became CEO on April 1, 2026; Welltower CEO Shankh Mitra became Chairman; Joe Fisher became President/CFO. The strategy centers on **PS Next**, an operating platform built on advanced data science and growing use of AI (AI-informed underwriting reportedly halved deal timelines). The company also has a **Welltower data-science partnership** (March 2026) and runs an internal AI platform on **Open WebUI** across corporate functions (an Open WebUI customer case study). The HQ is moving from Glendale, CA to **Frisco, TX**. One report says the President/Chief Digital & Transformation Officer is departing in January (dates in reporting conflict, so verify).
- **Stack evidence:** This posting: GCP (Compute Engine, GCS, VPC, LB, CDN, GKE, BigQuery, Functions, Run, Pub/Sub; Cloud SQL/Spanner/AlloyDB/Bigtable), Windows Server/AD, Datadog, IaC/GitOps, PowerShell/Python/Bash/Ansible, Bitbucket, Jenkins. Related: an Associate Cloud Engineer posting (GCP infrastructure, Frisco onsite), a Senior Full-Stack Engineer (Digital Technology: PublicStorage.com + mobile app). **No public Google Cloud case study** for Public Storage was found.
- **Interview process (reported):** Small sample on Glassdoor. The most detailed engineering report (2024): HR screen → hiring manager → **take-home assignment** → live technical round → meet-the-team. Another review mentions long processes with multiple homework assignments discussed in interviews. An IT review asked about **Microsoft Entra**. Expect a hands-on GCP/Kubernetes/Windows exercise or take-home (e.g., Terraform or troubleshooting) and scenario questions on incidents and DR.
- **Recent news worth mentioning:** PS4.0 and the leadership transition; the PS Next / AI emphasis; the Frisco HQ move; the completed $600M "Property of Tomorrow" facility modernization program.
- Sources: [PS4.0 announcement (BusinessWire)](https://www.businesswire.com/news/home/20260212724470/en/Public-Storage-Announces-PS4.0-A-New-Era-of-Leadership-Growth-and-Value-Creation) · [Q4 2025 results](https://www.businesswire.com/news/home/20260212066179/en/Public-Storage-Reports-Fourth-Quarter-and-Full-Year-2025-Results) · [Q4 2025 earnings call (Motley Fool transcript)](https://www.fool.com/earnings/call-transcripts/2026/04/21/public-storage-psa-q4-2025-earnings-transcript/) · [Welltower data-science partnership](https://www.businesswire.com/news/home/20260301997662/en/public-storage-and-welltower-announce-strategic-data-science-partnership-to-advance-application-of-ai-in-real-estate-investing/) · [Open WebUI case study](https://docs.openwebui.com/enterprise/customers/public-storage.md) · [HQ move to Frisco (The Real Deal)](https://therealdeal.com/texas/2026/02/18/public-storage-shifts-hq-from-california-to-frisco-texas) · [Dallas Innovates: relocation + C-suite](https://dallasinnovates.com/public-storage-to-relocate-from-california-to-north-texas-announces-c-suite-moves/) · [Inside Self Storage: CDTO exit](https://www.insideselfstorage.com/facility-operators/self-storage-reit-public-storage-president-chief-digital-and-transformation-officer-natalia-johnson-to-exit-in-january) · [Senior Full-Stack Engineer posting](https://www.smartrecruiters.com/PublicStorage/744000102186908) · Glassdoor interview reviews ([1](https://www.glassdoor.com/Interview/Public-Storage-Interview-E626-RVW84348815.htm), [2](https://www.glassdoor.com/Interview/Public-Storage-Interview-E626-RVW96828223.htm), [3](https://www.glassdoor.com/Interview/Public-Storage-Interview-E626-RVW89512706.htm))

## 4. Proposed project

### 4.1 Flagship: **Lockbox**, a hybrid GCP landing zone with GKE, Windows/AD, Datadog, and tested DR for a multi-site storage operator

**Pitch:** A small version of Public Storage's cloud estate, built entirely as code. A **Terraform GCP landing zone** (folders/projects, Shared VPC, org policies, CMEK) hosts:
- a **customer-facing "unit availability & reservation" app**: global HTTPS LB + **Cloud CDN** + Cloud Armor → Cloud Run API and a **GKE** service, **Pub/Sub** rental events → Cloud Functions → **BigQuery** occupancy analytics, and Cloud SQL
- a **Windows Server Active Directory** domain on Compute Engine (2 DCs across zones), integrated through Cloud DNS forwarding and joined to a "facility HQ" network over **HA VPN**

Config is managed by **Ansible/PowerShell** and **GitOps** (Config Sync or Argo CD), shipped through **Bitbucket Pipelines** with DevSecOps gates, monitored in **Datadog** (dashboards/monitors as code), and cost-tracked via a billing export. A **DR drill** fails the app over to a second region and restores a domain controller and Cloud SQL, with measured RTO/RPO. Headline claims: **full environment from zero in N minutes, DR RTO X min / RPO Y min, monthly cost $Z with W% savings from rightsizing/Autopilot, 100% of policy-violating changes blocked in CI.**

> Cost control: use the GCP free trial credits; keep each layer a separate Terraform stack and `destroy` after demos. Datadog has a 14-day trial; Bitbucket Pipelines' free tier is enough.

**Requirement coverage**

| Requirement | Where the project proves it |
|-------------|-----------------------------|
| #3, #6, #23 GCP core, networking, IAM, encryption, cost | Terraform: org/folder/project hierarchy (or project-level if no org), Shared VPC (host + service projects), Cloud NAT, Private Google Access, firewall policies, **global external HTTPS LB + Cloud CDN + Cloud Armor** (serverless NEG to Cloud Run + GKE NEG), Cloud KMS CMEK for GCS/Cloud SQL, org policy constraints (no external IPs, uniform bucket access), labels for cost allocation, billing export to BigQuery |
| #2, #22 GKE | Private GKE cluster (Standard *and* Autopilot variant to compare) with Workload Identity, release channel, NetworkPolicy, HPA/VPA, node auto-provisioning, Backup for GKE. A sample `reservations` service plus onboarding docs for "dev teams" |
| #4 Cloud Run, Functions, Pub/Sub, BigQuery | Cloud Run `availability-api`; Pub/Sub `rental-events`; Cloud Function (2nd gen) writes to BigQuery; scheduled query for occupancy by facility; Looker Studio chart |
| #18 GCP databases | Cloud SQL Postgres (HA + PITR + cross-region read replica). ADR comparing Cloud SQL vs. AlloyDB vs. Spanner vs. Bigtable for the reservation workload |
| #5, #19, #20 Windows Server + AD, hybrid | Two Windows Server 2022 DCs (zones a/b) built by **Ansible (winrm) + PowerShell DSC**: AD DS forest, DNS, sites/subnets, GPO baseline, LDAPS. Member server domain-joined automatically. Cloud DNS **forwarding zone** to AD DNS. **HA VPN** to a simulated "facility HQ" VPC (or local strongSwan). Optional comparison with Managed Microsoft AD; doc on GCDS/SSO federation |
| #8, #16 Datadog + GCP monitoring, capacity, cost | Datadog GCP integration + Agent on GKE (Helm) and Windows VMs. **Dashboards, monitors, and SLOs as code** (Terraform Datadog provider): LB latency/5xx, GKE node pressure, AD replication health (Windows event logs), Cloud SQL replica lag. Cloud Monitoring uptime checks. Cost dashboard from billing export + Recommender findings |
| #9 IaC, GitOps, scripting, CI/CD, Bitbucket/Jenkins | Terraform modules + remote state in GCS. **Config Sync** (or Argo CD) for GKE manifests. **Bitbucket Pipelines** (plan on PR, apply on merge with manual approval), with a Jenkinsfile equivalent. Python (ops tooling), Bash, PowerShell, Ansible |
| #10 DevSecOps | Checkov/tfsec + conftest (OPA) policies on Terraform plans; Artifact Registry vulnerability scanning; **Binary Authorization** requiring attested images on GKE; Secret Manager; least-privilege service accounts via Workload Identity Federation for the CI runner (no keys) |
| #7 Backup, DR, BC | Backup for GKE plans; Cloud SQL PITR + cross-region replica promotion; snapshot schedules for Windows DCs; **AD authoritative/non-authoritative restore runbook**; Cloud Run multi-region behind the global LB. `dr/drill.sh` measures RTO/RPO, written up in `docs/dr-report.md` |
| #11, #12 Incidents, analysis | `gameday/` scenarios (see side project 2) with postmortems; ADRs (Autopilot vs. Standard, Managed AD vs. self-managed, Config Sync vs. Argo CD) |
| #13, #14 PM, docs, guidance | `docs/`: project plan with milestones, runbooks, onboarding guide for app teams, architecture diagrams |
| #21 PCI awareness | `docs/pci-mapping.md`: segmentation (dedicated project/VPC for the payment-adjacent service), encryption, logging/retention, access reviews |
| #1, #15, #17 | Covered elsewhere: resume; certification in the study plan |

**Architecture**

```
                         Internet ──▶ Cloud Armor ──▶ Global HTTPS LB + Cloud CDN
                                                   │                 │
                                    serverless NEG │                 │ GKE NEG
                                                   ▼                 ▼
 ┌──────────────── Shared VPC (host project) ─── service projects: app · data · identity ───────────────┐
 │  Cloud Run: availability-api (2 regions)     GKE private cluster: reservations svc                   │
 │        │                                        (Workload Identity · NetworkPolicy · Binary Auth)     │
 │        └──▶ Cloud SQL Postgres (HA, PITR, cross-region replica)                                      │
 │  Pub/Sub rental-events ──▶ Cloud Function ──▶ BigQuery (occupancy analytics) ──▶ Looker Studio       │
 │                                                                                                       │
 │  identity subnet: DC01 (zone a) · DC02 (zone b)  Windows Server 2022 AD DS + DNS  ◀── member server   │
 │  Cloud DNS forwarding zone corp.lockbox.local ──▶ AD DNS                                             │
 │  Cloud NAT · Private Google Access · firewall policies · CMEK (Cloud KMS)                             │
 └───────────────────────────────┬───────────────────────────────────────────────────────────────────────┘
                                 │ HA VPN (BGP / Cloud Router)
                       "Facility HQ" network (simulated on-prem): users, AD clients

 Delivery: Bitbucket Pipelines (Jenkinsfile alt): tf fmt/validate → checkov + conftest → plan → approve → apply
           image build → Artifact Registry scan → attest → Config Sync / Argo CD → GKE
 Config:   Ansible (winrm) + PowerShell DSC for DCs/GPOs · Secret Manager
 Observe:  Datadog (GCP integration, Agent on GKE + Windows, monitors/SLOs as code) · Cloud Monitoring
 Cost:     Billing export → BigQuery → cost dashboard · Recommender · labels
 DR:       Backup for GKE · SQL replica promotion · DC snapshot + AD restore · second-region Cloud Run
```

**Tech choices**

| Choice | Why (tied to posting) |
|--------|----------------------|
| Terraform (Google + Datadog providers) | "infrastructure-as-code"; Datadog as code |
| Shared VPC + global LB + Cloud CDN + Cloud Armor | "VPC networks, load balancing, Cloud CDN"; a customer-facing web/app pattern |
| GKE private cluster (Standard + Autopilot comparison) | "Designs and supports GKE environments"; cost and operations trade-off discussion |
| Cloud Run, Cloud Functions, Pub/Sub, BigQuery, Cloud SQL | All named in the qualifications |
| Windows Server 2022 AD DS via Ansible + PowerShell DSC | "Windows Server and Active Directory … integration, authentication"; "PowerShell", "Ansible" |
| HA VPN + Cloud Router + Cloud DNS forwarding | Hybrid connectivity for HQ/facilities and AD integration |
| Config Sync or Argo CD | "GitOps" |
| Bitbucket Pipelines (+ Jenkinsfile) | "Bitbucket, Jenkins" named explicitly |
| Checkov/conftest, Artifact Registry scanning, Binary Authorization | "DevSecOps … security and operational controls into automated delivery pipelines" |
| Datadog | "GCP tools and Datadog"; preferred Datadog experience |
| Backup for GKE, Cloud SQL PITR/replicas, VM snapshots | "backup, disaster recovery, and business continuity" |

**Repo structure**

```
lockbox/
├── terraform/
│   ├── modules/                # project-factory, shared-vpc, lb-cdn-armor, gke, cloudrun, cloudsql, pubsub-bq, ad-vms, ha-vpn, kms, datadog
│   └── envs/{prod,dr}/         # composition per region/environment, GCS remote state
├── policies/                   # conftest (OPA) rules for tf plans, checkov config
├── gitops/                     # Config Sync / Argo CD repo: namespaces, apps, NetworkPolicies, quotas
├── apps/
│   ├── availability-api/       # Cloud Run (Python/FastAPI)
│   ├── reservations/           # GKE service
│   └── rental-events-fn/       # Cloud Function → BigQuery
├── windows/
│   ├── ansible/                # inventory, playbooks: dc-promote, dns, gpo-baseline, domain-join
│   └── dsc/                    # PowerShell DSC configs
├── datadog/                    # dashboards/monitors/SLOs (tf) + agent helm values
├── dr/                         # drill scripts, AD restore runbook, results
├── gameday/                    # incident scenarios + postmortems
├── finops/                     # billing export queries, cost dashboard, recommender script (Python)
├── bitbucket-pipelines.yml
├── Jenkinsfile
└── docs/                       # architecture, ADRs, onboarding guide, runbooks, PCI mapping, project plan
```

**Milestones**

| # | Milestone | Deliverable | Est. |
|---|-----------|-------------|------|
| M1 | Landing zone + network | Terraform: projects, Shared VPC, NAT, firewall policies, KMS, org policies (where available); Bitbucket pipeline with checkov/conftest + plan/apply | 4 evenings |
| M2 | App tier | Cloud Run API + Cloud SQL; global LB + CDN + Cloud Armor; Pub/Sub → Function → BigQuery; CDN cache-hit and latency numbers | 4 evenings |
| M3 | GKE + GitOps | Private GKE with Workload Identity; Config Sync/Argo CD; Binary Authorization; reservations service; onboarding doc | 4 evenings |
| M4 | Windows/AD + hybrid | 2 DCs via Ansible + DSC; domain-joined member; Cloud DNS forwarding; HA VPN to simulated HQ; AD health checks | 4 evenings |
| M5 | Datadog + cost | Datadog integration, agents, dashboards/monitors/SLOs as code; billing export cost dashboard; one rightsizing change with savings | 3 evenings |
| S1 | DR drill | Second-region Cloud Run, SQL replica promotion, Backup for GKE restore, DC snapshot restore; measured RTO/RPO report | stretch |
| S2 | Autopilot vs. Standard | Same workload on both; cost and operations comparison table | stretch |

**Metrics to publish:**
- Time to provision the full environment from zero; drift detected per week (plan diffs)
- DR: RTO/RPO per component (Cloud Run region failover, Cloud SQL promotion, GKE restore, AD DC restore)
- CDN cache hit ratio and p95 latency with vs. without CDN
- Monthly cost estimate and savings from rightsizing, Autopilot, committed use, scheduling non-prod
- CI security gates: violations blocked (public bucket, external IP, unattested image), 100% in tests
- Game-day MTTD/MTTR with Datadog monitors (side project 2)

**Design decisions to be ready to defend**
1. **Shared VPC with service projects** vs. a VPC per project with peering. Central network/security control and IP planning vs. team autonomy; quotas; how it supports AD and hybrid connectivity.
2. **GKE Autopilot vs. Standard.** Operations burden, cost model (pod vs. node billing), Windows node and DaemonSet limits, security defaults. Show the S2 comparison.
3. **Self-managed AD DS on Compute Engine vs. Managed Service for Microsoft AD.** Control (schema extensions, GPOs, trusts) vs. operations offload; HA across zones; backup and restore responsibility; licensing.
4. **GitOps (pull) for clusters, CI (push) for Terraform.** Why the split; how drift is detected and reconciled; break-glass procedure during incidents.
5. **DR tiering.** Which components get multi-region active/active (stateless Cloud Run behind the global LB), which get warm standby (Cloud SQL replica), and which get backup/restore (GKE stateful, DCs). Cost vs. RTO/RPO, tied to business needs (customer reservations vs. internal tools).

### 4.2 Side projects

- **AD on GCP operations lab** (weekend), covering #5 and #20 depth: extend the M4 domain with an LDAPS certificate, a GPO security baseline, AD sites for a "facility" subnet, a scheduled system-state backup to GCS, and a **timed DC failure + recovery drill** (seize FSMO roles, metadata cleanup). Add a short write-up comparing GCDS sync / Entra / Cloud Identity SSO options. Deliverable: Ansible/PowerShell repo + runbook. This directly targets the Windows/AD half of the role that most cloud candidates lack.
- **Datadog game days** (weekend), covering #8 and #11: five injected incidents (Cloud SQL failover, GKE node pool exhaustion, CDN misconfiguration causing cache misses, DNS forwarding break to AD, runaway Cloud Function cost). For each: the Datadog monitor that caught it, time to detect, diagnosis steps, fix, and a postmortem. Deliverable: `gameday/` folder with postmortems. These double as interview incident stories.

### 4.3 Presenting it

- README outline: problem (a reliable, secure, cost-aware hybrid cloud for a multi-site operator) → architecture diagram → demo GIF → DevSecOps gates → DR drill results → cost dashboard → design decisions (ADRs) → runbooks
- Demo: a 3-minute video. A Bitbucket PR blocked by policy (public bucket) → fixed → applied → app served via CDN → Datadog dashboard → simulated region outage → failover → RTO timer → AD DC restored.
- Draft resume bullets:
  - Built a GCP landing zone as code (Terraform, Shared VPC, global LB + Cloud CDN + Cloud Armor, CMEK) with Bitbucket CI/CD DevSecOps gates, provisioning the full environment in **[N] minutes** and blocking **100%** of policy-violating changes.
  - Designed and operated private GKE clusters with Workload Identity, Binary Authorization, and GitOps (Config Sync), onboarding **[M]** services, and integrated Windows Server Active Directory over HA VPN with automated Ansible/PowerShell configuration.
  - Implemented Datadog monitoring as code and a tested multi-region DR plan (Cloud SQL replica promotion, Backup for GKE, AD restore), achieving **RTO [X] min / RPO [Y] min** and cutting monthly cloud cost by **[Z]%**.

## 5. Study plan

Evenings and weekends alongside full-time work, about 5 weeks. The **Professional Cloud Architect** cert is preferred, so schedule the exam at the end of the plan if you don't hold it.

| Week | Focus (gap) | Resources | Output / checkpoint |
|------|-------------|-----------|---------------------|
| 1 | GCP foundations + networking (#3, #6, #19) | Google Cloud Architecture Framework; Google Cloud enterprise foundations blueprint; Cloud Load Balancing + Cloud CDN docs; Shared VPC and HA VPN docs; Terraform Google provider docs | M1 + M2 started |
| 2 | Serverless + data services (#4, #18) | Cloud Run, Cloud Functions, Pub/Sub, BigQuery docs; Cloud SQL HA/PITR/replicas docs; Google's "choose a database" decision guides (Cloud SQL vs. AlloyDB vs. Spanner vs. Bigtable) | M2 |
| 3 | GKE deep dive + GitOps + DevSecOps (#2, #9, #10, #22) | GKE docs: private clusters, Workload Identity, release channels/upgrades, Autopilot vs. Standard, Backup for GKE, Binary Authorization; Config Sync docs or Argo CD docs; *Kubernetes Up & Running* (3rd ed.) | M3 |
| 4 | Windows Server + AD on GCP (#5, #20) | Google Cloud docs: "Deploying a fault-tolerant Active Directory environment" and Managed Service for Microsoft AD; Microsoft Learn: AD DS deployment, backup/recovery, FSMO roles; Ansible `ansible.windows` / `microsoft.ad` collections; PowerShell DSC docs | M4 + AD side project |
| 5 | Datadog, DR, cost, certification (#7, #8, #15, #16, #23) | Datadog docs (GCP integration, Kubernetes Agent, monitors, SLOs, Terraform provider) + Datadog Learning Center (Fundamentals); Google Cloud DR planning guide; GCP cost optimization docs (Recommender, CUDs, billing export); PCA exam guide + official practice exam | M5 + S1; PCA exam booked |

## 6. Interview prep

### Likely rounds
HR screen → hiring manager → **take-home or hands-on exercise** (Terraform/GCP design, Kubernetes troubleshooting, or a scripting task) → technical panel (GCP/GKE/networking/Windows-AD scenarios, incident walkthroughs) → meet-the-team / leadership.

### Technical questions (derived from responsibilities)
- **GCP architecture / networking**
  - Q: Design the network for a customer website, internal apps on GKE, and Windows AD with connectivity to HQ.
  - What a strong answer covers: Shared VPC with subnets per tier; private GKE; Cloud NAT; Private Google Access/PSC; firewall policies; global HTTPS LB + CDN + Armor for public traffic; HA VPN/Interconnect with Cloud Router BGP; Cloud DNS private zones and forwarding to AD DNS; IP planning.
  - Q: Cloud CDN cache hit ratio is 20%. Why, and how do you fix it?
  - What a strong answer covers: cache keys (query strings, cookies, headers); Cache-Control from origin; cache modes (CACHE_ALL_STATIC, USE_ORIGIN_HEADERS); signed URLs; invalidation strategy; TTLs; measuring via logs.
- **GKE**
  - Q: Walk me through upgrading a production GKE cluster with minimal disruption.
  - What a strong answer covers: release channels and maintenance windows; control plane first; surge vs. blue-green node pool upgrades; PDBs; deprecated API checks; staging first; rollback options; monitoring during the upgrade.
  - Q: Pods are stuck Pending and some are CrashLoopBackOff after a deploy. Troubleshoot.
  - What a strong answer covers: `kubectl describe` events (insufficient resources, taints, PVC binding, quota); autoscaler status; image pull/auth (Workload Identity, Artifact Registry permissions); probes; logs; resource limits; recent config changes via the GitOps diff.
- **Windows / AD**
  - Q: Users at one site can't authenticate after a change. How do you troubleshoot AD in a hybrid GCP setup?
  - What a strong answer covers: DNS first (SRV records, forwarding zones), replication health (`repadmin /replsummary`, `dcdiag`), time sync/Kerberos skew, firewall ports between VPCs/VPN, site/subnet mapping, recent GPO changes, DC event logs.
  - Q: A domain controller is corrupted. Recover it.
  - What a strong answer covers: authoritative vs. non-authoritative restore; system-state backups; seizing FSMO roles if needed; metadata cleanup; rebuilding from a snapshot vs. re-promoting; USN rollback risks with VM snapshots.
- **Automation / DevSecOps**
  - Q: How do you structure Terraform for many projects and environments, and stop dangerous changes?
  - What a strong answer covers: modules + composition per environment; remote state + locking; plan on PR, apply with approval; policy-as-code (OPA/conftest, checkov); keyless CI auth via Workload Identity Federation; drift detection; state surgery practices.
  - Q: Where does GitOps fit vs. Ansible vs. Terraform here?
  - What a strong answer covers: Terraform for cloud resources; GitOps for in-cluster desired state; Ansible/DSC for Windows OS configuration; clear ownership boundaries; avoiding two tools managing one resource.
- **Monitoring / cost**
  - Q: Design Datadog monitoring for this estate. What pages someone at 2 a.m.?
  - What a strong answer covers: SLO-based alerts on customer-facing paths (LB 5xx, latency); symptom- vs. cause-based alerts; GKE and Cloud SQL saturation; AD replication; alert routing and severity; dashboards per service; avoiding noise.
  - Q: The GCP bill jumped 30% this month. Investigate.
  - What a strong answer covers: billing export in BigQuery by SKU, project, and label; common culprits (egress, logging ingestion, idle disks/IPs, oversized node pools, BigQuery on-demand scans); Recommender; CUDs; budgets and alerts.
- **DR / BC**
  - Q: Define and test DR for the reservation system.
  - What a strong answer covers: business-driven RTO/RPO; multi-region stateless tier; Cloud SQL cross-region replica promotion; backup immutability; DR runbook; regular drills; DNS/LB failover; dependency on AD/identity; communication plan.
- **Scripting warm-ups:** a PowerShell script to report stale AD computer accounts; a Python script using the GCP client library to find unlabeled or idle resources; a Bash one-liner pipeline for log triage; reading and fixing a broken Terraform module.

### System design prompts
- **"Migrate a set of on-prem Windows and Linux apps for a 3,000-facility operator to GCP."** Key points: discovery and wave planning; landing zone first; identity (AD on GCP + federation); hybrid connectivity; lift-and-shift vs. containerize (GKE) vs. serverless; data migration; DR; cost model; monitoring from day 1; cutover and rollback plans.
- **"Design a highly available, cost-efficient platform for PublicStorage.com's reservation flow."** Key points: global LB + CDN + Armor; Cloud Run/GKE trade-offs; database choice and HA; Pub/Sub for events; caching; rate limits/bot protection; SLOs; multi-region; PCI scope reduction (tokenized payments).

### Behavioral (mapped to posting's values/responsibilities)
| Theme from posting | Question | Story to prepare (STAR) |
|--------------------|----------|-------------------------|
| Resolve complex incidents | Your hardest infrastructure incident. | Diagnosis path, recovery options weighed, prevention |
| Compare alternatives, assess risk | A design decision with significant risk trade-offs. | Options, analysis, recommendation |
| Project milestones and stakeholder communications | An infrastructure project you led end to end. | Plan, slips, communication, result |
| Partner with dev/security/IT | Getting a dev team to adopt a platform standard. | Their concerns, compromise, outcome |
| Technical guidance to IT team members | Mentoring a junior engineer or sysadmin. | What you taught, impact |
| Cost-effectiveness | A time you cut cloud cost materially. | Analysis, change, savings |
| After-hours support | A maintenance window or release that went wrong. | Calm execution, rollback |

### Questions to ask them
- What does the GCP estate look like today (projects, GKE clusters, Windows footprint), and what's the next big project?
- Is IaC/GitOps already in place, or would this role establish it? Terraform? Config Sync/Argo CD?
- What does on-call look like (rotation size, page volume)?
- How has the PS4.0 leadership transition affected technology priorities?
- How is responsibility split between the infrastructure team, Digital Technology, and security?
- What DR testing exists today, and what were the last findings?

## 7. Resume & application tailoring

- **Keywords to mirror (from posting):** Google Cloud Platform (GCP), Compute Engine, Cloud Storage, VPC, load balancing, Cloud CDN, Google Kubernetes Engine (GKE), BigQuery, Cloud Functions, Cloud Run, Pub/Sub, Cloud SQL, Spanner, AlloyDB, Bigtable, Windows Server, Active Directory, authentication, cloud networking, identity and access management, encryption, security controls, compliance, backup, disaster recovery, business continuity, Datadog, monitoring, logging, capacity, performance, cost optimization, infrastructure-as-code, GitOps, PowerShell, Python, Bash, Ansible, CI/CD, Bitbucket, Jenkins, DevOps, DevSecOps, incident resolution, documentation, project management, stakeholder communication, technical guidance.
- **Bullets to rewrite / emphasize:** Lead with **GCP + GKE production ownership** (years, scale, uptime). Make **Windows/AD** experience explicit, even if it's older; it's a differentiator here. Quantify DR (tested RTO/RPO), cost savings, and incident outcomes. List the GCP certification prominently if you have it.
- **Cover note angle:** "I run hybrid cloud estates end to end: GCP and GKE built and governed as code, Windows Server and Active Directory integrated into it, Datadog watching all of it, and DR that's actually tested. Lockbox (link) is a small version of a multi-site operator's GCP environment with measured failover, cost, and security gates. I'd bring the same discipline to Public Storage's platform as it scales PS Next from Frisco."

## 8. Timeline & checklist

- [ ] Add `profile.md` and fill in "Your level / Gap" in §2
- [ ] Confirm fit with the 5-day onsite policy in Frisco + on-call; then apply (listing valid through 2026-12-12)
- [ ] Project M1–M2: landing zone + app tier with CDN (weeks 1–2)
- [ ] M3–M4: GKE + GitOps, Windows AD + HA VPN (weeks 3–4)
- [ ] M5 + S1: Datadog as code, cost dashboard, DR drill report; README + demo video (week 5)
- [ ] Side project: AD on GCP operations lab (and/or Datadog game days)
- [ ] Book the Google Cloud Professional Cloud Architect exam (preferred qualification)
- [ ] Resume tailored with keywords + measured bullets
- [ ] Referral outreach (Public Storage infrastructure / cloud team in Frisco)
- [ ] Mock interviews: GCP/GKE troubleshooting ×1, Windows/AD scenarios ×1, cloud system design ×1, behavioral/incident stories ×1
