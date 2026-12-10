"""Pull Google Search Console data for www.goldtallyinternational.com into ops/data/gsc/.

Runs in GitHub Actions every 6 hours (.github/workflows/search-console.yml). The key lives only in the
GitHub secret GSC_SERVICE_ACCOUNT_JSON; agents never see or handle it. Read-only scope.
Writes:
  ops/data/gsc/latest.json   everything from the latest pull (totals by day, top queries, pages, countries, devices, sitemaps)
  ops/data/gsc/history.csv   one row per day: date, clicks, impressions, ctr, position (kept forever)
"""
import csv, datetime as dt, json, os, sys
from pathlib import Path

SITE = "https://www.goldtallyinternational.com/"
OUT = Path(__file__).resolve().parent.parent / "ops" / "data" / "gsc"
OUT.mkdir(parents=True, exist_ok=True)
now = dt.datetime.now(dt.timezone.utc)

def write_latest(obj):
    (OUT / "latest.json").write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n")

raw = os.environ.get("GSC_SERVICE_ACCOUNT_JSON", "").strip()
if not raw:
    write_latest({"status": "not_connected", "checked_at": now.strftime("%Y-%m-%dT%H:%MZ"),
                  "note": "Search Console is not connected yet: the GitHub secret GSC_SERVICE_ACCOUNT_JSON is missing. See ops/SEARCH_CONSOLE.md."})
    print("not connected"); sys.exit(0)

from google.oauth2 import service_account
from google.auth.transport.requests import AuthorizedSession

creds = service_account.Credentials.from_service_account_info(
    json.loads(raw), scopes=["https://www.googleapis.com/auth/webmasters.readonly"])
s = AuthorizedSession(creds)
enc = "https%3A%2F%2Fwww.goldtallyinternational.com%2F"
base = f"https://www.googleapis.com/webmasters/v3/sites/{enc}"

def query(start, end, dims, limit=100):
    r = s.post(f"{base}/searchAnalytics/query", json={
        "startDate": start.isoformat(), "endDate": end.isoformat(), "dimensions": dims,
        "rowLimit": limit, "dataState": "all"}, timeout=60)
    if r.status_code != 200:
        raise SystemExit(f"Search Console error {r.status_code}: {r.text[:300]}")
    rows = r.json().get("rows", [])
    return [{**{d: k for d, k in zip(dims, row.get("keys", []))},
             "clicks": row["clicks"], "impressions": row["impressions"],
             "ctr": round(row["ctr"], 4), "position": round(row["position"], 1)} for row in rows]

today = now.date()
try:
    by_day = query(today - dt.timedelta(days=35), today, ["date"], 100)
    q28 = query(today - dt.timedelta(days=28), today, ["query"], 250)
    q7 = query(today - dt.timedelta(days=7), today, ["query"], 250)
    q7prev = query(today - dt.timedelta(days=14), today - dt.timedelta(days=8), ["query"], 250)
    p28 = query(today - dt.timedelta(days=28), today, ["page"], 250)
    countries = query(today - dt.timedelta(days=28), today, ["country"], 30)
    devices = query(today - dt.timedelta(days=28), today, ["device"], 5)
    sm = s.get(f"{base}/sitemaps", timeout=60)
    sitemaps = sm.json().get("sitemap", []) if sm.status_code == 200 else [{"error": sm.status_code}]
except SystemExit as e:
    write_latest({"status": "error", "checked_at": now.strftime("%Y-%m-%dT%H:%MZ"), "error": str(e)})
    print(e); sys.exit(0)

def total(rows):
    c = sum(r["clicks"] for r in rows); i = sum(r["impressions"] for r in rows)
    return {"clicks": c, "impressions": i, "ctr": round(c / i, 4) if i else 0}

write_latest({
    "status": "ok", "site": SITE, "checked_at": now.strftime("%Y-%m-%dT%H:%MZ"),
    "note": "Search Console data lags 1 to 3 days; the newest days are partial (dataState all).",
    "totals_last_28_days": total([d for d in by_day if d["date"] >= (today - dt.timedelta(days=28)).isoformat()]),
    "totals_last_7_days": total([d for d in by_day if d["date"] >= (today - dt.timedelta(days=7)).isoformat()]),
    "by_day": by_day, "top_queries_28d": q28, "queries_7d": q7, "queries_prev_7d": q7prev,
    "top_pages_28d": p28, "countries_28d": countries, "devices_28d": devices, "sitemaps": sitemaps,
})

hist = OUT / "history.csv"
rows = {}
if hist.exists():
    with hist.open() as f:
        for r in csv.DictReader(f):
            rows[r["date"]] = r
for d in by_day:
    rows[d["date"]] = {"date": d["date"], "clicks": d["clicks"], "impressions": d["impressions"],
                       "ctr": d["ctr"], "position": d["position"]}
with hist.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["date", "clicks", "impressions", "ctr", "position"])
    w.writeheader()
    for k in sorted(rows):
        w.writerow(rows[k])
print("ok", len(by_day), "days")
