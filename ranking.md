# Role Ranking: Highest Chance of an Offer

> Generated 2026-11-28 from the guides in [`jobs/`](jobs/) and the candidate profile in [`profile.md`](profile.md).
> Ranking criterion: **smallest gap regardless of level**. Likely-PERM ads are ranked last because the offer odds are low.

## What drives the ranking

- **kagent agents with custom MCP servers on AKS (internal pilot)** counts as real agent and MCP experience, but as a pilot rather than production. This lifts the HPE, Tanium, Fisher, and AT&T AI roles.
- **Azure (current) plus Google Cloud (SLB, 2016–2019), no AWS.** No AWS is a hard gap for roles that require it (Texas Capital, Fidelity AuthZ, JPMC). Azure is a plus at Fisher. About 3 years of Google Cloud meets Public Storage's "3+ yrs GCP" minimum, though it's dated.
- **Prometheus, Grafana, Loki, and OpenTelemetry** cover the observability requirement in most roles, but not where Datadog or Splunk is named.

## Ranking

| # | Role | Location | Why it ranks here | Gaps to close | Guide |
|---|------|----------|------------------|---------------|-------|
| 1 | **Uber Freight – Senior SWE (Backend)** | Frisco | Go/C++, distributed systems, Postgres/Redis/message queues, Kubernetes, OpenTelemetry: nearly a full match, and a level below Staff | MySQL, logistics vocabulary, LeetCode practice. **Expires 2026-12-02.** | [guide](jobs/uber-freight-senior-software-engineer-backend/guide.md) |
| 2 | **HPE – Principal Agentic AI Offensive Security** | Hybrid (Frisco option) | Deep in 2 of its 5 required areas (system design, platform reliability). Agents with MCP and running open-weight models are explicitly asked for. | Offensive-security domain (ATT&CK, pentest workflow), agent evaluations, prompt-injection defenses | [guide](jobs/hpe-principal-agentic-ai-offensive-security-engineer/guide.md) |
| 3 | **Tanium – Senior SWE, AI Security** | In-office (location unnamed; HQ Bellevue) | Distributed backend in Go/C++, plus **custom MCP servers** (their filter) and agent tool calling | MCP work was a pilot, while they ask for production. Also RAG pipelines. Check the location. | [guide](jobs/tanium-senior-software-engineer-ai-security/guide.md) |
| 4 | **T-Mobile – Forward Deployment Engineer** | Frisco / Bellevue | Mid-level. AWS **or Azure** is accepted. Python, Docker, LLM integration, and Postgres all match. | Production A/B testing and ROI, embedded/customer-facing experience. Pay may sit at the low end ($118K–$244K). | [guide](jobs/t-mobile-forward-deployment-engineer/guide.md) |
| 5 | **Tanium – Applied AI Engineer II** | In-office (location unnamed) | Go plus Kubernetes is their top criterion, and agents in production fit | Classic ML (PyTorch). Mid-level, so they may see you as overqualified. | [guide](jobs/tanium-applied-ai-engineer-ii/guide.md) |
| 6 | **Fisher Investments – Senior MLOps** | Plano | **AKS/Azure**, self-hosted model serving, Kubernetes, Terraform, CI/CD, FastAPI, Prometheus and OpenTelemetry, 10+ years | **Databricks** (a core requirement), RAG operations, graph database, "5+ yrs ML engineering" | [guide](jobs/fisher-investments-senior-mlops-engineer/guide.md) |
| 7 | **Public Storage – Senior Cloud Engineer** | Frisco (onsite 5 days) | **Google Cloud (SLB 2016–2019, meets the 3-yr minimum)**, 5+ yrs Kubernetes, Terraform, Argo CD/GitOps, Python/Bash, Linux | **Windows Server and Active Directory** (a core, repeated requirement), Datadog, Ansible/PowerShell. Refresh Google Cloud knowledge from after 2019 (GKE Autopilot, Cloud Run). | [guide](jobs/public-storage-senior-cloud-engineer/guide.md) |
| 8 | **AT&T – Principal AI Agent Engineer** | Plano (onsite 5 days) | Azure/Microsoft ecosystem, FastAPI/Python, agent framework, 8+ years | They require agents **shipped to production** (yours was a pilot). Also evals and RAG. | [guide](jobs/att-principal-ai-agent-engineer/guide.md) |
| 9 | **Fisher Investments – AI Engineer** | Plano | Azure/AKS, FastAPI, agents with tools, self-hosted models | Image and document AI, fine-tuning, graph-based RAG, Databricks, CUDA | [guide](jobs/fisher-investments-ai-engineer/guide.md) |
| 10 | **Fidelity – Senior Full Stack (AuthZ)** | Westlake | Go, Kubernetes, **OpenTelemetry** (satisfies the observability requirement), Vault | **AWS (required)**, plus RBAC/relationship-based access control and OAuth/JWT, which are the core of the job | [guide](jobs/fidelity-senior-full-stack-engineer-authorization/guide.md) |
| 11 | **Thomson Reuters – Principal Engineer** | Hybrid (Frisco option) | **Angular**, TS, Node, Python, 10+ years | GenAI in customer-facing products, micro-frontends, an advanced degree listed as required | [guide](jobs/thomson-reuters-principal-engineer-corporate-tax-trade/guide.md) |
| 12 | **JPMorganChase – Lead SWE, AI Agent Platform** | Hybrid (Plano option) | Python SDK work, agents, FastAPI | 5+ yrs applied AI, measured accuracy work on question-to-SQL and RAG, voice and document-extraction agents | [guide](jobs/jpmorganchase-lead-software-engineer-ai-agent-platform/guide.md) |
| 13 | **Texas Capital – Senior Cloud Engineer (AI Platform)** | Dallas area | Terraform, Kubernetes, governed agents | **4+ yrs production AWS required**, Bedrock | [guide](jobs/texas-capital-senior-cloud-engineer/guide.md) |
| 14 | **Fidelity – Director, Full Stack (IC)** | Westlake | Platform engineering (Kubernetes, Argo CD, Helm, GitHub Actions) | Java/Spring, AWS, a director-level step up | [guide](jobs/fidelity-director-full-stack-engineering-ic/guide.md) |
| 15 | **T-Mobile – Principal FDE** | Frisco | Agents with MCP | 3+ yrs of LLMs and 2+ yrs of agents in production, AWS as the primary cloud | [guide](jobs/t-mobile-principal-forward-deployment-engineer/guide.md) |
| 16 | **PGA of America – Software Engineer V** | Frisco | TS, Postgres | Ruby on Rails, Next.js, AWS CDK | [guide](jobs/pga-of-america-software-engineer-v/guide.md) |
| — | *Fidelity – Principal Cloud Engineer* ⚠️ Likely PERM | Westlake | On skills alone it would rank about #6: OpenTelemetry is its core, plus Go, Terraform, and Kubernetes | AWS, Jenkins, Artifactory, Datadog/Splunk. Low offer odds because it's likely a PERM ad. | [guide](jobs/fidelity-principal-cloud-engineer/guide.md) |
| — | *AT&T – Lead Software Engineering* ⚠️ Likely PERM | Plano | — | Java/Spring-centered. Skip. | [guide](jobs/att-lead-software-engineering/guide.md) |
| — | *Fidelity – Principal SWE/Developer* ⚠️ Likely PERM | Westlake | — | Oracle/Snowflake/Perl-centered. Skip. | [guide](jobs/fidelity-principal-software-engineer-developer/guide.md) |

## What to do with this

1. **Apply this week:** Uber Freight (expires 2026-12-02), HPE, and Tanium AI Security. Your kagent and MCP pilot is the main story for the last two.
2. **Turn the pilot into a production-grade demo.** Add evaluations, prompt-injection and tool-misuse defenses, tracing, and a demo video. That one piece of work helps #2, #3, #5, #8, and #9, and it answers the "production, not pilot" objection.
3. **AWS is your biggest structural gap.** Five roles need it. Redeploying your AKS work to EKS with Terraform and getting the AWS Solutions Architect Associate certification would open #10, #12, and #13.
