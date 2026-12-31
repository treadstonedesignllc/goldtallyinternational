"""One-off keyword research with Bing Webmaster Tools (GetRelatedKeywords, 90 days).
Usage: python tools/keyword_research.py <seeds.txt> <out.json>. Needs BING_WMT_API_KEY."""
import os, sys, json, datetime, urllib.parse, urllib.request, time
key = os.environ["BING_WMT_API_KEY"]
seeds = [l.strip() for l in open(sys.argv[1]) if l.strip() and not l.startswith("#")][:80]
end = datetime.date.today(); start = end - datetime.timedelta(days=90)
base = "https://ssl.bing.com/webmaster/api.svc/json/GetRelatedKeywords?"
out = {"checked_at": datetime.datetime.utcnow().isoformat(timespec="minutes") + "Z", "days": 90, "keywords": {}}
for p in seeds:
    for c in ("us", "gb"):
        qs = urllib.parse.urlencode({"q": p, "country": c, "language": "en-US", "startDate": start.isoformat(), "endDate": end.isoformat(), "apikey": key})
        try:
            rows = json.load(urllib.request.urlopen(base + qs, timeout=30)).get("d", []) or []
            out["keywords"].setdefault(p, {})[c] = [{"q": r.get("Query"), "imp": r.get("Impressions")} for r in rows[:30]]
        except Exception as e:
            out["keywords"].setdefault(p, {})[c] = {"error": str(e)[:120]}
        time.sleep(0.3)
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
