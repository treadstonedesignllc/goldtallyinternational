"""Read-only URL Inspection for a short watch list (A34, 23 Dec 2026, task 202612230246 from A32).

Runs inside the Search Console workflow (.github/workflows/search-console.yml) after gsc_pull.py, with the same keyless
robot account (gsc-reader, Restricted user) and the read-only scope. It only reads Google's index status; it never asks
Google to index anything and changes no setting. At most once per UTC day (the first pull of the day); later pulls skip.

URL list: ops/data/gsc/inspect-urls.txt (one site path per line, # for comments; at most 40, the API allows 2,000 a day).
Writes:
  ops/data/gsc/inspection.json          latest result per URL: coverageState, indexingState, verdict, googleCanonical,
                                        userCanonical, lastCrawlTime, crawledAs, robotsTxtState, pageFetchState, sitemap
  ops/data/gsc/inspection-history.csv   one row per URL per day (kept), to see when a page moves into the index
Never fails the workflow: any error is written into inspection.json and the script exits 0.
"""
import csv, datetime as dt, json, sys
from pathlib import Path

SITE = "https://www.goldtallyinternational.com/"
OUT = Path(__file__).resolve().parent.parent / "ops" / "data" / "gsc"
LIST = OUT / "inspect-urls.txt"
JS = OUT / "inspection.json"
HIST = OUT / "inspection-history.csv"
FIELDS = ["date", "url", "verdict", "coverageState", "indexingState", "googleCanonical", "lastCrawlTime"]
now = dt.datetime.now(dt.timezone.utc)
today = now.date().isoformat()


def done(obj, msg):
    JS.write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n")
    print(msg)
    sys.exit(0)


paths = [l.split("#")[0].strip() for l in LIST.read_text().splitlines()] if LIST.exists() else []
paths = [p for p in paths if p.startswith("/")][:40]
if not paths:
    print("inspection: no URLs"); sys.exit(0)

# Skip when today's run already covered every listed URL. A URL added to the list later in the day
# triggers one more run at the next pull (A34, 24 Dec), so a same-day watch-list request is not lost.
if "--force" not in sys.argv and JS.exists():
    try:
        prev = json.loads(JS.read_text())
        seen = {r.get("url") for r in prev.get("results", [])}
        if prev.get("checked_at", "")[:10] == today and prev.get("status") == "ok" and set(paths) <= seen:
            print("inspection: already ran today"); sys.exit(0)
    except ValueError:
        pass

try:
    import google.auth
    from google.auth.transport.requests import AuthorizedSession
    creds, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/webmasters.readonly"])
    s = AuthorizedSession(creds)
except Exception as e:  # no sign-in in this run (local test)
    print(f"inspection: not connected ({type(e).__name__})"); sys.exit(0)

results, errors = [], []
for p in paths:
    url = SITE.rstrip("/") + p
    try:
        r = s.post("https://searchconsole.googleapis.com/v1/urlInspection/index:inspect",
                   json={"inspectionUrl": url, "siteUrl": SITE, "languageCode": "en-US"}, timeout=60)
    except Exception as e:
        errors.append({"url": p, "error": type(e).__name__}); continue
    if r.status_code != 200:
        errors.append({"url": p, "error": r.status_code, "text": r.text[:200]})
        if r.status_code in (401, 403, 429):
            break  # no permission or quota: the rest will fail the same way
        continue
    ir = r.json().get("inspectionResult", {}).get("indexStatusResult", {})
    results.append({"url": p, "verdict": ir.get("verdict"), "coverageState": ir.get("coverageState"),
                    "indexingState": ir.get("indexingState"), "googleCanonical": ir.get("googleCanonical"),
                    "userCanonical": ir.get("userCanonical"), "lastCrawlTime": ir.get("lastCrawlTime"),
                    "crawledAs": ir.get("crawledAs"), "robotsTxtState": ir.get("robotsTxtState"),
                    "pageFetchState": ir.get("pageFetchState"), "sitemap": ir.get("sitemap")})

obj = {"status": "ok" if results else "error", "checked_at": now.strftime("%Y-%m-%dT%H:%MZ"),
       "note": "Read-only URL Inspection (index status only). List: ops/data/gsc/inspect-urls.txt.",
       "results": results, "errors": errors}
if results:
    rows = {}
    if HIST.exists():
        with HIST.open() as f:
            for r in csv.DictReader(f):
                rows[(r["date"], r["url"])] = r
    for r in results:
        rows[(today, r["url"])] = {"date": today, **{k: r.get(k) or "" for k in FIELDS[1:]}}
    with HIST.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for k in sorted(rows):
            w.writerow(rows[k])
done(obj, f"inspection: {len(results)} ok, {len(errors)} errors")
