# Wellfound: Backend Engineer Jobs in Dallas (last 30 days)

- **Source:** Wellfound Dallas location listing (wellfound.com/location/dallas, all 8 pages, re-fetched 2026-11-29), plus company job pages for the 24 companies where the listing hid some jobs (fetched 2026-11-28)
- **Pulled:** 2026-11-29
- **Window:** posted 2026-10-30 or later
- **Match rule:** software engineering roles where most of the work is server-side: APIs, services, platform backends, distributed systems. Includes backend-heavy full-stack and platform roles. Excludes DevOps/SRE, ML research, network, mobile, QA, and presales or solutions roles.
- **Result:** 6 Dallas jobs, ranked by fit to `profile.md` (Staff level, Go/Py/C++/TS, distributed systems, K8s, PostgreSQL/Redis), plus 1 remote Nextdoor bonus role
- See also: [wellfound_be_north_dallas.md](wellfound_be_north_dallas.md), [wellfound_k8s_dallas.md](wellfound_k8s_dallas.md), [wellfound_ai_dallas.md](wellfound_ai_dallas.md)

## Ranked list

| # | Company | Role | Posted | Pay | Workplace | Stack | Fit |
|---|---|---|---|---|---|---|---|
| 1 | Nextdoor | [Senior Software Engineer – Backend](https://wellfound.com/jobs/5101693-senior-software-engineer-backend) | 2026-11-18 | $165k–$220k | Dallas, onsite | Python (or Kotlin), backend systems at scale, Kafka | **High** |
| 2 | Moring AI | [Senior AI Platform Engineer (Tech Lead)](https://wellfound.com/jobs/5086175-senior-ai-platform-engineer-tech-lead) | 2026-11-16 | $100k–$125k | Dallas, onsite | Python APIs and services, LLM gateway, MCP servers, K8s/EKS | High (pay is low) |
| 3 | Moring AI | [Senior AI Platform Architect](https://wellfound.com/jobs/5086170-senior-ai-platform-architect) | 2026-11-16 | $160k–$180k | Dallas, onsite | Platform backend for agents: API gateway, runtime, MCP, K8s, AWS | High |
| 4 | Amazon Web Services | [Forward Deployed Engineer, AWS Forward Deployed Engineering](https://wellfound.com/jobs/5146618-forward-deployed-engineer-aws-forward-deployed-engineering) | 2026-11-25 | $143k–$213k | Dallas, onsite | Production services, API orchestration, retrieval pipelines on AWS | Medium–high |
| 5 | Moring AI | [AI Observability Engineer](https://wellfound.com/jobs/5086178-ai-observability-engineer) | 2026-11-16 | $60k–$90k | Dallas, onsite | Python collectors and instrumentation, microservices, K8s | Medium (pay is very low) |
| 6 | Capgemini | [Junior Full Stack Java Developer – Tableau](https://wellfound.com/jobs/5063800-junior-full-stack-java-developer-tableau) | 2026-11-06 | $56k–$87k | Dallas, onsite | Java/Spring Boot microservices, PostgreSQL | Low (junior) |
| ★ | Nextdoor | [Senior Staff Software Engineer – Monetization](https://wellfound.com/jobs/4970246-senior-staff-software-engineer-monetization) | 2026-11-03 | $281k–$374k | Remote (no Dallas tag) | Platform architecture for ads and SMB subscriptions | High level match, see note |

"Onsite" means Wellfound marks the job as not remote. Nextdoor's postings mention hybrid work. Check each posting for details.

## Notes per job

### 1. Nextdoor: Senior Software Engineer – Backend
- Asks for 5+ years, strong coding in at least one language (**Python** or Kotlin preferred), and experience building and deploying flexible backend systems at scale. Nextdoor runs Kafka and Go in parts of its stack. Hybrid work environment.
- **Fit:** your best pure-backend match. Python plus distributed-systems experience covers the core requirements. The level is Senior, below your Staff title, which helps your offer chances. Nextdoor's Cloud Engineering team (see [wellfound_k8s_dallas.md](wellfound_k8s_dallas.md)) runs Argo CD, Prometheus, Loki and Grafana, which is useful to mention in interviews.

### 2. Moring AI: Senior AI Platform Engineer (Tech Lead)
- Leads 3–5 engineers. Writes production **Python** for the LLM gateway, agent runtime, **MCP servers**, skills registry, evals and deployment APIs. Owns code standards, CI/CD and tests. 7+ years.
- **Fit:** strong match, since it's backend work on a platform like your kagent/MCP setup. **Concern:** $100k–$125k is well below Staff pay.

### 3. Moring AI: Senior AI Platform Architect
- Sets the design for the same platform. Asks for AWS and "Kubernetes very well". 10+ years.
- **Fit:** your platform work and level both match. **Gap:** AWS/EKS. More design than hands-on backend work, but the pay is higher than #2.

### 4. AWS: Forward Deployed Engineer
- Embedded with a customer to build **production-grade software** for AI and agent workflows: API orchestration layers, retrieval pipelines, data integrations. 3+ years.
- **Fit:** backend-heavy builder role with good pay. **Gap:** AWS services, and it's customer-facing.

### 5. Moring AI: AI Observability Engineer
- Python tooling and collectors that instrument LLM agents on Kubernetes (Prometheus, Grafana, Loki, OTel). 6+ years.
- **Fit:** your observability stack matches. **Concern:** pay ($60k–$90k).

### 6. Capgemini: Junior Full Stack Java Developer – Tableau
- Java/Spring Boot microservices, PostgreSQL/Oracle/Snowflake, Kubernetes. Junior, 3+ years. Listed only for completeness.

### ★ Nextdoor: Senior Staff Software Engineer – Monetization (bonus, remote)
- Sets technical strategy and architecture for Nextdoor's monetization platform (advertising and SMB subscriptions) and builds scalable, reliable, privacy-preserving systems. $281k–$374k.
- Not tagged with Dallas: Wellfound lists it as remote with no location. I found it on Nextdoor's company page. It's included because it's the only role at your level and Nextdoor has a Dallas office. **Gap:** ads and monetization domain knowledge.

## Excluded / near misses
- **Infrastructure, not backend:** Battlement Systems Founding Engineer (Systems) and CTO (remote, $150k–$200k plus equity). Wellfound tags them as "Backend Engineer", but the work is bare-metal GPU, nftables, Ansible and WireGuard mesh, with some PostgreSQL audit schemas. Nextdoor Senior SWE Cloud Engineering is a K8s/infra role (see the Kubernetes file).
- **Data engineering:** Health-Tech Software Boutique Senior/Staff Data Engineer (contract, remote, $60k–$100k, US citizens only).
- **Unpaid fellowships/internships (FairwAI):** Automation & Data Engineer (tagged Backend Engineer; Python, Postgres, Claude API + MCP), Marketplace & Growth Automation Engineer, Telematics & Trust Platform Engineer Fellow.
- **Other engineering, not backend:** Ideasoft.io Windows Internals Engineer (C++, remote), Shield AI Mission Systems Software Engineer (embedded/autonomy), Programmers.io Mobile Application Architect (Flutter), Dazzle Android Developer, Contentful Solution Engineer (presales), Soliton Forward Deployed Engineer (semiconductor GenAI, see the AI file), MongoDB Staff SRE, Archesys DevOps and Salesforce roles, Moring AI AI Engineer ($60k–$80k, junior).

## Coverage caveats
- Wellfound reported 278 Dallas jobs. I parsed 213 from the listing pages. Company pages show at most 20 jobs each, so large employers such as AWS, Salesforce and Nextdoor may have more Dallas backend jobs than I could see. Check their own career sites.
- Only roles Wellfound tags with a Dallas location are included, except the ★ bonus. Plano and Frisco are in `wellfound_be_north_dallas.md`.
- The 30-day window now starts 2026-10-30, one day later than the earlier Dallas files (which started 2026-10-29).
