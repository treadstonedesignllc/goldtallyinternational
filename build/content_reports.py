"""Daily gold market reports: one dated page per day from the archived market briefs,
plus a hub. Built from src/static/data/briefs/*.json (the market brief desk saves each run)."""
import glob, json, os, datetime
from html import escape as e
from registry import page, DOMAIN, BRAND, AUTHOR, ORG_REF

HERE = os.path.dirname(__file__)
FILES = sorted(glob.glob(os.path.join(HERE, "..", "src", "static", "data", "briefs", "*.json")))


def _label(s):
    for hi, name in ((-1.2, "Strong bearish"), (-0.4, "Bearish"), (0.4, "Neutral"), (1.2, "Bullish"), (9, "Strong bullish")):
        if s <= hi:
            return name


def _dir(s):
    return "bullish" if s > 0.4 else "bearish" if s < -0.4 else "neutral"


by_day = {}
for fp in FILES:
    try:
        b = json.load(open(fp, encoding="utf-8"))
    except Exception:
        continue
    day = b["updated"][:10]
    if day not in by_day or b["updated"] > by_day[day]["updated"]:
        by_day[day] = b
DAYS = sorted(by_day, reverse=True)


def long_date(day):
    d = datetime.date.fromisoformat(day)
    return f"{d.day} {d.strftime('%B %Y')}"


def report(day, b, prev_day, next_day):
    f = b["fundamental"]["score"]
    factors = "".join(f'<li><span class="sx-pill sx-{x["direction"]}">{x["direction"].capitalize()}</span> <b>{e(x["name"])}.</b> {e(x["detail"])} <a href="{e(x["source"]["url"])}" rel="noopener nofollow" target="_blank">Source</a></li>' for x in b["factors"])
    news = "".join(f'<li><b>{e(x["title"])}</b> ({e(x["source"])}, {x["date"]}). {e(x["why"])} <a href="{e(x["url"])}" rel="noopener nofollow" target="_blank">Read</a></li>' for x in b["news"])
    cal = "".join(f'<li><b>{e(x["event"])}</b>, {x["when"][:16].replace("T", " ")} UTC. {e(x["why"])}</li>' for x in b.get("calendar", []))
    watch = "".join(f"<li>{e(x)}</li>" for x in b.get("watch", []))
    nav = ""
    if prev_day:
        nav += f'<a class="btn btn-line" href="/gold-market-report/{prev_day}/">Previous: {long_date(prev_day)}</a> '
    if next_day:
        nav += f'<a class="btn btn-line" href="/gold-market-report/{next_day}/">Next: {long_date(next_day)}</a>'
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>Gold price on {long_date(day)}: market report</h1>
<p class="lede">{e(b["headline"])}</p>
<p class="mt1"><span class="sx-pill sx-{_dir(f)}">Fundamental reading: {_label(f)} ({f:+.2f})</span></p></div></div></section>
<section class="band"><div class="wrap layout"><article class="prose">
<p><strong>{e(b["price_note"])}</strong></p>
<p>{e(b["summary"])}</p>
<h2>What moved gold</h2><ul>{factors}</ul>
<h2>The news behind it</h2><ul>{news}</ul>
{f"<h2>Events ahead</h2><ul>{cal}</ul>" if cal else ""}
{f"<h2>What to watch</h2><ul>{watch}</ul>" if watch else ""}
<h2>Today's live reading</h2>
<p>This report records the market brief published on {long_date(day)} by the {BRAND} analysis desk. For the live technical reading, the current brief and countdowns to the next events, open the <a href="/gold-market-signal/">Gold Market Signal</a>. For prices in your currency, see the <a href="/gold-price/">live gold price</a>, and browse <a href="/gold-market-report/">all daily reports</a> or the weekly recap in <a href="/newsletter/">The Weekly Gold Tally</a>.</p>
<p class="callout">This report describes market conditions on the day it was written. It is not investment advice and does not predict prices or tell anyone to buy or sell.</p>
<p class="mt2">{nav}</p>
</article><aside class="aside"><div class="card"><h2>Live tools</h2><ul><li><a href="/gold-market-signal/">Gold Market Signal</a></li><li><a href="/my-gold/">My Gold Vault</a></li><li><a href="/gold-price/">Live gold price</a></li></ul></div></aside></div></section>'''
    # A34 (14 Dec): every report was titled "Gold market report, <date>"; searchers type "gold price / gold rate <date>"
    # (latest.json: "gold rate 9 december 2026" at 7.8). Title, H1 and the first paragraph now answer that query with the
    # dated, sourced price sentence; the date keeps each title unique. Reports never take "today" (owned by /gold-price/).
    title = f"Gold Price on {long_date(day)}: Daily Market Report"
    desc = b["headline"] + ". Rates, the dollar, central banks and the news that moved gold."
    # Measure the escaped length, as build.py writes it (an apostrophe becomes &#x27;). Never cut mid-word (A14 fix, A05 escape fix).
    _esc_len = lambda t: len(__import__("html").escape(t))
    if _esc_len(desc) > 158:
        desc = b["headline"] + "."
        while _esc_len(desc) > 158 and " " in desc:
            desc = desc[:-1].rsplit(" ", 1)[0] + "."
    schema = [{"@context": "https://schema.org", "@type": "NewsArticle", "headline": title, "description": b["headline"], "datePublished": b["updated"], "dateModified": b["updated"],
               "url": f"{DOMAIN}/gold-market-report/{day}/", "author": {"@type": "Organization", "name": AUTHOR, "url": DOMAIN + "/editorial-policy/", "parentOrganization": {"@id": ORG_REF["@id"]}},
               "publisher": ORG_REF}]
    page(f"/gold-market-report/{day}/", title, desc, body, schema=schema,
         crumbs=[("/gold-market-report/", "Daily reports"), (None, long_date(day))], nav="signal", og_type="article", priority="0.7")
    import registry as _r
    _r.PAGES[-1]["lastmod"] = day


for i, day in enumerate(DAYS):
    report(day, by_day[day], DAYS[i + 1] if i + 1 < len(DAYS) else None, DAYS[i - 1] if i > 0 else None)

rows = "".join(f'<li><a href="/gold-market-report/{d}/"><time datetime="{d}">{long_date(d)}</time><b>{e(by_day[d]["headline"])}</b>'
               f'<span class="sx-pill sx-{_dir(by_day[d]["fundamental"]["score"])}">{_label(by_day[d]["fundamental"]["score"])}</span></a></li>' for d in DAYS)
page("/gold-market-report/", "Daily gold market reports: what moved gold each day",
     "A dated archive of the daily gold market report: interest rates, the dollar, central banks, economic data and the news that moved gold, with sources.",
     f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>Daily gold market reports</h1><p class="lede">One report for every trading day: what moved gold, the news behind it and the events ahead, from the {BRAND} analysis desk. For the live reading, open the <a href="/gold-market-signal/">Gold Market Signal</a>. For a weekly recap with sources, read <a href="/newsletter/">The Weekly Gold Tally</a> archive.</p></div></div></section>
<section class="band"><div class="wrap narrow"><ul class="rep-list">{rows}</ul></div></section>''',
     crumbs=[(None, "Daily reports")], nav="signal", priority="0.8")
if DAYS:
    import registry as _r
    _r.PAGES[-1]["lastmod"] = DAYS[0]
