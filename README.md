# job-spec

Turn job postings into preparation guides with Claude Code.

## Usage

```
/job-prep <job-posting-url> [notes about your background]
```

Produces `jobs/<company>-<role>/`:
- `posting.md` — snapshot of the original posting
- `guide.md` — requirements matrix, gap analysis, company research, a proposed portfolio project mapped to the requirements, study plan, interview prep, and resume tailoring

Optional: add a `profile.md` (or `resume.md`) at the repo root describing your experience so gap analysis and project proposals are tailored to you.

Skill source: [.claude/skills/job-prep/](.claude/skills/job-prep/SKILL.md)
