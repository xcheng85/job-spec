# Wellfound: Kubernetes Jobs in Dallas (last 30 days)

- **Source:** Wellfound Dallas location listing (wellfound.com/location/dallas, all 8 pages), plus company job pages for companies where the listing hid some jobs
- **Pulled:** 2026-11-28
- **Window:** posted 2026-10-29 or later
- **Match rule:** title or full description mentions Kubernetes, K8s, AKS, EKS, GKE, OpenShift or Helm
- **Result:** 10 jobs, ranked by fit to `profile.md` (Staff level, Go/K8s/Azure, kagent + MCP pilot, Prometheus/Loki/Grafana, Argo CD)

## Ranked list

| # | Company | Role | Posted | Pay | Workplace | Fit |
|---|---|---|---|---|---|---|
| 1 | Moring AI | [Senior AI Platform Architect](https://wellfound.com/jobs/5086170-senior-ai-platform-architect) | 2026-11-16 | $160k–$180k | Dallas, onsite | **Very high** |
| 2 | Nextdoor | [Senior Software Engineer, Cloud Engineering](https://wellfound.com/jobs/5126861-senior-software-engineer-cloud-engineering) | 2026-11-20 | $187k–$238k | Dallas, onsite | **Very high** |
| 3 | MongoDB | [Staff Site Reliability Engineer, Infrastructure Security](https://wellfound.com/jobs/5060020-staff-site-reliability-engineer-infrastructure-security) | 2026-11-06 | $151k–$297k | Dallas, onsite | High |
| 4 | Moring AI | [Senior AI Platform Engineer (Tech Lead)](https://wellfound.com/jobs/5086175-senior-ai-platform-engineer-tech-lead) | 2026-11-16 | $100k–$125k | Dallas, onsite | High (pay is low) |
| 5 | Agile Engine | [MLOps Engineer ID72409](https://wellfound.com/jobs/4557446-junior-middle-computer-vision-engineer-id72410-clone-clone) | 2026-11-20 | $124k–$203k | Dallas, onsite | Medium–high |
| 6 | Moring AI | [AI Observability Engineer](https://wellfound.com/jobs/5086178-ai-observability-engineer) | 2026-11-16 | $60k–$90k | Dallas, onsite | Medium (pay is very low) |
| 7 | Moring AI | [Solutions Architect](https://wellfound.com/jobs/5086187-solutions-architect) | 2026-11-16 | not listed | Dallas, onsite | Medium (presales role) |
| 8 | Archesys | [DevOps/Platform Infrastructure Engineer (Remote)](https://wellfound.com/jobs/2719365-junior-cloud-devops-engineer-remote) | 2026-11-14 | $100k–$120k | Remote, US | Low–medium (below your level) |
| 9 | Moring AI | [AI Engineer](https://wellfound.com/jobs/5086184-ai-engineer) | 2026-11-16 | $60k–$80k | Dallas, onsite | Low (junior) |
| 10 | Capgemini | [Junior Full Stack Java Developer – Tableau](https://wellfound.com/jobs/5063800-junior-full-stack-java-developer-tableau) | 2026-11-06 | $56k–$87k | Dallas, onsite | Low (junior, Java) |

"Onsite" means Wellfound marks the job as not remote. Check each posting for hybrid terms.

## Notes per job

### 1. Moring AI: Senior AI Platform Architect
- Platform for agentic AI: an LLM gateway, an agent runtime, **MCP servers**, a skills registry, RAG, evals and observability. Agents run on **Kubernetes**.
- Asks for: "AWS well and Kubernetes very well". Must understand MCP, RAG and agent concepts.
- **Fit:** Your kagent + custom MCP servers + vLLM-on-AKS work is very close to this. **Gap:** AWS/EKS (you have AKS and older GCP experience).

### 2. Nextdoor: Senior Software Engineer, Cloud Engineering
- The team is scaling Kubernetes: a dedicated management cluster runs **Argo CD, Loki, Prometheus and Grafana**, and they are adding a second cluster for applications.
- **Fit:** Their stack is almost exactly the one you run on AKS. Highest pay among the strong matches. **Gap:** probably AWS, and the title is Senior rather than Staff.

### 3. MongoDB: Staff SRE, Infrastructure Security
- Asks for: owning infrastructure on Linux, **Kubernetes** and at least one major cloud (**AWS, GCP or Azure**), plus Terraform/Ansible for IaC. 10+ years.
- **Fit:** Matches your Staff level, and Azure is accepted. **Gap:** focus on security engineering (your profile lists only secrets management).

### 4. Moring AI: Senior AI Platform Engineer (Tech Lead)
- Same platform as #1: builds the agent runtime and evals and deploys into customer **EKS** clusters. Asks for 7+ years.
- **Fit:** strong technical match. **Concern:** $100k–$125k is well below Staff pay.

### 5. Agile Engine: MLOps Engineer
- Model optimization (TensorRT/ONNX, quantization), **GPU autoscaling on AKS**, CI/CD, and deploying via **Azure Kubernetes Service**.
- **Fit:** AKS is a direct match. **Gap:** GPU work and model optimization (you have serving experience but no ML training or CUDA). Note: the URL slug points to an older cloned posting; the title on the page is MLOps Engineer.

### 6. Moring AI: AI Observability Engineer
- Observability for LLM agents running on Kubernetes: Prometheus, Grafana, Loki/Elastic, Jaeger/Tempo, OpenTelemetry. Also EKS and CloudWatch.
- **Fit:** your observability stack matches well. **Concern:** pay ($60k–$90k).

### 7. Moring AI: Solutions Architect
- Customer-facing presales role. Kubernetes, observability and AIOps are listed only as nice-to-haves.

### 8. Archesys: DevOps/Platform Infrastructure Engineer (Remote)
- Terraform on AWS (EKS, RDS), Jenkins/CloudBees on Kubernetes, Helm. Remote: Wellfound lists it under Dallas because it accepts US-wide candidates. The URL slug says "junior".

### 9–10. Moring AI: AI Engineer; Capgemini: Junior Full Stack Java
- Junior roles where Kubernetes is a minor requirement. Listed only for completeness.

## Coverage caveats
- Wellfound reported 278 Dallas jobs. I parsed 212 from the listing pages and checked the company pages of the 24 companies where the listing may have hidden jobs. That found 2 more matches (Moring AI #1 and #7). Jobs from companies that showed only 1 or 2 listings could still be missed.
- Only roles Wellfound tags with a Dallas location are included. Jobs tagged Plano, Irving or Frisco without Dallas aren't covered.
- 5 older Kubernetes matches (posted before 2026-10-29) were left out: Incedo, CGI, Grid Dynamics, JustPark and Coralogix.
