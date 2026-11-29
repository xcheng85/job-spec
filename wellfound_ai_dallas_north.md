# Wellfound: AI Jobs in Plano / Frisco (last 30 days)

- **Source:** Wellfound location listings (wellfound.com/location/plano and /location/frisco), plus company job pages for Capital One, CGI, T-Mobile, TCS and USAA
- **Pulled:** 2026-11-28
- **Window:** posted 2026-10-29 or later
- **Match rule:** the role itself builds, runs, tests or supports AI/ML systems (LLM, GenAI, agents, RAG, ML). Jobs that only mention using AI coding tools, or that only have an "AI in hiring" disclaimer, are excluded.
- **Result:** 5 jobs (4 Plano, 1 Frisco), ranked by fit to `profile.md`
- See also: [wellfound_k8s_dallas_north.md](wellfound_k8s_dallas_north.md), [wellfound_k8s_dallas.md](wellfound_k8s_dallas.md)

## Ranked list

| # | Company | Role | Posted | Pay | Workplace | AI focus | Fit |
|---|---|---|---|---|---|---|---|
| 1 | USAA | [Software Engineer Lead – Mortgage Platforms](https://wellfound.com/jobs/4981680-software-engineer-lead-mortgage-platforms) | 2026-10-29 | $127k–$243k | Plano, onsite | AI integration: RAG, vector search, agents | **High** |
| 2 | CGI | [Azure Quality Assurance/DevOps](https://wellfound.com/jobs/5132570-azure-quality-assurance-devops) | 2026-11-19 | $103k–$223k | Plano, onsite | GenAI / agentic products on Azure: LLM evals, RAG | Medium–high (below your level) |
| 3 | Nextiya | [Splunk & Splunk Observability Cloud Consultant](https://wellfound.com/jobs/4970313-splunk-splunk-observability-cloud-consultant) | 2026-11-03 | $125k–$156k | Frisco / NJ / Charlotte, onsite | Observability for GenAI workloads (Bedrock, AI agents) | Low–medium |
| 4 | iSoftStone | [Sr. AI-First Test Engineer / QA Lead](https://wellfound.com/jobs/5143990-sr-ai-first-test-engineer-qa-lead) | 2026-11-22 | $120k–$150k | Remote (US), tagged Plano | AI-assisted QA for e-commerce | Low |
| 5 | USAA | [Director, Oracle EPM Insights & Support](https://wellfound.com/jobs/5052240-director-oracle-epm-insights-support) | 2026-11-09 | $127k–$243k | Remote, tagged Plano | Oracle AI/ML and GenAI for finance planning | Low |

"Onsite" means Wellfound marks the job as not remote. Check each posting for hybrid terms.

## Notes per job

### 1. USAA: Software Engineer Lead – Mortgage Platforms
- Asks for: integrating AI into enterprise apps with security, compliance, scalability and observability, plus familiarity with **RAG, knowledge retrieval, vector search, AI agents and model orchestration frameworks**. Lists **Golang, Java, Python and C++** as a plus. 8+ years.
- **Fit:** the best match here. It's a lead role with your languages (Go, Python, C++), and your agent/MCP pilot covers the AI-pattern requirements. Your pgvector/RAG plan for Lantern also fits. **Gap:** mortgage domain knowledge, and probably Java in their stack. It was posted on the first day of the window.

### 2. CGI: Azure Quality Assurance/DevOps
- Owns quality and delivery for **GenAI and agentic AI products on Azure**: evaluation frameworks for LLM apps (RAG pipelines, multi-step agents), Azure OpenAI, AI Search, AKS/Container Apps, Key Vault, and Terraform/Bicep with GitHub Actions.
- **Fit:** strong match on stack and AI topics (AKS, Terraform, GitHub Actions, Key Vault, evals). **Concern:** QA-heavy (Playwright/Cypress, React testing) and asks for 1+ years, so it sits well below Staff level. The pay range is wide.

### 3. Nextiya: Splunk & Splunk Observability Cloud Consultant
- AWS observability (CloudWatch, X-Ray) feeding Splunk, including support for **observability of GenAI workloads with Amazon Bedrock and AI agents**. 3+ years. Consulting role.
- **Fit:** your observability experience transfers. **Gap:** Splunk and AWS (you use Prometheus/Grafana/Loki on Azure).

### 4. iSoftStone: Sr. AI-First Test Engineer / QA Lead
- QA for headless e-commerce, using AI tools to generate and analyze tests. Remote, US. The posting says the company won't sponsor visas, which doesn't affect you.
- **Fit:** low. It's a QA role, not AI engineering.

### 5. USAA: Director, Oracle EPM Insights & Support
- Finance-systems leadership. Asks for 2+ years with Oracle AI/ML features (IPM Insights, Auto-Predict, GenAI).
- **Fit:** low. It's Oracle EPM and finance, not engineering.

## Excluded / near misses
- **Outside the 30-day window but worth a look if still open:**
  - Saksoft: AI Engineer in Plano, TX (Onsite), posted 2026-10-24
  - Capital One: Full-stack Engineer 4 (Java, Python, Docker, AI) (Enterprise Platforms Technology), Plano, posted 2026-09-23
  - Capital One: Manager, Data Scientist – Advanced Recommenders and Personalization Systems (Transformers, LLMs & Reinforcement Learning), Plano / NY / McLean, posted 2026-09-25
  - T-Mobile: Principal AI Product Manager, Technical (Frisco, posted 2026-10-07); Sr Product Manager, Technical: Enterprise AI Training & Adoption (Frisco, 2026-10-19); Sr Engineer, Cybersecurity – SOC Process and AI Enablement (Frisco, 2026-08-17)
  - Scalyx AI: CTO / Founding Engineer (Frisco, equity only), posted 2026-08-20
- **Recent, but AI isn't the job:** two Capital One Full-Stack Engineer 4 postings (they only mention AI coding tools and copilots), Abacus Group Professional Services Engineer ("configuration of AI and DLP preferred"), and sales roles at AI companies (Meet Juno AI, Hire Vinny, The Qt Company).

## Coverage caveats
- Wellfound reported 57 Plano jobs and 18 Frisco jobs, and I parsed 46 of them from the listing pages. Company pages show only 20 jobs each, so big employers can have more AI jobs in Plano/Frisco that I couldn't see. That matters most for Capital One, T-Mobile and USAA, which all hire heavily for AI in Plano and Frisco. Check their own career sites too.
- I tagged AI roles by reading the descriptions, so a different cutoff could add or drop borderline roles like #4 and #5.
