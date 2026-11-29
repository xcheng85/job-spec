# Wellfound: AI Jobs in Dallas (last 30 days)

- **Source:** Wellfound Dallas location listing (wellfound.com/location/dallas, all 8 pages), plus company job pages for the 24 companies where the listing hid some jobs
- **Pulled:** 2026-11-28
- **Window:** posted 2026-10-29 or later
- **Match rule:** the role itself builds, runs, secures or sells AI/ML systems (LLM, GenAI, agents, RAG, ML). Jobs that only mention using AI coding tools, company boilerplate ("the #1 AI CRM"), or a company name containing "AI" are excluded.
- **Result:** 16 jobs: 11 engineering, 5 solutions/presales. Ranked by fit to `profile.md` (Staff level, Go/Py/C++, AKS, kagent + MCP pilot, vLLM, Prometheus/Loki/Grafana).
- See also: [wellfound_k8s_dallas.md](wellfound_k8s_dallas.md), [wellfound_ai_dallas_north.md](wellfound_ai_dallas_north.md)

## A. Engineering roles

| # | Company | Role | Posted | Pay | Workplace | Fit |
|---|---|---|---|---|---|---|
| 1 | Moring AI | [Senior AI Platform Architect](https://wellfound.com/jobs/5086170-senior-ai-platform-architect) | 2026-11-16 | $160k–$180k | Dallas, onsite | **Very high** |
| 2 | Amazon Web Services | [Forward Deployed Engineer, AWS Forward Deployed Engineering](https://wellfound.com/jobs/5146618-forward-deployed-engineer-aws-forward-deployed-engineering) | 2026-11-25 | $143k–$213k | Dallas, onsite | **High** |
| 3 | Moring AI | [Senior AI Platform Engineer (Tech Lead)](https://wellfound.com/jobs/5086175-senior-ai-platform-engineer-tech-lead) | 2026-11-16 | $100k–$125k | Dallas, onsite | High (pay is low) |
| 4 | Salesforce | [Senior (SMTS) Enterprise Application Engineer (Enterprise Security – Security AI)](https://wellfound.com/jobs/5048310-senior-smts-enterprise-application-engineer-enterprise-security-security-ai) | 2026-11-10 | $178k–$246k | Dallas / Denver / Indianapolis, onsite | Medium–high |
| 5 | Battlement Systems | [Founding Engineer (Systems)](https://wellfound.com/jobs/4557461-founding-engineer-systems) | 2026-11-09 | $150k–$200k + 0.01–0.5% | Remote, US (tagged Dallas) | Medium–high |
| 6 | Agile Engine | [MLOps Engineer ID72409](https://wellfound.com/jobs/4557446-junior-middle-computer-vision-engineer-id72410-clone-clone) | 2026-11-20 | $124k–$203k | Dallas, onsite | Medium–high |
| 7 | Soliton Technologies | [Forward Deployed Engineer](https://wellfound.com/jobs/5035145-forward-deployed-engineer) | 2026-11-11 | $120k–$140k | Dallas / San Jose, onsite | Medium |
| 8 | Nextdoor | [Senior Machine Learning Engineer – Search](https://wellfound.com/jobs/5101894-senior-machine-learning-engineer-search) | 2026-11-18 | $195k–$276k | Dallas, onsite | Medium–low |
| 9 | Moring AI | [AI Observability Engineer](https://wellfound.com/jobs/5086178-ai-observability-engineer) | 2026-11-16 | $60k–$90k | Dallas, onsite | Medium (pay is very low) |
| 10 | JustPark | [GTM Engineer](https://wellfound.com/jobs/4970295-gtm-engineer) | 2026-11-03 | not listed | Dallas, onsite | Low–medium |
| 11 | Moring AI | [AI Engineer](https://wellfound.com/jobs/5086184-ai-engineer) | 2026-11-16 | $60k–$80k | Dallas, onsite | Low (junior) |

## B. Solutions architect / presales roles (customer-facing, hands-on AI)

| # | Company | Role | Posted | Pay | Workplace | Fit |
|---|---|---|---|---|---|---|
| 12 | Salesforce | [Distinguished/Principal Platform Solution Engineer – Data Foundations](https://wellfound.com/jobs/5118798-distinguished-principal-platform-solution-engineer-data-foundations) | 2026-11-12 | $157k–$244k | Dallas, onsite | Medium |
| 13 | Amazon Web Services | [Solutions Architect, Product Acceleration, WWPS](https://wellfound.com/jobs/5003870-solutions-architect-product-acceleration-wwps) | 2026-11-04 | $131k–$177k | Dallas, onsite | Medium |
| 14 | Moring AI | [Solutions Architect](https://wellfound.com/jobs/5086187-solutions-architect) | 2026-11-16 | not listed | Dallas, onsite | Medium |
| 15 | Impetus | [Senior Solutions Architect](https://wellfound.com/jobs/4951420-senior-solutions-architect) | 2026-10-30 | not listed | Dallas, onsite | Low–medium |
| 16 | Tavant Technologies | [AI & Analytics Pre-Sales Lead – BFSI](https://wellfound.com/jobs/4947210-ai-analytics-pre-sales-lead-bfsi) | 2026-10-29 | not listed | Dallas, onsite | Low |

"Onsite" means Wellfound marks the job as not remote. Check each posting for hybrid terms.

## Notes per job

### 1. Moring AI: Senior AI Platform Architect
- Enterprise agentic AI platform for regulated industries: an LLM gateway, an agent runtime, **MCP servers**, a skills registry, RAG, evals and observability. Agents run on **Kubernetes**. Asks for AWS knowledge and "Kubernetes very well". 10+ years.
- **Fit:** the closest match to your kagent + MCP + vLLM-on-AKS work. **Gap:** AWS/EKS.

### 2. AWS: Forward Deployed Engineer
- Embedded with a strategic customer to design, build, deploy and run **AI and agentic production systems**: retrieval and RAG pipelines, guardrails, API orchestration, agent tooling. 3+ years.
- **Fit:** builder role, and your agent/MCP pilot fits it. Good pay. **Gap:** AWS services (Bedrock and similar), and it's customer-facing.

### 3. Moring AI: Senior AI Platform Engineer (Tech Lead)
- Same platform as #1: agent runtime, MCP, evals, deployment into customer EKS clusters. 7+ years.
- **Concern:** $100k–$125k is well below Staff pay. Could be a path to #1.

### 4. Salesforce: SMTS Enterprise Application Engineer, Security AI
- Secure AI team: security reviews, code reviews and pentests of AI tools, plus building tools for secure AI use at scale. Asks for experience "building, evaluating, or securing" **LLMs and agentic systems**. 5+ years.
- **Fit:** your agent/MCP building counts. **Gap:** security engineering (your profile lists only secrets management).

### 5. Battlement Systems: Founding Engineer (Systems)
- Low-level infrastructure: firewall, containers and **AI agent runtimes on bare-metal GPU clusters**. Packages local LLM stacks (AnythingLLM, Qwen2.5). Remote startup with equity. 2+ years.
- **Fit:** self-hosted LLMs, containers and Linux match your vLLM work. **Gap:** nftables/network security and bare-metal GPU work. Very early stage. The same company is also hiring a [CTO](https://wellfound.com/company/battlement-systems/jobs) ($150k–$200k, 0.5–2%).

### 6. Agile Engine: MLOps Engineer
- Computer vision MLOps: TensorRT/ONNX, quantization, **GPU autoscaling on AKS**, CI/CD.
- **Fit:** AKS and serving experience match. **Gap:** model optimization and GPUs.

### 7. Soliton Technologies: Forward Deployed Engineer
- Onsite with semiconductor customers, building **GenAI/LLM and agentic workflows** over test and lab data. 5+ years.
- **Gap:** semiconductor domain knowledge. The pay is modest.

### 8. Nextdoor: Senior Machine Learning Engineer – Search
- ML for search relevance and personalization. Top pay on this list.
- **Gap:** core ML (ranking models, training), which isn't in your profile.

### 9–11. Moring AI: AI Observability Engineer, AI Engineer; JustPark: GTM Engineer
- Moring AI: real LLM and agent work, but junior pay.
- JustPark: builds **agentic workflows and agents** for sales and marketing operations, reporting to the VP of RevOps. Hands-on agent work, but it's a business-operations role.

### 12–16. Solutions / presales
- **Salesforce Distinguished/Principal PSE:** sales role focused on Data Cloud, LLMs, AI agents and retrieval. Fits the Staff/Principal level if you're open to presales.
- **AWS SA Product Acceleration:** helps customers build GenAI-powered products. 10+ years.
- **Moring AI SA:** proves enterprise AI agents work through demos and PoCs. Needs hands-on LLM, RAG and agent framework experience.
- **Impetus Senior SA:** GenAI/LLM knowledge with LangChain, SageMaker and Azure ML.
- **Tavant Pre-Sales Lead:** BFSI GenAI/agentic demos. 14+ years, leans toward sales.

## Excluded
- **Unpaid fellowships/internships (FairwAI):** Automation & Data Engineer (Claude API + MCP tooling), Marketplace & Growth Automation Engineer, Telematics & Trust Platform Engineer Fellow. Real agent work, but 15–20 hrs/week and unpaid.
- **AI only as a tool or boilerplate:** Nextdoor Senior SWE Backend and Cloud Engineering ("AI-first" tool policy), Ideasoft.io Windows Internals Engineer (C++; asks for AI coding tools and LLM API use), Shield AI (company name only: State Estimation, Mission Systems, Product Support), Salesforce Senior TPM, Capgemini Junior Java, MongoDB Staff SRE.
- **Non-technical roles at AI companies:** Harvey GTM Product Owner, SourceIQ Operations Associate (equity only), Jerry.ai support roles, Writer/Cyberhaven/Growith account executives, LawnStarter Director of Ops, Perficient Adobe directors.

## Coverage caveats
- Wellfound reported 278 Dallas jobs. I parsed 212 from the listing pages, plus 71 from the 24 company pages where the listing hid jobs (each company page shows at most 20). Large employers such as AWS and Salesforce may have more Dallas AI jobs than I could see. Check their own career sites.
- Only roles Wellfound tags with a Dallas location are included. Plano and Frisco are in `wellfound_ai_dallas_north.md`.
- I tagged AI roles by reading the descriptions, so borderline roles (#10, #15, #16) could go either way.
