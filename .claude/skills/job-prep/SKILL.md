---
name: job-prep
description: Turn a job posting URL into a complete job preparation guide — requirement breakdown, gap analysis, study plan, interview prep, resume keywords, and a proposed portfolio project designed to prove the job's requirements. Use when the user gives a job posting link (LinkedIn, Greenhouse, Lever, Workday, Ashby, company careers page, etc.) and wants to prepare for / apply to that role, or invokes /job-prep.
argument-hint: <job-posting-url> [extra notes, e.g. "I'm strong in C++, weak in k8s"]
---

# Job Prep Guide Generator

Input: `$ARGUMENTS` — a job posting URL, optionally followed by free-text notes about the candidate.

Output: a folder `jobs/<company>-<role-slug>/` in the current repo containing:
- `posting.md` — a faithful snapshot of the original posting (postings get taken down; keep the source)
- `guide.md` — the preparation guide, following [guide-template.md](guide-template.md)

## Step 1 — Fetch the posting

1. Try `WebFetch` on the URL with a prompt asking for the **full verbatim** posting text: title, company, team, location/remote, level, salary range, responsibilities, required qualifications, preferred qualifications, tech stack, benefits, and any "about the team" text.
2. If the result is empty, a login wall, or clearly truncated (common for LinkedIn, Workday, and JS-rendered boards), fall back to the Playwright browser tools: `browser_navigate` to the URL, `browser_wait_for` the content, then `browser_snapshot` and extract the text. Expand "Show more" buttons with `browser_click` if needed.
3. If both fail, ask the user to paste the posting text. Do not invent posting content.

Save the extracted text to `jobs/<company>-<role-slug>/posting.md` with the source URL and today's date at the top. Slug: lowercase, hyphenated, e.g. `jobs/nvidia-senior-graphics-engineer/`.

## Step 1.5 — PERM ad check

Before investing in prep, check whether the posting is likely a **PERM labor-certification ad**. Employers run these to satisfy green-card sponsorship rules for someone they already employ, so the role is often not a real open headcount. Score these signals:

- Wording such as "Bachelor's degree, or foreign equivalent degree", "N years of progressive, post-baccalaureate experience", or "in the job offered or in a related occupation"
- All-caps section labels such as `JOB TITLE:`, `JOB LOCATION:`, `DUTIES:`, `REQUIREMENTS:`
- An exhaustive tool list repeated word for word in both duties and requirements, with no "preferred" section, no team description, and no selling of the role
- An exact street address; "only located in the location(s) posted"; "no relocation"
- A salary stated to the dollar (e.g. $168,104), matching a prevailing-wage figure
- Instructions to apply by mail or email to a reference number instead of an ATS
- Several near-identical postings at the same site (verify with a quick search of the company careers site)

Verdict: **Likely PERM** (3+ strong signals), **Possible PERM** (1–2), or **Not PERM**. Record the verdict and the matched signals. If the verdict is Likely or Possible:
- Put a prominent `> ⚠️ PERM ad check: …` callout at the top of `guide.md`, directly under the source line, listing the matched signals.
- Add a first checklist item: confirm with the recruiter that it's an open headcount, or find a non-PERM version of the role.
- In §2, note that PERM tool lists are exhaustive, and that depth matters only on the core items.
- Still produce the full guide (the stack and domain are real and transfer to sibling roles), and lead the Step 7 report with the warning.

## Step 2 — Structure the requirements

Parse the posting into a requirement list. For each item record:
- **Requirement** (normalized, e.g. "Vulkan / modern graphics API experience")
- **Type**: hard skill · domain knowledge · system/scale · soft skill · credential
- **Priority**: Must (required section, or repeated) · Strong (preferred, or emphasized) · Nice
- **Signal**: what an interviewer would accept as proof (shipped project, metric, OSS contribution, design discussion…)

Also infer things the posting implies but doesn't state (e.g. "low-latency trading" → lock-free data structures, kernel bypass; "platform team" → API design, backward compatibility, on-call). Mark inferred items as such.

## Step 3 — Candidate context

Look for candidate background, in this order:
1. Notes passed in `$ARGUMENTS`
2. `profile.md` or `resume.md` at the repo root (or any file the user points to)
3. If neither exists, write the gap analysis generically with a "Your level (fill in)" column, and suggest at the end that the user add a `profile.md` so future guides are tailored.

Never fabricate the candidate's experience.

## Step 4 — Research the company (brief)

Use `WebSearch` for a few targeted queries — keep it to what changes the prep:
- `<company> engineering blog <team/domain>` — what they actually build, their stack
- `<company> <role> interview process` — rounds, format, known question styles
- Recent news (funding, launches, layoffs, reorgs) relevant to the team

Cite sources as links in the guide. If findings are thin, say so rather than padding.

## Step 5 — Design the proposed project(s)

This is the most important section. The project must be **engineered backwards from the requirements**, not a generic portfolio idea.

Rules:
- **One flagship project** that covers as many Must requirements as possible, in the company's actual domain (e.g. a mini version of their product's hard problem), using the posting's named stack.
- **Coverage matrix**: every Must requirement maps to a concrete component/feature of the project, or is explicitly listed as "covered elsewhere" (study plan / existing experience).
- **Scoped to be finishable**: an MVP in ~1–2 weeks of evenings, with stretch milestones after. List milestones with deliverables, not vague phases.
- **Measurable**: define the metrics/benchmarks the README will show (latency, throughput, FPS, accuracy, test coverage, cost) — these become resume bullet numbers.
- **Interview-ready**: list 3–5 design decisions/tradeoffs the candidate should be able to defend, since the project will be discussed in interviews.
- Include an architecture sketch (ASCII or mermaid), repo structure, and the tech choices with why each maps to the posting.
- Add **1–2 small side projects** (a weekend each) for Strong requirements the flagship doesn't cover.
- End with how to present it: README outline, demo (video/GIF/live link), and 2–3 draft resume bullets in "did X using Y, achieving Z" form (with Z as a placeholder target until measured).

## Step 6 — Write the guide

Fill in [guide-template.md](guide-template.md) and write it to `jobs/<company>-<role-slug>/guide.md`. Guidance:
- Be specific to *this* posting. Every section should reference its actual requirements; delete anything that would apply to any job.
- Interview questions: generate realistic ones per round, derived from responsibilities (e.g. "own the rendering pipeline" → "walk me through how you'd debug a frame-time spike").
- Study plan: prioritize gaps by (priority × gap size); give concrete resources (docs, books, courses, repos) — prefer official docs and well-known references; don't invent URLs.
- Keep the timeline realistic for someone working full-time unless notes say otherwise.

## Step 7 — Report back

Reply with a short summary (PERM verdict first if Likely/Possible, then role, top 3 gaps, the flagship project in one sentence) and the path to `guide.md`. Don't paste the whole guide into chat. Offer to scaffold the flagship project repo as a next step.
