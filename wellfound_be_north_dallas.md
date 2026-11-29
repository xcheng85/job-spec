# Wellfound: Backend Engineer Jobs in Plano / Frisco (last 30 days)

- **Source:** Wellfound location listings (wellfound.com/location/plano and /location/frisco), plus company job pages for Capital One, CGI, T-Mobile, TCS and USAA
- **Pulled:** 2026-11-28
- **Window:** posted 2026-10-29 or later
- **Match rule:** software engineering roles where most of the work is server-side: APIs, microservices, services and data pipelines, or backend architecture. Includes backend-heavy full-stack roles. Excludes QA, DevOps, network, Salesforce admin and front-end roles.
- **Result:** 6 jobs, all in Plano. **No Frisco matches.** Ranked by fit to `profile.md` (Staff level, Go/Py/C++/TS, distributed systems, K8s, PostgreSQL/Redis).
- See also: [wellfound_k8s_dallas_north.md](wellfound_k8s_dallas_north.md), [wellfound_ai_dallas_north.md](wellfound_ai_dallas_north.md)

## Ranked list

| # | Company | Role | Posted | Pay | Workplace | Stack | Fit |
|---|---|---|---|---|---|---|---|
| 1 | USAA | [Software Engineer Lead – Mortgage Platforms](https://wellfound.com/jobs/4981680-software-engineer-lead-mortgage-platforms) | 2026-10-29 | $127k–$243k | Plano, onsite | Go/Java/Python/C++, REST APIs, SQL, AI integration | **High** |
| 2 | USAA | [Principal Architect – Investment Services](https://wellfound.com/jobs/5127191-principal-architect-investment-services) | 2026-11-10 | $164k–$314k | Plano, in office with some WFH | Microservices, event-driven, secure APIs, containers | Medium–high |
| 3 | Capital One | [Full-Stack Engineer 4 (Java, Spring Boot, AWS) (Enterprise Platforms Technology)](https://wellfound.com/jobs/5080630-full-stack-engineer-4-java-spring-boot-aws-enterprise-platforms-technology) | 2026-11-11 | $179k–$204k | Plano, onsite | Java/Spring Boot, microservices, AWS, K8s | Medium |
| 4 | Capital One | [Full-stack Engineer 4, Marketing and Messaging](https://wellfound.com/jobs/5050340-full-stack-engineer-4-marketing-and-messaging) | 2026-11-08 | $179k–$204k | Plano / McLean / Riverwoods, onsite | Java/Scala/Python/Go/Node, microservices, AWS | Medium |
| 5 | SCI Solutions Global | [Java Developer](https://wellfound.com/jobs/5035232-java-developer) | 2026-11-11 | $104k–$124k | Plano / Houston, onsite (W2, local candidates only) | Java J2EE, PySpark, AWS SQS/Lambda/RDS | Low |
| 6 | Volto Consulting | [.NET Developer – In-person Interview](https://wellfound.com/jobs/5011740-net-developer-inperson-interview) | 2026-11-05 | $110k–$130k | Plano, onsite | C#/.NET Core, ASP.NET Web API, SQL Server | Low |

"Onsite" means Wellfound marks the job as not remote. Check each posting for hybrid terms.

## Notes per job

### 1. USAA: Software Engineer Lead – Mortgage Platforms
- Lead engineer at the release-train level for a mortgage platform rebuild (Blend for point of sale, Empower for loan origination). Gives technical direction to several Agile teams, owns solution design, and integrates AI (RAG, vector search, agents). Lists **Golang, Java, Python, C++** as a plus. 8+ years.
- **Fit:** the best match. Your languages, Staff-level scope and agent pilot all fit. **Gap:** mortgage domain knowledge, and probably Java-heavy teams. It also appears in [wellfound_ai_dallas_north.md](wellfound_ai_dallas_north.md).

### 2. USAA: Principal Architect – Investment Services
- Sets technology direction for Investments (brokerage, wealth management). Skills tagged: microservices, event-driven architecture, secure APIs, containerization, money movement, fraud guardrails. 10+ years, including 4+ in large-scale architecture.
- **Fit:** your seniority and distributed-systems background match. **Gap:** the role mixes architecture with business work and wants deep brokerage domain knowledge. Mostly a design role, not hands-on coding.

### 3–4. Capital One: Full-Stack Engineer 4 (two postings)
- Same template: leads a team that builds distributed microservices. Lists Java, Scala, Python, **Go**, Node.js and TypeScript, RDBMS/NoSQL, Docker/**Kubernetes**, AWS. 4+ years. Despite the "full-stack" title, the work leans backend.
- **Fit:** Go, Python and TypeScript are on the list, plus microservices and K8s. **Gap:** Java/Spring Boot is the main stack (especially #3), and it runs on AWS. The level ("Engineer 4") is below Staff.

### 5. SCI Solutions Global: Java Developer
- Java J2EE plus ETL and streaming pipelines with PySpark on AWS (SQS, Lambda, S3, RDS). W2 only, local candidates only.
- **Fit:** low. Java/J2EE and Spark aren't in your profile.

### 6. Volto Consulting: .NET Developer
- C#, ASP.NET MVC/Web API, SQL Server, plus some HTML/CSS/JS. 7–12 years.
- **Fit:** low. You don't have .NET experience.

## Excluded / near misses
- **Outside the 30-day window:**
  - Saksoft: AI Engineer in Plano (Python/APIs, posted 2026-10-24)
  - CGI: Sr. .NET Developer (REST APIs, posted 2026-10-22)
  - Nextiya: AWS Cloud Application Architect (Frisco/remote, microservices, PostgreSQL, distributed systems; green card or US citizen only, which you meet; posted 2026-10-21)
  - Virtusa: Senior Java Developer (Spring Boot microservices, posted 2026-10-09)
  - CGI: Sr Front-End Software Engineer (Angular/Node/NX, posted 2026-10-05). Mostly front end, but it matches your Angular/Node experience.
- **Recent but not backend:** CGI Azure QA/DevOps, iSoftStone AI-First QA Lead, Capital One Network Engineer 4, Abacus Group Professional Services Engineer, Archesys Salesforce Developer/Administrator.

## Coverage caveats
- Wellfound reported 57 Plano jobs and 18 Frisco jobs, and I parsed 46 of them from the listing pages. Company pages show only 20 jobs each, so Capital One, T-Mobile and USAA probably have more Plano/Frisco backend jobs than I could see. Check their own career sites, along with other big Plano employers like Toyota, JPMorgan, Fidelity and Charles Schwab.
- I classified backend roles by reading the descriptions. Borderline roles like #2 (architect) and #3–4 (full-stack) are included because most of their work is server-side.
