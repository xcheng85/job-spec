# Target-company job tracker

Pulls open roles straight from companies' **public job-board APIs**, so it finds jobs that never reach Built In. It keeps roles near Plano, TX (about 25 miles), onsite or hybrid, posted in the last 30 days, then scores each one against `profile.md` and writes [`../jobs-tracker.md`](../jobs-tracker.md).

```bash
python3 tracker/tracker.py                      # all companies, past 30 days (~15 min)
python3 tracker/tracker.py --days 7             # weekly sweep
python3 tracker/tracker.py --only "Tanium,MongoDB" --out /tmp/t.md
```

Python standard library only; nothing to install.

## Sources

| ATS | Endpoint | Notes |
|-----|----------|-------|
| Greenhouse | `boards-api.greenhouse.io/v1/boards/{token}/jobs?content=true` | Official public API, one request per company |
| Ashby | `api.ashbyhq.com/posting-api/job-board/{token}` | Official public API; includes workplace type and pay |
| Lever | `api.lever.co/v0/postings/{token}?mode=json` | Official public API |
| Workday | `{tenant}.{wdN}.myworkdayjobs.com/wday/cxs/{tenant}/{site}/jobs` | The JSON endpoint behind each company's own careers site. Rate-limited, so requests run one at a time with backoff. |

## Adding a company

1. Find the job board. Common patterns are `job-boards.greenhouse.io/<token>`, `jobs.ashbyhq.com/<token>`, `jobs.lever.co/<token>` and `<tenant>.wdN.myworkdayjobs.com/<site>`. The careers page usually links to one of them.
2. Add `{"name": ..., "ats": ..., "token": ...}` to `companies.json`. For Workday the token is `tenant/wdN/site`.
3. Run it with `--only "<Name>"` to check.

## Not covered (custom career systems: check by hand or on Built In)

JPMorganChase (Oracle), Verizon, T-Mobile, Goldman Sachs, Wells Fargo, Samsung, Ericsson, Liberty Mutual, State Farm, Texas Instruments, 7-Eleven, Intuit, Salesforce.

## Limits

- Scoring is keyword-based. It marks skills you match and gaps, and flags blockers (citizenship-only, clearance, PERM signals), but always read the posting.
- "Age" comes from each source's published date. Workday shows only "Posted N days ago" in search, so ages there are approximate.
