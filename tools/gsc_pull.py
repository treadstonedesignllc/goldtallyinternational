"""Pull Google Search Console data for www.goldtallyinternational.com into ops/data/gsc/.

Runs in GitHub Actions every 6 hours (.github/workflows/search-console.yml). Keyless: the workflow signs in
with Workload Identity Federation and acts as gsc-reader@gold-tally-search-console.iam.gserviceaccount.com
(a Restricted Search Console user). No key exists anywhere. Read-only scope.
Writes:
  ops/data/gsc/latest.json   everything from the latest pull (totals by day, top queries, pages, countries, devices, sitemaps,
                             queries shown with 2+ of our URLs, top 8 queries for each of the top 40 pages)
  ops/data/gsc/daily/YYYY-MM-DD.json   a copy of latest.json from each successful pull, one file per UTC day
                             (a later pull on the same day overwrites it, so each file holds that day's last pull)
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

import google.auth
from google.auth.transport.requests import AuthorizedSession
try:
    creds, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/webmasters.readonly"])
except Exception as e:
    write_latest({"status": "not_connected", "checked_at": now.strftime("%Y-%m-%dT%H:%MZ"),
                  "note": f"No Google sign-in available in this run ({type(e).__name__}). See ops/SEARCH_CONSOLE.md."})
    print("not connected"); sys.exit(0)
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
    # The API orders rows by clicks, then by name, so a 250-row request dropped the
    # biggest zero-click queries (A07, 13 Dec). Fetch all rows, keep the top 250 by impressions.
    top = lambda rows: sorted(rows, key=lambda r: (-r["impressions"], -r["clicks"]))[:250]
    q28 = top(query(today - dt.timedelta(days=28), today, ["query"], 25000))
    q7 = top(query(today - dt.timedelta(days=7), today, ["query"], 25000))
    q7prev = top(query(today - dt.timedelta(days=14), today - dt.timedelta(days=8), ["query"], 25000))
    # Pages: keep up to 1,000 (A24, 29 Dec). The 28 Dec 22:36Z pull hit 250 with 9 pages at
    # 1 impression, so pages beyond the cap were dropped and the indexing count read low.
    p28 = sorted(query(today - dt.timedelta(days=28), today, ["page"], 25000),
                 key=lambda r: (-r["impressions"], -r["clicks"]))[:1000]
    countries = top(query(today - dt.timedelta(days=28), today, ["country"], 300))
    devices = query(today - dt.timedelta(days=28), today, ["device"], 5)
    sm = s.get(f"{base}/sitemaps", timeout=60)
    sitemaps = sm.json().get("sitemap", []) if sm.status_code == 200 else [{"error": sm.status_code}]
    # Query by page (A31, 15 Dec): which of our URLs Google shows for each query, so cannibalisation
    # and owner-page decisions rest on data. Optional: a failure here never spoils the main pull.
    shared, page_q = [], {}
    try:
        qp = query(today - dt.timedelta(days=28), today, ["query", "page"], 25000)
        pages_per_q = {}
        for r in qp:
            pages_per_q.setdefault(r["query"], []).append(r)
        multi = [rs for rs in pages_per_q.values() if len(rs) > 1]
        multi.sort(key=lambda rs: -sum(r["impressions"] for r in rs))
        shared = [r for rs in multi for r in sorted(rs, key=lambda r: -r["impressions"])][:400]
        for pg in [p["page"] for p in p28[:40]]:
            page_q[pg] = sorted([r for r in qp if r["page"] == pg], key=lambda r: -r["impressions"])[:8]
    except SystemExit as e:
        shared = [{"error": str(e)[:200]}]
    # Who sees each top page (A31, 20 Dec): country and device per page, so a page with page-one
    # impressions and no clicks (BRL, USD, PHP) can be judged: real searchers in that country, or
    # desktop-only impressions that no title change will turn into clicks. Optional, like the above.
    page_cd = {}
    try:
        pcd = query(today - dt.timedelta(days=28), today, ["page", "country", "device"], 25000)
        for pg in [p["page"] for p in p28[:40]]:
            rs = [r for r in pcd if r["page"] == pg]
            by_c, by_d = {}, {}
            for r in rs:
                for key, agg in ((r["country"], by_c), (r["device"], by_d)):
                    a = agg.setdefault(key, {"clicks": 0, "impressions": 0})
                    a["clicks"] += r["clicks"]; a["impressions"] += r["impressions"]
            page_cd[pg] = {
                "countries": [{"country": k, **v} for k, v in sorted(by_c.items(), key=lambda kv: -kv[1]["impressions"])[:5]],
                "devices": [{"device": k, **v} for k, v in sorted(by_d.items(), key=lambda kv: -kv[1]["impressions"])],
            }
    except SystemExit as e:
        page_cd = {"error": str(e)[:200]}
except SystemExit as e:
    write_latest({"status": "error", "checked_at": now.strftime("%Y-%m-%dT%H:%MZ"), "error": str(e)})
    print(e); sys.exit(0)

def total(rows):
    c = sum(r["clicks"] for r in rows); i = sum(r["impressions"] for r in rows)
    return {"clicks": c, "impressions": i, "ctr": round(c / i, 4) if i else 0}

ok = {
    "status": "ok", "site": SITE, "checked_at": now.strftime("%Y-%m-%dT%H:%MZ"),
    "note": "Search Console data lags 1 to 3 days; the newest days are partial (dataState all).",
    "totals_last_28_days": total([d for d in by_day if d["date"] >= (today - dt.timedelta(days=28)).isoformat()]),
    "totals_last_7_days": total([d for d in by_day if d["date"] >= (today - dt.timedelta(days=7)).isoformat()]),
    "by_day": by_day, "top_queries_28d": q28, "queries_7d": q7, "queries_prev_7d": q7prev,
    "top_pages_28d": p28,
    "shared_queries_28d": shared, "page_top_queries_28d": page_q, "countries_28d": countries, "devices_28d": devices,
    "page_country_device_28d": page_cd, "sitemaps": sitemaps,
}
write_latest(ok)
# Dated copy of each successful pull (error and not_connected pulls never overwrite it).
(OUT / "daily").mkdir(exist_ok=True)
(OUT / "daily" / f"{now.date().isoformat()}.json").write_text(json.dumps(ok, indent=1, ensure_ascii=False) + "\n")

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
