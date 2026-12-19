"""Collect social analytics from Postiz for the Social Media Growth Manager (A42).

Runs in GitHub Actions (.github/workflows/social-stats.yml) with the secret POSTIZ_API_KEY; agents never see the key.
Writes:
  ops/data/social/latest.json          channel metrics (7 and 30 days), per-reel metrics and per-pin metrics (image pins)
  ops/data/social/YYYY-MM-DD.json      the same, one file per Dhaka day (last run of the day wins)
  ops/data/social/history.csv          one row per channel per run: date, channel, metric, latest daily value, total
"""
import csv, json, os, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "ops" / "data" / "social"
OUT.mkdir(parents=True, exist_ok=True)
API = "https://api.postiz.com/public/v1"
KEY = os.environ.get("POSTIZ_API_KEY", "").strip()
DHAKA = timezone(timedelta(hours=6))
if not KEY:
    print("POSTIZ_API_KEY is not set; nothing to do."); sys.exit(0)
H = {"Authorization": KEY}


def get(path, **params):
    try:
        r = requests.get(API + path, headers=H, params=params, timeout=120)
        if r.status_code >= 300:
            return {"error": f"{r.status_code} {r.text[:200]}"}
        return r.json()
    except Exception as e:
        return {"error": str(e)[:200]}


def summary(metrics):
    """[{label, data:[{total,date}], percentageChange}] -> {label: {sum, last, change}}"""
    out = {}
    if not isinstance(metrics, list):
        return metrics
    for m in metrics:
        pts = m.get("data") or []
        vals = [float(p.get("total") or 0) for p in pts]
        out[m.get("label", "?")] = {"sum": sum(vals), "last": vals[-1] if vals else None,
                                    "change_pct": m.get("percentageChange"), "days": len(vals)}
    return out


now = datetime.now(DHAKA)
items = get("/integrations")
items = items if isinstance(items, list) else items.get("integrations", []) if isinstance(items, dict) else []
report = {"run_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "channels": {}, "reels": {}}
for it in items:
    kind = (it.get("identifier") or it.get("providerIdentifier") or "").lower()
    if kind not in ("youtube", "instagram-standalone", "instagram", "pinterest", "tiktok", "tiktok-business"):
        continue
    name = "instagram" if kind.startswith("instagram") else "tiktok" if kind.startswith("tiktok") else kind
    report["channels"][name] = {"id": it.get("id"), "name": it.get("name"),
                                "last_7_days": summary(get(f"/analytics/{it.get('id')}", date=7)),
                                "last_30_days": summary(get(f"/analytics/{it.get('id')}", date=30))}

# Per-reel metrics for everything posted through Postiz in the last 30 days.
ledger_path = ROOT / "ops" / "data" / "posted-reels.json"
ledger = json.loads(ledger_path.read_text()) if ledger_path.exists() else {}
for nn, row in ledger.items():
    when = datetime.strptime(row["scheduled_dhaka"], "%Y-%m-%d %H:%M").replace(tzinfo=DHAKA)
    if when > now or when < now - timedelta(days=30):
        continue
    stats = {}
    posts = []
    for key in ("postiz", "postiz_pinterest", "postiz_tiktok"):   # every platform's post ids for this reel
        res = row.get(key)
        got = res if isinstance(res, list) else (res.get("posts") if isinstance(res, dict) else None) or []
        posts += got if isinstance(got, list) else []
    for p in posts:
        pid = p.get("postId") or p.get("id")
        if not pid:
            continue
        stats[p.get("integration", pid)] = summary(get(f"/analytics/post/{pid}", date=30))
    report["reels"][nn] = {"title": row["title"], "posted_dhaka": row["scheduled_dhaka"], "stats": stats}

# Per-pin metrics for image pins scheduled by tools/pins.py in the last 14 days (A42, 19 Dec): impressions, saves and
# outbound clicks per pin, so pins and boards can be ranked. Only pins whose ledger row holds a Postiz post id.
report["pins"] = {}
pins_path = ROOT / "ops" / "data" / "pinned.json"
pinned = json.loads(pins_path.read_text()) if pins_path.exists() else {}
for key, row in pinned.items():
    res = row.get("postiz") if isinstance(row, dict) else None
    if not res:
        continue
    try:
        when = datetime.strptime(row["when_dhaka"], "%Y-%m-%d %H:%M").replace(tzinfo=DHAKA)
    except (KeyError, ValueError):
        continue
    if when > now or when < now - timedelta(days=14):
        continue
    got = res if isinstance(res, list) else (res.get("posts") if isinstance(res, dict) else None) or []
    for p in got if isinstance(got, list) else []:
        pid = p.get("postId") or p.get("id")
        if pid:
            report["pins"][key] = {"title": row.get("title"), "board": row.get("board"), "posted_dhaka": row["when_dhaka"],
                                   "stats": summary(get(f"/analytics/post/{pid}", date=30))}

text = json.dumps(report, indent=1, ensure_ascii=False) + "\n"
(OUT / "latest.json").write_text(text)
(OUT / f"{now:%Y-%m-%d}.json").write_text(text)
hist = OUT / "history.csv"
new = not hist.exists()
with hist.open("a", newline="") as f:
    w = csv.writer(f)
    if new:
        w.writerow(["run_utc", "channel", "metric", "last_day", "sum_7_days"])
    for ch, d in report["channels"].items():
        for label, v in (d["last_7_days"] or {}).items():
            if isinstance(v, dict):
                w.writerow([report["run_utc"], ch, label, v.get("last"), v.get("sum")])
print(json.dumps({k: list((v.get("last_7_days") or {}).keys()) if isinstance(v.get("last_7_days"), dict) else v.get("last_7_days")
                  for k, v in report["channels"].items()}, ensure_ascii=False))
print(f"reels with stats: {len(report['reels'])}, pins with stats: {len(report['pins'])}")
