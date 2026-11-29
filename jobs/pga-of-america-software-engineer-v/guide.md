# Software Engineer V — PGA of America

> Source: https://builtin.com/job/software-engineer/12145812 · Captured: 2026-11-27 · Location: Frisco, TX (Home of the PGA of America), in-office, up to 5% travel · Level: **Software Engineer V** (staff/principal-equivalent IC, no direct reports; Built In: "Expert/Leader") · Comp: not listed · No immigration sponsorship · Posted 2026-11-09, listing valid through 2026-12-09

> PERM ad check: **Not PERM**. One weak signal: all-caps section labels (RESPONSIBILITIES, EDUCATION AND EXPERIENCE, …), which is PGA's standard HR job-description template. Against it: a pitch for the culture, responsibilities written in product language, "not eligible for immigration sponsorship," no salary, ATS distribution, and no "foreign equivalent" or "related occupation" wording.

## 1. Role snapshot

- **What the team does:** PGA of America's digital product engineering team. The association serves about 28,000 PGA golf professionals (members) and the golfing public. Its known digital products include **PGA Coach** (a coach business platform for scheduling, payments, communication, and video analysis; 20K+ coaches engaged and $27M+ in coaching revenue processed per reporting), **PGA.com** and the PGA Championship digital experiences (Brightspot content platform), member services/portals, PGA Jr. League, and player-engagement programs. The HQ and campus moved to **Frisco** ($550M campus). The CTO and GM Digital spoke on "practical AI for golf professionals" at the 2026 PGA Show. A member-led Technology Committee is steering the platform toward **lead-response optimization and AI integration**. In March 2026, PGA announced a multi-year **Twilio** partnership (customer data, email, contact center).
- **What this hire will actually do day to day:**
  - Partner with PMs and stakeholders to shape requirements for member- and golfer-facing products, then lead architecture and delivery.
  - Build and run **Ruby on Rails** services, **Next.js/TypeScript** front ends, **REST/GraphQL** APIs, and **PostgreSQL**, on **AWS** with **CDK/CloudFormation**.
  - Run **ADR reviews**. Practice TDD/**BDD**, code review, observability, and continuous delivery.
  - Use and spread **AI-assisted development (Cursor)**. Reduce tech debt and improve tooling and processes.
  - Mentor engineers through pairing and design reviews. Communicate in the open (GitHub, Slack, demos).
- **What they're really hiring for:** (1) **A senior full-stack product engineer on Rails + Next.js + Postgres + AWS** who turns fuzzy business problems into simple, maintainable systems. (2) **A technical leader without authority**: setting direction via ADRs, raising engineering practices, mentoring, and owning delivery end to end.
- **Red flags / open questions:**
  - **Leadership churn**: several CEO changes in recent years (Terry Clark named CEO in Feb 2026), plus new COO, CCO, CFO, and CMO hires through 2026. Ask how digital and tech priorities fit the new leadership's strategy.
  - Team size and shape: ask how many engineers there are, how much work goes to agencies (CapTech was named official digital technology services agency; VGV has built Flutter apps), and which products this role owns.
  - The posting lists Rails + Next.js, but public sources mention **Flutter** for mobile apps. Ask where the boundaries are.
  - In-office expectations: confirm the days per week.
  - Comp isn't posted. Non-profit association pay can trail tech companies, so ask early.

## 2. Requirements matrix

_No `profile.md` / `resume.md` was found, so "Your level" and "Gap" are left for you to fill in. Add a `profile.md` at the repo root and re-run to get a tailored analysis._

| # | Requirement | Type | Priority | Your level (fill in) | Gap | Proof to show |
|---|-------------|------|----------|------------|-----|---------------|
| 1 | BS CS or equivalent; **10+ yrs** professional SWE delivering production systems | credential | Must | | | Resume |
| 2 | **Ruby on Rails** web apps and services | hard | Must (core) | | | Rails app you built and scaled: models, jobs, caching, upgrades |
| 3 | **Next.js + TypeScript** | hard | Must (core) | | | App Router, server components, data fetching, performance |
| 4 | **REST and/or GraphQL APIs** | hard | Must (core) | | | API you designed: schema, versioning, N+1 avoidance, auth |
| 5 | **PostgreSQL** + relational DB expertise | hard | Must (core) | | | Schema design, constraints, indexing, EXPLAIN, migrations without downtime |
| 6 | Expert web architecture, distributed systems, APIs, cloud | system | Must | | | Architecture you led end to end |
| 7 | **AWS + IaC (CloudFormation / CDK)** | hard | Must | | | CDK stacks you wrote (ECS/RDS/CloudFront…) |
| 8 | Lead architecture and delivery of complex apps/services | system | Must (core) | | | Major feature or system you owned from design to launch |
| 9 | Automated testing, CI/CD, observability, version control, **secure development** | system | Must | | | CI pipeline, test strategy, dashboards, security scanning |
| 10 | **TDD + BDD**, code reviews, continuous delivery | hard | Must (resp.) | | | RSpec + Cucumber/Capybara suites; trunk-based delivery |
| 11 | **Architecture Decision Records**: facilitate reviews | soft/system | Must (resp.) | | | ADRs you wrote and facilitated |
| 12 | **AI-assisted development (Cursor or similar)** | hard | Must (resp.) | | | Your workflow, rules files, measured impact, guardrails |
| 13 | Cross-functional product teams; influence without authority | soft | Must | | | Direction you set across a team without being the manager |
| 14 | Product judgment: partner with PMs; customer/member insights | soft | Must (resp.) | | | Feature you shaped from user research or data |
| 15 | Evaluate trade-offs (business, user, cost, risk, sustainability) | soft | Must | | | A build-vs-buy or architecture decision with rationale |
| 16 | System design: scalability, reliability, performance, security, maintainability | system | Must | | | Scale/perf improvements with numbers |
| 17 | Reduce tech debt; improve tools/process; delivery velocity | system | Must (resp.) | | | Tech-debt program or tooling change with before/after metrics |
| 18 | Manage priorities, timelines, dependencies with ownership | soft | Must (resp.) | | | Project you drove to the date |
| 19 | Mentor: guidance, design reviews, pairing, feedback | soft | Must (resp.) | | | Mentees and outcomes |
| 20 | GitHub, Slack, Google Workspace; basic AI fluency | hard | Must (minor) | | | — |
| 21* | Payments + scheduling domain (lesson booking, Stripe, refunds, no double-booking) | domain | Strong (inferred: PGA Coach) | | | Booking + payments flow with webhooks and concurrency safety |
| 22* | Messaging/CRM integrations (Twilio, email, SMS; lead response) | domain | Strong (inferred: Twilio partnership, lead-response focus) | | | Notification pipeline with background jobs and delivery tracking |
| 23* | Peak-traffic events (PGA Championship, Ryder Cup) and caching/CDN | system | Strong (inferred) | | | Load test + caching strategy with measured results |
| 24* | Accessibility, SEO, Core Web Vitals for public web | hard | Strong (inferred: PGA.com, golfer-facing) | | | Lighthouse scores, WCAG checks in CI |
| 25* | Rails modernization (version upgrades, Hotwire vs. Next split, background jobs) | system | Strong (inferred: tech-debt focus) | | | A Rails major-version upgrade story |

_Inferred (not stated) requirements are marked with *._

## 3. Company & team research

- **Product / tech context:** PGA of America (about 28K members) runs major championships (PGA Championship, Ryder Cup, KPMG Women's PGA, Senior PGA) and member programs. **PGA Coach** is its flagship member business tool, built by an internal team after studying how coaches run their businesses: scheduling, payments, communication, and video analysis via Onform. Reporting cites 20K+ coaches and $27M+ in coaching revenue on the platform. **PGA.com** and the championship apps run on **Brightspot**. The 2026 PGA Show featured the **CTO** and **GM Digital** on practical AI for golf pros. A member **Technology Committee** is guiding the digital platform toward lead-response optimization and AI integration. The new **Frisco HQ** is tech-heavy (RFID member cards, camera-equipped training bays), and the **2027 PGA Championship** is in Frisco.
- **Stack evidence:** This posting: Ruby on Rails, REST/GraphQL, Next.js, TypeScript, PostgreSQL, AWS (CloudFormation/CDK), GitHub, Slack, Cursor. Other sources: **Flutter** for multi-platform apps (Very Good Ventures blog), **Brightspot** (CMS), **Twilio** (CDP/email/contact center partnership), **CapTech** (official digital technology services agency). No public engineering blog was found.
- **Interview process (reported):** No reliable public reports for PGA of America engineering roles. For a Software Engineer V, expect a recruiter screen → hiring manager (product judgment, leadership) → technical rounds (system design for a member product; a practical Rails/TypeScript exercise or code review; possibly a take-home) → a team/values panel (PGA emphasizes shared values and inclusion).
- **Recent news worth mentioning:** Terry Clark named CEO (Feb 2026) and new C-suite hires (COO Phil Anderson, CCO Jeff Clennon, CFO Paul Stephens, CMO Marissa Bataille Daly); the Twilio partnership; the Frisco campus and 2027 PGA Championship; AI for golf professionals at the 2026 PGA Show.
- Sources: [VGV: How the PGA of America innovates](https://verygood.ventures/blog/how-the-pga-of-america-innovates-with-customer-obsession.md) · [PGA Coach overview](https://lp.pga.com/dev/pga-coach) · [PGA Magazine: Technology Committee (Feb 2026)](https://read.nxtbook.com/ggrw/pga_magazine_digital/february_2026/cover_story_coaching_3.html) · [PGA Magazine: player engagement (Mar 2026)](https://read.nxtbook.com/ggrw/pga_magazine_digital/march_2026/player_engagement.html) · [Brightspot case study](https://www.brightspot.com/customers/case-studies/pga-of-america) · [CapTech agency announcement](https://prnewswire.com/news-releases/pga-of-america-selects-captech-as-its-official-digital-technology-services-agency-301464254.html) · [PGA Show industry stage (CTO/GM Digital)](https://www.pgashow.com/en-us/Media/Press-Releases/pga-of-america-unveils-industry-stage-programming-presented-by-captech-at-73rd-pga-show.html) · [Terry Clark named CEO](https://www.pgatour.com/article/news/latest/2026/02/04/health-care-executive-terry-clark-is-appointed-ceo-at-pga-of-america) · [COO Phil Anderson](https://philadelphia.pga.com/pga-of-america-names-phil-anderson-chief-operating-officer/) · [CCO/CFO](https://www.pga.com/story/pga-of-america-names-jeff-clennon-chief-commercial-officer-and-paul-stephens-chief-financial-officer) · [Front Office Sports: new Frisco home](https://frontofficesports.com/article/pga-of-america-opens-new-550m-home-in-frisco/)

## 4. Proposed project

### 4.1 Flagship: **Fairway**, a golf-coach business platform on Rails + Next.js + Postgres, deployed with AWS CDK

**Pitch:** A small version of PGA Coach. Coaches publish profiles and lesson offerings, golfers search and **book lessons against real availability** (with **database-enforced no double-booking**), pay with **Stripe** (test mode), and get **SMS/email confirmations and reminders** (Twilio/SendGrid in test mode). Coaches see a **lead inbox** with response-time tracking (mirroring the "lead response optimization" priority) and an **AI lesson-recap** feature that turns coach notes into a student summary. It's built as a **Rails 8 API (GraphQL + REST webhooks)** with a **Next.js (App Router, TypeScript)** front end on **PostgreSQL**, provisioned with **AWS CDK**, developed **test-first (RSpec + Cucumber BDD + Playwright)**, with decisions captured as **ADRs** and an explicit **Cursor-assisted workflow**. Headline claims: **0 double-bookings under concurrent load, booking p95 X ms, median lead response time cut from A to B in a simulated pilot, Lighthouse 95+, and deploy-to-prod in N minutes from merge.**

**Requirement coverage**

| Requirement | Where the project proves it |
|-------------|-----------------------------|
| #2 Ruby on Rails | Rails 8 API app: domain models (Coach, Facility, LessonType, AvailabilityRule, Booking, Payment, Lead, Student), Solid Queue (or Sidekiq) jobs, Action Mailer, Pundit authorization, caching (Solid Cache/Redis), Rails credentials |
| #4 REST/GraphQL | **graphql-ruby** schema for the Next.js client (dataloader batching, query complexity limits, persisted queries) + REST endpoints for Stripe/Twilio webhooks and a public "find a coach" API. ADR on why both |
| #5, #21 PostgreSQL + booking correctness | **Exclusion constraint on `tstzrange` per coach** (`EXCLUDE USING gist`) guarantees no overlapping bookings even under races; availability expansion from recurring rules (time zones); PostGIS (or earthdistance) for "coaches near me"; `EXPLAIN ANALYZE`-backed indexes; zero-downtime migrations (strong_migrations) |
| #3, #24 Next.js + TypeScript, public-web quality | Next.js App Router: SSR/ISR coach profiles (SEO), client booking flow, server actions calling GraphQL via generated TS types (graphql-codegen). Lighthouse CI + axe accessibility checks in CI |
| #21 Payments | Stripe Checkout/PaymentIntents in test mode; **idempotent webhook processing** (event ID table); refunds and cancellation policy; payout reporting for coaches |
| #22 Messaging + leads | Twilio SMS + email confirmations and reminders via background jobs with retries; lead inbox capturing inquiries; **lead response-time metrics** and an SLA nudge job ("you have 3 leads waiting > 2 hrs") |
| #12 AI-assisted dev + basic AI | `.cursor/rules` (or `AGENTS.md`) encoding conventions and test-first expectations; `docs/ai-workflow.md` with what was AI-assisted and how it was reviewed. **AI lesson recap**: coach notes → structured student summary + drills (LLM API) with guardrails and a small eval set |
| #7 AWS + CDK | **AWS CDK (TypeScript)**: VPC, ECS Fargate (Rails API + jobs), RDS Postgres, ElastiCache (optional), Next.js via OpenNext on Lambda/CloudFront (or ECS), S3, Secrets Manager, CloudWatch alarms. Separate staging and prod stacks |
| #9, #10 Testing, CI/CD, observability, security | **RSpec** (models/requests/GraphQL), **Cucumber + Capybara** BDD features for booking and payments, **Playwright** E2E for Next.js, Vitest for components. GitHub Actions: tests → Brakeman + bundler-audit + npm audit → CDK diff → deploy staging → smoke → manual prod promote. OpenTelemetry (Rails + Next) → CloudWatch/X-Ray or Honeycomb; error tracking |
| #11 ADRs | `docs/adr/` with 6+ ADRs (GraphQL+REST, exclusion constraint vs. app locking, Next.js+Rails API vs. Rails+Hotwire, OpenNext vs. ECS, Solid Queue vs. Sidekiq, AI recap guardrails) in a review-ready template |
| #16, #23 Scalability, peak events | k6 load test simulating a "championship week" spike on profile pages and bookings; CDN caching (ISR + CloudFront) and DB connection pooling (PgBouncer/RDS Proxy) with before/after numbers |
| #17, #25 Tech debt + process | `docs/tech-debt.md`: N+1 detection (Prosopite/Bullet in CI), dependency upgrade cadence (Dependabot), a deliberate Rails minor upgrade with notes |
| #8, #14, #15, #18 Lead delivery, product judgment, trade-offs, ownership | `docs/product-brief.md` (coach interviews/personas, success metrics), `docs/roadmap.md` (milestones, dependencies, risks) |
| #1, #13, #19, #20 | Covered elsewhere: resume and behavioral stories (influence, mentoring) |

**Architecture**

```
 Golfer / Coach browser
   │
   ▼
 CloudFront ──▶ Next.js (App Router, TS) via OpenNext (Lambda) or ECS
   │             SSR/ISR coach profiles (SEO) · booking flow · coach dashboard
   │             graphql-codegen typed client · Lighthouse/axe in CI
   ▼ GraphQL (persisted queries)
 Rails 8 API on ECS Fargate
   ├─ graphql-ruby (dataloader, complexity limits)   ├─ REST: /webhooks/stripe · /webhooks/twilio · /api/v1/coaches
   ├─ Pundit authz · Rails credentials/Secrets Mgr   ├─ Solid Queue workers: reminders · lead nudges · AI recaps · payouts
   │
   ├──▶ PostgreSQL (RDS): bookings EXCLUDE USING gist (coach_id WITH =, slot WITH &&) · PostGIS · strong_migrations
   ├──▶ Stripe (test): PaymentIntents · idempotent webhook events
   ├──▶ Twilio / SendGrid (test): SMS + email
   └──▶ LLM API: lesson recap (guardrails + eval set)

 AWS CDK (TS): VPC · ECS · RDS (+RDS Proxy) · CloudFront · S3 · Secrets Manager · CloudWatch alarms · staging/prod
 GitHub Actions: RSpec · Cucumber · Playwright · Brakeman · bundler-audit · cdk diff → staging → smoke → prod
 OpenTelemetry → X-Ray/CloudWatch (or Honeycomb) · error tracking · dashboards
```

**Tech choices**

| Choice | Why (tied to posting) |
|--------|----------------------|
| Rails 8 (API mode) + graphql-ruby | "Ruby on Rails", "REST and/or GraphQL APIs" |
| Next.js App Router + TypeScript | "Next.js, TypeScript"; SEO-friendly public pages |
| PostgreSQL with exclusion constraints + PostGIS | "PostgreSQL", "relational databases"; correctness enforced in the DB |
| AWS CDK (TypeScript) | "Infrastructure as Code … AWS … CloudFormation, CDK" |
| RSpec + Cucumber/Capybara + Playwright | "test-driven development, behavior-driven development, automated testing" |
| Solid Queue (or Sidekiq) | Background jobs for messaging and lead workflows |
| Stripe + Twilio (test modes) | PGA Coach-like payments and communication; PGA's Twilio partnership |
| OpenTelemetry + CloudWatch/X-Ray | "observability" |
| Brakeman, bundler-audit, Dependabot | "secure software development" |
| Cursor rules / AGENTS.md + documented workflow | "AI-assisted development tools … Cursor" |
| ADR template + reviews | "Architecture Decision Record reviews" |

**Repo structure** (monorepo)

```
fairway/
├── api/                         # Rails 8
│   ├── app/{models,graphql,controllers,policies,jobs,services}
│   ├── db/migrate/              # exclusion constraint, PostGIS, strong_migrations
│   ├── spec/                    # RSpec: models, requests, graphql, jobs
│   └── features/                # Cucumber BDD: booking, payments, leads
├── web/                         # Next.js App Router (TS)
│   ├── app/                     # routes: coaches/[slug], book/, dashboard/
│   ├── lib/graphql/             # codegen types, client
│   └── tests/                   # Vitest + Playwright
├── infra/                       # AWS CDK (TS): network, data, api, web, observability stacks
├── load/                        # k6 "championship week" scenarios
├── .cursor/rules/ (or AGENTS.md)
├── .github/workflows/
└── docs/                        # adr/, product-brief, roadmap, tech-debt, ai-workflow, runbooks
```

**Milestones**

| # | Milestone | Deliverable | Est. |
|---|-----------|-------------|------|
| M1 | Domain + booking core (TDD/BDD) | Rails models, availability expansion (time zones), **exclusion-constraint bookings**, Cucumber booking feature, concurrency test (0 double-bookings), GraphQL schema | 4 evenings |
| M2 | Next.js front end | Coach search/profile (SSR/ISR), booking flow, coach dashboard; codegen types; Playwright E2E; Lighthouse/axe in CI | 4 evenings |
| M3 | Payments + messaging + leads | Stripe test checkout + idempotent webhooks + refunds; Twilio/email confirmations and reminders; lead inbox + response-time metrics + nudge job | 4 evenings |
| M4 | AWS CDK + CI/CD + observability | CDK stacks (staging/prod), GitHub Actions pipeline with security scans + promotion, OTel traces, CloudWatch alarms; 6 ADRs | 4 evenings |
| S1 | Peak-traffic hardening | k6 championship-spike test; ISR/CDN caching + RDS Proxy; before/after numbers | stretch |
| S2 | AI lesson recap | LLM recap from coach notes with guardrails and a 30-example eval set; Cursor workflow write-up | stretch |
| S3 | Tech-debt drill | Prosopite N+1 gate, Dependabot policy, a Rails minor upgrade with notes | stretch |

**Metrics to publish:**
- Concurrency: simultaneous booking attempts for the same slot → **double-bookings: 0**; booking p95 latency
- Front end: Lighthouse performance/accessibility/SEO scores; LCP on coach profile pages (ISR vs. SSR)
- Peak test: requests/s sustained on profile pages with CDN; DB connections with/without RDS Proxy
- Lead response: median time-to-first-response before/after the nudge feature (simulated data)
- Delivery: merge-to-prod time; test counts (RSpec/Cucumber/Playwright); security scan findings fixed
- AI recap: eval pass rate (format, factual consistency with notes)

**Design decisions to be ready to defend**
1. **Rails API + Next.js vs. full-stack Rails (Hotwire).** Team skills, SEO, interactivity, deployment complexity, and when you'd collapse back to one stack. The posting names both, so show you can judge where each fits.
2. **GraphQL for the web client + REST for webhooks and partners.** Client flexibility and typed codegen vs. caching complexity and N+1 risks (dataloader, complexity limits, persisted queries).
3. **Database-enforced booking integrity** (exclusion constraint) vs. application-level locks or advisory locks. Correctness under races, simplicity, and how you surface conflicts to the UX.
4. **AWS CDK deployment shape.** Next.js on OpenNext/Lambda vs. ECS vs. Amplify; Rails on ECS Fargate; staging/prod parity; cost at association scale.
5. **AI where it helps members**, with guardrails. The recap feature is opt-in, coach-reviewed before sending, and evaluated, plus a team policy for AI-assisted coding (review, tests, secrets).

### 4.2 Side projects

- **Rails performance & tech-debt lab** (weekend), covering #17 and #25: take a mid-size open-source Rails app (e.g., Lobsters). Profile it with rack-mini-profiler/Prosopite/`EXPLAIN`, fix 3–5 N+1s or slow queries, add caching, and do a dependency/Rails-version upgrade pass. Deliverable: a before/after table + PR-style write-ups. It's a strong interview story for "proactively reduce technical debt."
- **ADR facilitation kit** (weekend), covering #11 and #13: an ADR template + review checklist + a recorded mock ADR review (write two competing ADRs, e.g., "Next.js + Rails API vs. Hotwire", and the decision record). Deliverable: a repo you can show to explain how you'd run ADR reviews at PGA.

### 4.3 Presenting it

- README outline: problem (coaches need simple booking, payments, and fast lead response) → demo GIF → architecture → correctness (no double-booking proof) → performance/peak numbers → testing strategy (TDD/BDD) → ADR index → AI workflow → roadmap
- Demo: a 3-minute video. A golfer finds a coach near Frisco → books → pays (Stripe test) → gets an SMS → two users race for the same slot (one wins, a clear UX message) → the coach answers a lead from the inbox → the AI recap is generated and approved → CDK deploy via a GitHub Actions run.
- Draft resume bullets:
  - Led architecture and delivery of a coach-booking platform (Rails 8 GraphQL API, Next.js/TypeScript, PostgreSQL, AWS CDK) with database-enforced booking integrity, achieving **0 double-bookings** under concurrent load and **p95 [X] ms** booking latency.
  - Established test-first delivery (RSpec, Cucumber BDD, Playwright) and a GitHub Actions pipeline with security scanning and staged promotion, cutting merge-to-production time to **[N] minutes**.
  - Introduced ADR reviews and an AI-assisted development workflow (Cursor) with guardrails, plus a lead-response nudge feature that reduced median response time by **[Y]%** in a pilot.

## 5. Study plan

Evenings and weekends alongside full-time work, about 4 weeks.

| Week | Focus (gap) | Resources | Output / checkpoint |
|------|-------------|-----------|---------------------|
| 1 | Modern Rails depth (#2, #5, #25) | Rails Guides (Rails 8: Solid Queue/Cache, authentication generator, Active Record querying, migrations); *Sustainable Web Development with Ruby on Rails* (David Bryant Copeland); PostgreSQL docs (exclusion constraints, range types, GiST, EXPLAIN); strong_migrations README | M1 |
| 2 | Next.js + TypeScript + GraphQL (#3, #4, #24) | Next.js docs (App Router, caching/ISR, server actions); *Effective TypeScript* (Dan Vanderkam, 2nd ed.); graphql-ruby guides (dataloader, complexity); GraphQL Code Generator docs; web.dev Core Web Vitals | M2 |
| 3 | Testing + payments + messaging (#9, #10, #21, #22) | *Effective Testing with RSpec 3*; Cucumber docs (Gherkin, BDD practices); Playwright docs; Stripe docs (PaymentIntents, webhooks, idempotency); Twilio docs (Messaging, status callbacks) | M3 |
| 4 | AWS CDK + observability + ADRs + AI workflow (#7, #11, #12) | AWS CDK Developer Guide + CDK Patterns; OpenNext docs; OpenTelemetry Ruby + JS docs; Michael Nygard's ADR article + adr.github.io; Cursor docs (rules, agent mode) | M4 + ADR kit |

## 6. Interview prep

### Likely rounds
Recruiter screen → hiring manager (product judgment, leadership, why PGA) → technical: system design (member/coach product) + practical coding or code review in Rails/TypeScript (possibly a take-home or pairing) → team panel (collaboration, ADRs, mentoring, shared values) → leadership conversation.

### Technical questions (derived from responsibilities)
- **Product + architecture**
  - Q: Coaches say they lose leads because they respond too slowly. Design a solution end to end.
  - What a strong answer covers: clarify the problem with data (response-time distribution); capture leads centrally; notify via SMS/email/push with escalation; mobile-friendly quick replies/templates; metrics + experiments; an optional AI-drafted reply with coach approval; privacy and consent (TCPA for SMS); phased rollout.
  - Q: Rails with Hotwire or Rails API + Next.js for a new member portal? Write the ADR out loud.
  - What a strong answer covers: context, options, criteria (team skills, SEO, interactivity, hiring, deployment), decision, consequences, and when you'd revisit.
- **Rails / Postgres**
  - Q: Two golfers book the same slot at the same time. How do you prevent a double-booking?
  - What a strong answer covers: an exclusion constraint on a tstzrange (DB-enforced), or `SELECT … FOR UPDATE` / advisory locks; why DB constraints beat app checks; handling the conflict error gracefully in the UX; idempotent retries.
  - Q: This page is slow and logs show 400 queries. Fix it.
  - What a strong answer covers: N+1 detection (Bullet/Prosopite), `includes`/`preload`, GraphQL dataloader, counter caches, indexes via EXPLAIN, fragment/HTTP caching, measurement before/after.
  - Q: Add a NOT NULL column with a default to a 50M-row table without downtime.
  - What a strong answer covers: add nullable → backfill in batches → add a constraint `NOT VALID` → validate; strong_migrations; deploy ordering with app code.
- **APIs**
  - Q: REST vs. GraphQL for the PGA Coach mobile and web clients and third-party partners?
  - What a strong answer covers: client-driven queries vs. cacheability; versioning; N+1 and complexity limits; auth per field; persisted queries; webhooks for partners.
- **Next.js / front end**
  - Q: Coach profile pages must be fast and SEO-friendly but show live availability. How?
  - What a strong answer covers: ISR/static for profile content + client or streamed fetch for availability; cache revalidation on profile edits; CDN; Core Web Vitals; accessibility.
- **AWS / IaC / delivery**
  - Q: Walk me through your CDK app for this system and your deployment pipeline.
  - What a strong answer covers: stack boundaries (network/data/app), environment config, secrets, migrations during deploy, blue/green or rolling ECS deploys, `cdk diff` in PRs, rollback, alarms.
- **Payments / messaging**
  - Q: Stripe webhooks arrive twice or out of order. What happens in your system?
  - What a strong answer covers: verify signatures; idempotency by event ID; state machine for payment status; reconcile with the Stripe API; retries via background jobs.
- **AI-assisted development**
  - Q: How do you use Cursor day to day, and how would you roll it out to the team responsibly?
  - What a strong answer covers: concrete workflows (test generation, refactors, docs), rules files for conventions, review discipline, never pasting secrets, measuring impact, pairing with juniors.
- **Coding warm-ups:** Ruby (expand recurring availability rules into slots across time zones; merge overlapping intervals), TypeScript (typed API client with retries; a debounced search hook), SQL (window functions for coach revenue by month; find overlapping bookings).

### System design prompts
- **"Design PGA Coach's scheduling and payments platform for 20K+ coaches."** Key points: availability model (rules + exceptions + facilities), booking integrity, payments and payouts (Stripe Connect), notifications, time zones, mobile + web clients (Flutter + Next.js), reporting, peak usage (spring season), observability, data privacy.
- **"Design the digital experience for championship week (PGA Championship 2027 in Frisco)."** Key points: CMS (Brightspot) + live data feeds; caching/CDN strategy; traffic spikes; real-time leaderboards (pub/sub, websockets/SSE); graceful degradation; load testing; on-call during the event.

### Behavioral (mapped to posting's values/responsibilities)
| Theme from posting | Question | Story to prepare (STAR) |
|--------------------|----------|-------------------------|
| Translate ambiguous problems into simple solutions | A vague request you turned into a clear, simple product. | Discovery, simplification, outcome |
| Facilitate ADR reviews / technical direction | A technical decision you facilitated with disagreement. | Options, facilitation, durable decision |
| Influence without authority | Changing team practice as an IC. | Approach, adoption, results |
| Reduce tech debt; improve velocity | A tech-debt investment that paid off. | Metrics before/after |
| AI-assisted development | How AI tools changed your workflow. | Concrete examples, guardrails |
| Mentoring | Growing an engineer through pairing/reviews. | Specifics and outcome |
| Shared values / inclusion | Making a team more inclusive or supportive. | What you did, impact |
| Ownership and accountability | A deadline at risk that you rescued. | Trade-offs, communication |

### Questions to ask them
- Which products would I own (PGA Coach, PGA.com, member portal, Jr. League…), and what's the biggest problem right now?
- How big is the engineering team, and how do you split work with agencies (CapTech, VGV)?
- How do Rails, Next.js, and Flutter fit together today?
- How does the new leadership team view digital and AI priorities for members?
- How are ADRs run today, and how mature are TDD/BDD and CI/CD?
- What does success look like for a Software Engineer V in the first 6–12 months?

## 7. Resume & application tailoring

- **Keywords to mirror (from posting):** Ruby on Rails, REST, GraphQL, Next.js, TypeScript, PostgreSQL, AWS, Infrastructure as Code, CloudFormation, CDK, web application architecture, distributed systems, APIs, relational databases, system design, scalability, reliability, performance, security, maintainability, test-driven development, behavior-driven development, code reviews, automated testing, observability, continuous delivery, Architecture Decision Records, AI-assisted development, Cursor, technical debt, product managers, stakeholders, mentoring, pairing, design reviews, GitHub, Slack, ownership, accountability.
- **Bullets to rewrite / emphasize:** Lead with **Rails + Next.js/TypeScript + Postgres** systems you architected and shipped (users, scale, outcomes). Show product judgment (a business metric moved). Include ADR facilitation, TDD/BDD, and AI-assisted workflow explicitly. Mention payments/scheduling/membership domains if you have them.
- **Cover note angle:** "I turn messy business problems into simple, durable systems on Rails, Next.js, Postgres, and AWS, and I lead through ADRs, tests, and mentoring rather than authority. Fairway (link) is a small coach-booking platform in the spirit of PGA Coach: database-guaranteed booking integrity, Stripe and Twilio workflows, CDK infrastructure, and a test-first, AI-assisted delivery process. I'd love to help PGA members grow their businesses and the game."

## 8. Timeline & checklist

- [ ] Add `profile.md` and fill in "Your level / Gap" in §2
- [ ] Apply (listing valid through 2026-12-09); confirm in-office expectations and comp range early
- [ ] Project M1–M2: Rails booking core with exclusion constraint + Next.js front end (weeks 1–2)
- [ ] M3–M4: Stripe/Twilio/leads + CDK + CI/CD + ADRs; README + demo video (weeks 3–4)
- [ ] Side project: Rails performance & tech-debt lab (or ADR facilitation kit)
- [ ] Resume tailored with keywords + measured bullets
- [ ] Referral outreach (PGA of America digital/engineering in Frisco)
- [ ] Mock interviews: product system design ×1 (PGA Coach), Rails/TS coding or code review ×1, ADR/leadership behavioral ×2
