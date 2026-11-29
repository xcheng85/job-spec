# Wellfound: Kubernetes Jobs in Plano / Frisco (last 30 days)

- **Source:** Wellfound location listings (wellfound.com/location/plano and /location/frisco), plus company job pages for companies where the listing hid some jobs
- **Pulled:** 2026-11-28
- **Window:** posted 2026-10-29 or later
- **Match rule:** title or full description mentions Kubernetes, K8s, AKS, EKS, GKE, OpenShift or Helm
- **Result:** 4 jobs, all in Plano. **No Frisco matches.** Ranked by fit to `profile.md`.
- See also: [wellfound_k8s_dallas.md](wellfound_k8s_dallas.md) (no overlap with this list)

## Ranked list

| # | Company | Role | Posted | Pay | Workplace | Fit |
|---|---|---|---|---|---|---|
| 1 | Capital One | [Network Engineer 4 (Manager, IC0 (CaCe))](https://wellfound.com/jobs/5050270-network-engineer-4-manager-ic0-cace) | 2026-11-09 | $197k–$225k | Plano / Richmond / McLean, onsite | Medium |
| 2 | CGI | [Azure Quality Assurance/DevOps](https://wellfound.com/jobs/5132570-azure-quality-assurance-devops) | 2026-11-19 | $103k–$223k | Plano, onsite | Medium (below your level) |
| 3 | Capital One | [Full-Stack Engineer 4 (Java, Spring Boot, AWS) (Enterprise Platforms Technology)](https://wellfound.com/jobs/5080630-full-stack-engineer-4-java-spring-boot-aws-enterprise-platforms-technology) | 2026-11-11 | $179k–$204k | Plano, onsite | Low–medium |
| 4 | Capital One | [Full-stack Engineer 4, Marketing and Messaging](https://wellfound.com/jobs/5050340-full-stack-engineer-4-marketing-and-messaging) | 2026-11-08 | $179k–$204k | Plano / McLean / Riverwoods, onsite | Low–medium |

"Onsite" means Wellfound marks the job as not remote. Check each posting for hybrid terms.

## Notes per job

### 1. Capital One: Network Engineer 4 (Manager, IC0 (CaCe))
- Asks for "advanced skills in container orchestration (Kubernetes), service meshes, and the broader cloud-native ecosystem", IaC (Terraform/Ansible), and cloud security. 6+ years.
- **Fit:** Kubernetes and Terraform match, and it pays the most of the four. **Gap:** it's a networking role (service mesh, network engineering), and Capital One runs on AWS.

### 2. CGI: Azure Quality Assurance/DevOps
- Azure IaC (Bicep/Terraform) for **AKS**/Container Apps, Azure OpenAI, AI Search and Key Vault. CI/CD with Azure DevOps or GitHub Actions. Kubernetes is a plus.
- **Fit:** Azure, AKS, Terraform, GitHub Actions and Key Vault are a direct stack match. **Concern:** it's a QA-heavy role (Playwright/Cypress, React testing) asking for 1+ years, so it sits well below Staff level. The pay range is wide.

### 3–4. Capital One: Full-Stack Engineer 4 (two postings)
- Same template: Java/Spring Boot, JavaScript/TypeScript, RDBMS/NoSQL, Docker/Kubernetes, AWS. Includes technical leadership across Agile teams. 4+ years.
- **Fit:** Kubernetes is a minor mention. **Gap:** Java/Spring and React-style front end, which aren't in your profile.

## Coverage caveats
- Wellfound reported 57 Plano jobs and 18 Frisco jobs, and I parsed 46 of them from the listing pages. I also checked the company pages of 5 companies where the listing hid jobs: Capital One, CGI, T-Mobile, TCS and USAA. That found 5 more recent Plano/Frisco jobs, but none mention Kubernetes. That includes USAA Principal Architect – Investment Services, which I checked in full.
- Wellfound company pages show only 20 jobs each, so big employers can have more Plano/Frisco jobs that I couldn't see. Capital One and T-Mobile matter most here. Search their own career sites to be thorough.
- Kubernetes matches posted before 2026-10-29 were left out: Nextiya AWS Cloud Application Architect (Frisco, 2026-10-21), Virtusa DevOps Engineer and Senior Java Developer (Plano, 2026-10-09), TCS Informatica Production Support (2026-08-28), and Texas Health Resources Senior Software Engineer (2025-08-12).
