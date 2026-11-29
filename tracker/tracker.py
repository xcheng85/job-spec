#!/usr/bin/env python3
"""Target-company job tracker.

Pulls postings from public job-board APIs (Greenhouse, Ashby, Lever, Workday career sites)
for the companies in companies.json, keeps roles near Plano, TX (≈25 mi) that are onsite/hybrid
and posted in the last N days, scores them against the candidate profile, and writes a
markdown report.

Usage:  python3 tracker/tracker.py [--days 30] [--out jobs-tracker.md] [--only "Name,Name"]
Stdlib only. Requests are sequential with backoff to respect rate limits.
"""
import argparse, datetime as dt, html, json, pathlib, re, sys, time, urllib.error, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
UA = "Mozilla/5.0 (X11; Linux x86_64) job-tracker/0.1"

# ---- location: DFW cities within ~25 miles of Plano -------------------------------------------
NEAR = ["plano", "frisco", "richardson", "allen", "mckinney", "dallas", "irving", "las colinas", "coppell",
        "addison", "lewisville", "farmers branch", "carrollton", "garland", "prosper", "the colony",
        "flower mound", "dfw", "dallas-fort worth", "dallas/fort worth", "wylie", "murphy", "rockwall"]
NEAR_RE = re.compile(r"\b(" + "|".join(re.escape(c) for c in NEAR) + r")\b", re.I)
FAR_FW = re.compile(r"fort worth|westlake|southlake|arlington|denton", re.I)  # outside 25 mi

# ---- title filters --------------------------------------------------------------------------
TITLE_KEEP = re.compile(r"engineer|architect|developer|\bsre\b|reliability|platform|infrastructure|devops|mlops|"
                        r"\bai\b|machine learning|\bml\b|llm|agent|inference|forward deploy", re.I)
TITLE_DROP = re.compile(r"\bintern\b|internship|junior|\bjr\b|associate|new grad|university|apprentice|"
                        r"sales|account exec|recruit|marketing|designer|\banalyst\b|technician|accountant|"
                        r"counsel|attorney|nurse|clinical|mechanic|electrical|hardware|firmware|embedded|"
                        r"salesforce developer|servicenow|mainframe|cobol|\.net|\bc#|\bios\b|android|"
                        r"customer success|support specialist|solutions consultant|program manager|product manager|"
                        r"\b(engineer|developer|software engineer) i\b|\bi$", re.I)

# ---- profile scoring (Staff SWE: Go/C++/Py/TS, K8s/AKS, Terraform/Helm/Argo, OTel, kagent+MCP) ---
POS = {"k8s": (r"kubernetes|\bk8s\b|\baks\b|\beks\b|\bgke\b|openshift", 3),
       "go": (r"\bgolang\b|\bGo\b(?! to| live| beyond| above| further| deep| -to)", 3),
       "c++": (r"c\+\+", 2), "python": (r"\bpython\b", 1), "ts/angular": (r"typescript|angular|node\.?js", 1),
       "azure": (r"\bazure\b", 2), "gcp": (r"\bgcp\b|google cloud", 1),
       "terraform": (r"terraform|infrastructure as code|\biac\b", 2), "helm/argo": (r"\bhelm\b|argo ?cd|gitops", 2),
       "obs": (r"prometheus|grafana|opentelemetry|\botel\b|\bloki\b", 2), "distsys": (r"distributed system", 2),
       "pg/redis/mq": (r"postgres|redis|kafka|rabbitmq|message queue", 1), "agents": (r"\bagent(ic|s)?\b", 2),
       "llm": (r"\bllms?\b|generative ai|genai|large language", 2), "mcp": (r"\bmcp\b|model context protocol", 3),
       "serving": (r"vllm|kserve|model serving|inference|triton", 2), "mlops": (r"mlops|llmops", 1),
       "sre/platform": (r"site reliability|\bsre\b|platform engineering|developer platform|internal developer", 2),
       "fastapi": (r"fastapi", 1)}
NEG = {"java": (r"\bjava\b(?!script)", 2), "spring": (r"spring boot", 2), "aws": (r"\baws\b|amazon web services", 1),
       "react": (r"\breact\b", 1), ".net": (r"\.net\b|\bc#", 3), "databricks": (r"databricks|\bspark\b", 1),
       "pytorch": (r"pytorch|tensorflow", 1), "ruby": (r"\bruby\b|ruby on rails", 2)}
BLOCK = {"citizen-only": r"u\.?s\.? citizen(ship)? (is )?required|must be (a )?u\.?s\.? citizen|citizenship is required|"
                         r"only u\.?s\.? citizens|requires u\.?s\.? citizenship",
         "clearance": r"(active|current|obtain|maintain)[^.]{0,40}(secret|ts/sci|top secret|security) clearance",
         "perm?": r"foreign (education )?equivalent|or closely related occupation|#li-dni"}


# ---- http helpers ----------------------------------------------------------------------------
def http(url, body=None, tries=4, pause=1.0):
    for k in range(tries):
        try:
            hdr = {"User-Agent": UA, "Accept": "application/json"}
            data = None
            if body is not None:
                data = json.dumps(body).encode()
                hdr["Content-Type"] = "application/json"
            with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=hdr), timeout=30) as r:
                out = json.loads(r.read())
            time.sleep(pause)
            return out
        except urllib.error.HTTPError as e:
            if e.code in (429, 503):
                wait = 20 * (k + 1)
                print(f"   {e.code} → waiting {wait}s", file=sys.stderr)
                time.sleep(wait)
                continue
            print(f"   HTTP {e.code} {url[:90]}", file=sys.stderr)
            return None
        except Exception as e:
            print(f"   ERR {e} {url[:90]}", file=sys.stderr)
            time.sleep(2)
    return None


def plain(s):
    s = html.unescape(s or "")
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def iso_days(ts):
    if not ts:
        return None
    try:
        if isinstance(ts, (int, float)):
            d = dt.datetime.fromtimestamp(ts / 1000, dt.timezone.utc)
        else:
            d = dt.datetime.fromisoformat(ts.replace("Z", "+00:00"))
            if d.tzinfo is None:
                d = d.replace(tzinfo=dt.timezone.utc)
        return (dt.datetime.now(dt.timezone.utc) - d).days
    except Exception:
        return None


# ---- sources ---------------------------------------------------------------------------------
def from_greenhouse(co):
    r = http(f"https://boards-api.greenhouse.io/v1/boards/{co['token']}/jobs?content=true")
    for j in (r or {}).get("jobs", []):
        locs = [j.get("location", {}).get("name", "")] + [o.get("name", "") for o in j.get("offices", [])]
        yield dict(title=j.get("title", ""), url=j.get("absolute_url", ""), locations=[l for l in locs if l],
                   days=iso_days(j.get("first_published") or j.get("updated_at")), workplace="",
                   desc=plain(j.get("content", "")), pay="")


def from_ashby(co):
    r = http(f"https://api.ashbyhq.com/posting-api/job-board/{co['token']}?includeCompensation=true")
    for j in (r or {}).get("jobs", []):
        locs = [j.get("location", "")] + [s.get("location", "") for s in j.get("secondaryLocations", []) or []]
        addr = (j.get("address") or {}).get("postalAddress") or {}
        if addr.get("addressLocality"):
            locs.append(f"{addr.get('addressLocality')}, {addr.get('addressRegion', '')}")
        comp = (j.get("compensation") or {}).get("compensationTierSummary") or ""
        yield dict(title=j.get("title", ""), url=j.get("jobUrl", ""), locations=[l for l in locs if l],
                   days=iso_days(j.get("publishedAt")), workplace=j.get("workplaceType") or "",
                   desc=j.get("descriptionPlain") or plain(j.get("descriptionHtml", "")), pay=comp)


def from_lever(co):
    r = http(f"https://api.lever.co/v0/postings/{co['token']}?mode=json")
    for j in r or []:
        cats = j.get("categories") or {}
        locs = [cats.get("location", "")] + (cats.get("allLocations") or [])
        lists = " ".join(f"{x.get('text', '')} {plain(x.get('content', ''))}" for x in j.get("lists", []))
        yield dict(title=j.get("text", ""), url=j.get("hostedUrl", ""), locations=[l for l in locs if l],
                   days=iso_days(j.get("createdAt")), workplace=j.get("workplaceType") or "",
                   desc=(j.get("descriptionPlain") or "") + " " + lists, pay="")


WD_QUERIES = ["kubernetes", "platform engineer", "site reliability", "staff software engineer",
              "principal engineer", "AI engineer", "agentic", "machine learning engineer", "cloud engineer"]


def wd_posted_days(s):
    s = (s or "").lower()
    if "today" in s:
        return 0
    if "yesterday" in s:
        return 1
    m = re.search(r"(\d+)\+? days", s)
    return int(m.group(1)) + (1 if "+" in s else 0) if m else None


def from_workday(co, days):
    tenant, wd, site = co["token"].split("/")
    base = f"https://{tenant}.{wd}.myworkdayjobs.com/wday/cxs/{tenant}/{site}"
    seen = {}
    for q in WD_QUERIES:
        for off in range(0, 60, 20):
            r = http(f"{base}/jobs", {"appliedFacets": {}, "limit": 20, "offset": off, "searchText": q}, pause=1.5)
            posts = (r or {}).get("jobPostings", [])
            for p in posts:
                path = p.get("externalPath")
                if not path or path in seen:
                    continue
                d = wd_posted_days(p.get("postedOn"))
                loc = p.get("locationsText", "")
                multi = re.search(r"\d+ locations", loc, re.I)
                if d is not None and d > days:
                    continue
                if not multi and not NEAR_RE.search(loc):
                    continue
                if not TITLE_KEEP.search(p.get("title", "")) or TITLE_DROP.search(p.get("title", "")):
                    continue
                seen[path] = p
            if len(posts) < 20:
                break
    for path, p in seen.items():
        r = http(f"{base}{path}", pause=1.5)
        info = (r or {}).get("jobPostingInfo", {})
        locs = [info.get("location", "")] + (info.get("additionalLocations") or [])
        yield dict(title=info.get("title") or p.get("title", ""),
                   url=info.get("externalUrl") or f"https://{tenant}.{wd}.myworkdayjobs.com/{site}{path}",
                   locations=[l for l in locs if l], days=iso_days(info.get("startDate")) if info.get("startDate") else wd_posted_days(p.get("postedOn")),
                   workplace=info.get("remoteType") or "", desc=plain(info.get("jobDescription", "")), pay="")


# ---- filter + score --------------------------------------------------------------------------
def near(locs):
    hits = [l for l in locs if NEAR_RE.search(l) and not FAR_FW.search(l.split(",")[0])]
    return hits


def remote_only(job):
    w = (job["workplace"] or "").lower()
    if w in ("remote",):
        return True
    return False


def score(job):
    d = job["desc"]
    pos = [k for k, (p, w) in POS.items() if re.search(p, d, 0 if k == "go" else re.I)]
    neg = [k for k, (p, w) in NEG.items() if re.search(p, d, re.I)]
    blk = [k for k, p in BLOCK.items() if re.search(p, d, re.I)]
    s = sum(POS[k][1] for k in pos) - sum(NEG[k][1] for k in neg)
    pay = job.get("pay") or ""
    if not pay:
        m = re.search(r"\$\s?\d{2,3}(?:,\d{3})+(?:\.\d+)?\s*(?:-|–|to)\s*\$?\s?\d{2,3}(?:,\d{3})+", d)
        pay = m.group(0) if m else ""
    m = re.search(r"(\d{1,2})\+?\s*(?:or more\s*)?years", d, re.I)
    return dict(score=s, pos=pos, neg=neg, blk=blk, pay=pay, yrs=m.group(1) if m else "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=30)
    ap.add_argument("--out", default=str(HERE.parent / "jobs-tracker.md"))
    ap.add_argument("--only", default="")
    ap.add_argument("--cache", default=str(HERE / "last_run.json"))
    a = ap.parse_args()

    cos = json.load(open(HERE / "companies.json"))["companies"]
    if a.only:
        want = {x.strip().lower() for x in a.only.split(",")}
        cos = [c for c in cos if c["name"].lower() in want]

    results, stats = [], []
    for co in cos:
        print(f"[{co['ats']}] {co['name']}", file=sys.stderr)
        src = {"greenhouse": from_greenhouse, "ashby": from_ashby, "lever": from_lever}.get(co["ats"])
        it = src(co) if src else from_workday(co, a.days)
        n_all = n_keep = 0
        for j in it:
            n_all += 1
            nl = near(j["locations"])
            if not nl or remote_only(j):
                continue
            if j["days"] is not None and j["days"] > a.days:
                continue
            if not TITLE_KEEP.search(j["title"]) or TITLE_DROP.search(j["title"]):
                continue
            j.update(score(j))
            j["company"], j["near"] = co["name"], nl
            results.append(j)
            n_keep += 1
        stats.append((co["name"], co["ats"], n_all, n_keep))
        print(f"   kept {n_keep}", file=sys.stderr)

    json.dump(results, open(a.cache, "w"), indent=1)
    write_report(results, stats, a)
    print(f"wrote {a.out} ({len(results)} roles)", file=sys.stderr)


def write_report(rows, stats, a):
    rows = sorted(rows, key=lambda r: (-r["score"], r["days"] if r["days"] is not None else 99))
    ok = [r for r in rows if "citizen-only" not in r["blk"] and "clearance" not in r["blk"]]
    blocked = [r for r in rows if r not in ok]

    def line(r):
        flags = (" ⚠️ " + ", ".join(r["blk"])) if r["blk"] else ""
        cities = sorted({m.group(0).title() for l in r["near"] for m in NEAR_RE.finditer(l)})
        others = len(r["locations"]) - len(r["near"])
        loc = "/".join(cities) + (f" (+{others} other)" if others > 0 else "")
        wp = f" · {r['workplace']}" if r["workplace"] else ""
        age = f"{r['days']}d" if r["days"] is not None else "?"
        return (f"| {r['score']} | {r['company']} – [{r['title']}]({r['url']}){flags} | {loc}{wp} | {r['pay'] or 'n/l'} | "
                f"{', '.join(r['pos'])} | {', '.join(r['neg'])} | {age} |")

    hdr = "| Score | Company – Role | Location | Pay | Matches | Gaps | Age |\n|---|---|---|---|---|---|---|"
    tiers = [("Strong fit (score ≥ 12)", [r for r in ok if r["score"] >= 12]),
             ("Good fit (score 7–11)", [r for r in ok if 7 <= r["score"] < 12]),
             ("Possible fit (score 3–6)", [r for r in ok if 3 <= r["score"] < 7])]
    out = [f"# Target-Company Job Tracker: Plano, TX (~25 mi), Onsite/Hybrid, Past {a.days} Days", "",
           f"> Generated {dt.date.today()} by [`tracker/tracker.py`](tracker/tracker.py) from the public job-board APIs "
           f"(Greenhouse, Ashby, Lever, Workday career sites) of the companies in [`tracker/companies.json`](tracker/companies.json).",
           "> Score = matched profile skills (K8s, Go, Azure, Terraform/Helm/Argo, OTel, agents/MCP, serving…) minus gaps "
           "(Java/Spring, AWS, .NET, React…). Keyword-based: read the posting before applying.",
           "> Rerun: `python3 tracker/tracker.py` (about 10–20 minutes; Workday is rate-limited).", ""]
    for name, rs in tiers:
        out += [f"## {name}: {len(rs)}", "", hdr] + [line(r) for r in rs] + [""]
    if blocked:
        out += [f"## Blocked: citizenship or clearance required ({len(blocked)})", "", hdr] + [line(r) for r in blocked] + [""]
    out += ["## Coverage", "", "| Company | ATS | Postings scanned | Kept |", "|---|---|---|---|"]
    out += [f"| {n} | {s} | {t} | {k} |" for n, s, t, k in stats]
    pathlib.Path(a.out).write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
