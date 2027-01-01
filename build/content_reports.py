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

# A33 (15 Dec): searchers of a dated report want that day's price by karat ("gold rate 9 december 2026" at 7.8).
# Each report prints the xaus.com daily close for its own day as a per gram table. gold-closes.json keeps only
# 45 closes, so closes since 1 Dec 2026 are kept in report-closes.json and never dropped (the table stays).
_DATA = os.path.join(HERE, "..", "src", "static", "data")
_ARCH = os.path.join(_DATA, "report-closes.json")
OZT_G, TOLA_G = 31.1034768, 11.6638
try:
    CLOSES = json.load(open(_ARCH, encoding="utf-8")).get("closes", {})
except Exception:
    CLOSES = {}
try:
    _gc = json.load(open(os.path.join(_DATA, "gold-closes.json"), encoding="utf-8"))
    _new = {p["d"]: float(p["c"]) for p in _gc.get("points", []) if p.get("d", "") >= "2026-12-01" and 500 < float(p.get("c", 0)) < 50000}
except Exception:
    _new = {}
if any(CLOSES.get(k) != v for k, v in _new.items()):
    CLOSES.update(_new)
    with open(_ARCH, "w", encoding="utf-8") as _f:
        json.dump({"source": "xaus.com", "source_url": "https://xaus.com/api/v1/history", "unit": "USD per troy ounce, daily close",
                   "note": "Daily closes since 1 Dec 2026, kept for the daily market reports; filled from gold-closes.json by build/content_reports.py",
                   "closes": dict(sorted(CLOSES.items()))}, _f, indent=1)
        _f.write("\n")


def karat_table(day):
    """Per gram, per 10 g and per tola USD value by karat from the day's close; empty when no close is known."""
    c = CLOSES.get(day)
    if not c:
        return ""
    prev = [d for d in sorted(CLOSES) if d < day]
    move = ""
    if prev:
        pc = CLOSES[prev[-1]]
        ch = (c - pc) / pc * 100
        move = f" That was {'up' if ch >= 0 else 'down'} {abs(ch):.1f}% from the {long_date(prev[-1])} close of ${pc:,.2f}."
    rows = ""
    for k, pur, mark in ((24, 1.0, "999"), (22, 0.9167, "916"), (21, 0.875, "875"), (18, 0.75, "750"), (14, 0.585, "585")):
        g = c / OZT_G * pur
        rows += f'<tr><th scope="row">{k}K ({mark})</th><td>${g:,.2f}</td><td>${g * 10:,.2f}</td><td>${g * TOLA_G:,.2f}</td></tr>'
    g24, g22 = c / OZT_G, c / OZT_G * 0.9167
    return (f'<h2>Gold price per gram on {long_date(day)}, by karat</h2>'
            f'<p><strong>Gold closed at ${c:,.2f} per troy ounce on {long_date(day)}, which is ${g24:,.2f} per gram of 24K gold and ${g22:,.2f} per gram of 22K gold.</strong>{move} '
            f'The close is the xaus.com daily close in US dollars, so it can differ from the intraday price quoted above.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption class="sr">Gold value by karat on {long_date(day)} in US dollars</caption>'
            f'<thead><tr><th scope="col">Karat</th><th scope="col">Per gram</th><th scope="col">Per 10 g</th><th scope="col">Per tola (11.6638 g)</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p>Figures are the gold content only, calculated from the close (1 troy ounce = 31.1035 g; 22K = 91.67% gold). Shop prices in India, the Gulf, Bangladesh and elsewhere add import duty, taxes, making charges and a dealer margin, and follow local rate announcements, so local shop rates for this day differ from these figures. '
            f'For today\'s rate in your currency, see the <a href="/gold-price/">live gold price</a>, for example in <a href="/gold-price/inr/">Indian rupees</a>, <a href="/gold-price/aed/">UAE dirhams</a> or <a href="/gold-price/pkr/">Pakistani rupees</a>. '
            f'Source: <a href="https://xaus.com/api/v1/history" rel="noopener nofollow" target="_blank">xaus.com daily history</a>.</p>')


# A22, 23 Dec: report readers follow the price day by day, yet no report linked price alerts, and on phones the
# vault came only in the sidebar card after the report (6,810 px of 8,568). It is an <aside>, so the sitemap
# content key ignores it and no report's lastmod changes. A22, 1 Jan: moved up from after "Today's live reading" to
# after the day's price and summary (31 Dec report, 12 of 49 Cloudflare visits on 31 Dec: phones reached it at 7,348 px).
REPORT_NEXT = ('<aside class="callout whatnext" aria-label="What next"><p><strong>Follow the price from here</strong></p><ul>'
               '<li><a href="/alerts/">Price alerts</a>: one free email when 24K gold reaches a price per gram you choose.</li>'
               '<li><a href="/my-gold/">My Gold Vault</a>: add the gold you own once and see what it is worth at each day\'s price.</li>'
               '</ul></aside>')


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
{karat_table(day)}
<p>{e(b["summary"])}</p>
{REPORT_NEXT}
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
    # A33 (19 Dec): reports sit at 5.4 to 9.3 with 0 clicks (15 Dec report 133 impressions at 5.4, latest.json 10:29Z).
    # The searcher of "gold price on <date>" wants that day's figure, and the description gave only the news headline.
    # When the day's close is known, the description now opens with the dated close per ounce and per gram, 24K and 22K.
    # The 9 Dec report (row 111) keeps its old description until its title test ends (A34 title 14 Dec, 7-day rule).
    _c = CLOSES.get(day)
    if _c and not (day == "2026-12-09" and datetime.date.today() < datetime.date(2026, 12, 22)):
        _pd = [d for d in sorted(CLOSES) if d < day]
        _mv = ""
        if _pd:
            _ch = (_c - CLOSES[_pd[-1]]) / CLOSES[_pd[-1]] * 100
            _mv = f", {'up' if _ch >= 0 else 'down'} {abs(_ch):.1f}%"
        _dd = datetime.date.fromisoformat(day)
        desc = (f"Gold closed at ${_c:,.2f} an ounce on {_dd.day} {_dd:%b} {_dd.year}{_mv}: 24K ${_c / OZT_G:,.2f} a gram, "
                f"22K ${_c / OZT_G * 0.9167:,.2f}. Karat table and the news that moved gold.")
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
