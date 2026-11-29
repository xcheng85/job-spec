# Role Ranking: Fidelity Investments

> Generated 2026-11-28 from the four Fidelity guides in [`jobs/`](jobs/) and [`profile.md`](profile.md). It zooms in on Fidelity, following [`ranking.md`](ranking.md) (overall offer chance) and [`ranking-ai-path.md`](ranking-ai-path.md) (AI career path).
> Ranking criterion: **highest chance of an offer** (smallest gap, regardless of level). Likely-PERM ads rank last, because they usually have no open headcount.

## What all four have in common

- **Westlake, TX, in-office.** Fidelity is moving to full-time onsite in phases.
- **No immigration sponsorship**, stated on every posting. **Not a blocker for you:** you hold a green card, so you need no sponsorship.
- **AWS is required in every role.** That's your biggest structural gap at Fidelity: Azure/AKS and Google Cloud, but no production AWS. Each posting names **EKS**, so your Kubernetes depth carries over. The AWS-specific parts are what's missing: IAM, VPC and PrivateLink, ALB/NLB, and multi-account setups.
- **Regulated financial services.** Expect questions about security, auditability and change control.

## Ranking

| # | Role | PERM check | Why it ranks here | Gaps to close | Posting dates | Guide |
|---|------|-----------|-------------------|---------------|---------------|-------|
| 1 | **Senior Full Stack Engineer (Authorization)** | ✅ Real opening | **Go** (Java *or* Go accepted), 2–4 yrs **Kubernetes**, **OpenTelemetry**, which on its own satisfies the "expert in one observability tool" requirement, SRE and root-cause analysis at scale, Python/Shell. Senior level, so a level below you and easier to clear. The guide notes sibling Senior, Principal and Director roles on the same team, so the team is growing. | **2+ yrs AWS (required)**; **RBAC, ReBAC, OAuth 2.0 and JWT authorization**, the core of the job, which you haven't designed or built (`profile.md`). "Full stack" probably means a light UI; you have Angular, but React isn't required. | Built In showed "Posted 28 days ago" on 2026-11-27, so it **may close any day** | [guide](jobs/fidelity-senior-full-stack-engineer-authorization/guide.md) |
| 2 | **Director, Full Stack Engineering (IC)**, WI Digital Engineering Enablement | ✅ Real opening | Matches your **platform engineering** strength best: internal developer platforms, CI/CD, Kubernetes, Argo CD, Helm, GitHub Actions, SRE, observability, 10+ yrs with technical leadership. Your Lantern GitOps and CI eval-gate work fits the "automated quality gates" and DevSecOps language. | **Java/Spring Boot enterprise web apps** (listed as "extensive"); **significant AWS/EKS**; software supply chain security and vulnerability management; a **director-level** IC step up, which means proving organization-wide influence. | Posted 2026-11-20, valid through **2026-12-20** | [guide](jobs/fidelity-director-full-stack-engineering-ic/guide.md) |
| — | *Principal Cloud Engineer* ⚠️ Likely PERM | ⚠️ Likely PERM | On skills alone this would be #1 or #2: **OpenTelemetry platform** at its core, plus **Go**, Python, Terraform/OpenTofu, Kubernetes, **Vault**, GitHub, and building dashboards. | AWS (EKS, Lambda, API Gateway, DynamoDB, S3, ALB/NLB, PrivateLink), **Datadog and Splunk** (you use Prometheus, Grafana and Loki), CloudBees Jenkins, Artifactory, Sonar, Rancher. **Low odds because it's a PERM ad.** | Posted 2026-11-04, valid through **2026-12-04** | [guide](jobs/fidelity-principal-cloud-engineer/guide.md) |
| — | *Principal Software Engineer/Developer* ⚠️ Likely PERM | ⚠️ Likely PERM | Weak fit even setting PERM aside. Python, REST APIs, Redis, Kubernetes and Angular-era UI partly match. | **Oracle PL/SQL, Snowflake, Perl**, NumPy/Pandas analytics engines, Jenkins, CloudFormation, AWS, a financial-services background. **Skip.** | Posted 2026-11-18, valid through 2026-12-18 | [guide](jobs/fidelity-principal-software-engineer-developer/guide.md) |

### Why Authorization ranks above Director

The Director role plays more to your strengths, but it has **two hard gaps** (Java/Spring and AWS) **plus a level jump**. The Authorization role has **one hard gap** (AWS) **plus a domain** (authorization) that you can learn and show in a few weeks. It's also a level down, so Fidelity is less likely to worry about whether you're ready. This matches their order in [`ranking.md`](ranking.md) (#10 vs. #14).

## What to do

1. **Apply to Authorization now**, since it may close soon. Lead with Go, Kubernetes, OpenTelemetry and incident root-cause analysis. Then build the guide's **Ledgerline Authz** project (a Zanzibar-style ReBAC service with OAuth/JWT) before the technical rounds. On the call, ask the recruiter about the sibling **Principal** opening on the same team, which might suit your level better.
2. **Apply to Director before 2026-12-20.** Frame it around engineering enablement: golden paths, GitOps, CI quality gates, DORA metrics, and leading through influence. Be ready to explain how you'd lead Java/Spring teams without being a Spring expert. The guide's **Paved Road** project targets the Spring gap directly.
3. **Principal Cloud Engineer:** apply only after the recruiter confirms the headcount is open, before **2026-12-04**. A better use of the effort is Fidelity's non-PERM **Director, Observability Platform Engineering** posting, linked in the guide, which may lead to related openings that are real.
4. **Skip** Principal Software Engineer/Developer.
5. **One investment that helps all four: AWS.** Redeploy part of Lantern on **EKS** with Terraform (IRSA or EKS Pod Identity, ALB ingress, PrivateLink to a managed database) and earn the **AWS Solutions Architect Associate** certification. Authorization also lists an **AWS or EKS certification as preferred**.
