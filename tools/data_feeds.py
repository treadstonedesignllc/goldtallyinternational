#!/usr/bin/env python3
"""Daily real-data feeds (CEO decision 120). Each feed runs only when its secret is set; otherwise it writes a
'not_connected' status so agents know why the file is empty. Keys come from GitHub secrets, never from files.
  BING_WMT_API_KEY -> ops/data/bing/latest.json (query stats, rank and traffic stats)
  CF_API_TOKEN     -> ops/data/cf/latest.json   (Cloudflare Web Analytics: visits, top pages, referrers, countries)
"""
import json, os, urllib.request, urllib.parse, datetime, pathlib

SITE = "https://www.goldtallyinternational.com/"
HOST = "www.goldtallyinternational.com"
CF_ACCOUNT = "e8de268fbe4ede148daca6c2dcecde25"
now = datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%MZ")


def write(folder, data):
    d = pathlib.Path("ops/data") / folder
    d.mkdir(parents=True, exist_ok=True)
    (d / "latest.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    (d / f"{now[:10]}.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")


def get(url, headers=None, body=None):
    req = urllib.request.Request(url, data=body, headers=headers or {})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())


def bing():
    key = os.environ.get("BING_WMT_API_KEY")
    if not key:
        return write("bing", {"status": "not_connected", "checked_at": now})
    out = {"status": "ok", "checked_at": now}
    base = "https://ssl.bing.com/webmaster/api.svc/json/"
    q = urllib.parse.urlencode({"siteUrl": SITE, "apikey": key})
    for name in ("GetQueryStats", "GetRankAndTrafficStats", "GetPageStats"):
        try:
            out[name] = get(base + name + "?" + q).get("d", [])
        except Exception as e:
            out[name] = {"error": str(e)[:200]}
    # Keyword volumes for the Tier 1 strategist (A52): seeds in ops/data/keyword-seeds.txt, one phrase per line.
    seeds = pathlib.Path("ops/data/keyword-seeds.txt")
    kw = {}
    if seeds.exists():
        end = datetime.date.today(); start = end - datetime.timedelta(days=90)
        for phrase in [l.strip() for l in seeds.read_text().splitlines() if l.strip() and not l.startswith("#")][:60]:
            for country in ("us", "gb", ""):
                qs = urllib.parse.urlencode({"q": phrase, "country": country, "language": "en-US",
                                             "startDate": start.isoformat(), "endDate": end.isoformat(), "apikey": key})
                try:
                    rows = get(base + "GetRelatedKeywords?" + qs).get("d", []) or []
                    kw.setdefault(phrase, {})[country or "all"] = [
                        {"query": r.get("Query"), "impressions": r.get("Impressions"), "broad": r.get("BroadImpressions")} for r in rows[:25]]
                except Exception as e:
                    kw.setdefault(phrase, {})[country or "all"] = {"error": str(e)[:160]}
    out["keywords"] = kw
    write("bing", out)


def cloudflare():
    tok = os.environ.get("CF_API_TOKEN")
    if not tok:
        return write("cf", {"status": "not_connected", "checked_at": now})
    since = (datetime.date.today() - datetime.timedelta(days=7)).isoformat()
    until = datetime.date.today().isoformat()
    def q(dim):
        return """{ viewer { accounts(filter:{accountTag:"%s"}) { rumPageloadEventsAdaptiveGroups(
          limit: 50, orderBy: [count_DESC],
          filter: { date_geq: "%s", date_leq: "%s", requestHost: "%s" }) { count sum { visits } dimensions { %s } } } } }""" % (
            CF_ACCOUNT, since, until, HOST, dim)
    out = {"status": "ok", "checked_at": now, "range": [since, until]}
    hdr = {"Authorization": "Bearer " + tok, "Content-Type": "application/json"}
    for label, dim in (("by_day", "date"), ("top_pages", "requestPath"), ("referrers", "refererHost"), ("countries", "countryName"), ("devices", "deviceType"), ("referrer_pages", "refererHost requestPath")):
        try:
            r = get("https://api.cloudflare.com/client/v4/graphql", hdr, json.dumps({"query": q(dim)}).encode())
            rows = r["data"]["viewer"]["accounts"][0]["rumPageloadEventsAdaptiveGroups"]
            out[label] = [{"key": " ".join(str(v) for v in x["dimensions"].values()), "pageviews": x["count"], "visits": x["sum"]["visits"]} for x in rows]
        except Exception as e:
            out[label] = {"error": str(e)[:200]}
    write("cf", out)


if __name__ == "__main__":
    bing()
    cloudflare()
