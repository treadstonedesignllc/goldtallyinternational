"""Monthly gold price data pages (A54, 2 Jan 2027; ops/TIER1.md "linkable assets": the month's gold price in USD and GBP
with daily closes). One dated page per complete month, /gold-price/<month>-<year>/, built from our own records:
- daily closes in US dollars per troy ounce from xaus.com (src/static/data/report-closes.json, kept since 1 Dec 2026,
  and gold-closes.json, the latest 45 closes);
- one ExchangeRate-API snapshot a day (src/static/data/fx-history.json, rebuilt from the git history of fx-ref.json on
  2 Jan 2027, first snapshot 9 Dec 2026; this module appends each new fx-ref.json snapshot).
A close for day D is converted at the snapshot taken at about 00:02 UTC on D + 1, the first rate recorded after that close.
A day without such a snapshot shows no GBP, CAD or AUD figure: we never convert an old price at a later rate.
Each page also writes a CSV of its table to src/static/data/gold-price-<yyyy>-<mm>.csv (served at /data/)."""
import datetime, json, os
from html import escape as e
from registry import page, DOMAIN, BRAND, ORG_REF, OZT_G, PURITY

HERE = os.path.dirname(__file__)
DATA = os.path.join(HERE, "..", "src", "static", "data")
FX_CURS = ("GBP", "CAD", "AUD")
KARATS = (24, 22, 18, 14, 9)
KLABEL = {24: "pure", 22: "91.67%", 18: "75%", 14: "58.5%", 9: "37.5%"}  # registry.PURITY
FIRST_MONTH = "2026-12"  # our exchange-rate record starts 9 Dec 2026; earlier months would have dollars only
SYM = {"USD": "$", "GBP": "£", "CAD": "C$", "AUD": "A$"}


def _load(name, default):
    try:
        with open(os.path.join(DATA, name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


# Closes: the long archive plus the latest feed. A value equal to the day before is a feed carry-over on a market
# holiday (25 Dec 2026 repeated 24 Dec), not a close, so it is dropped.
_raw = dict(_load("report-closes.json", {}).get("closes", {}))
_raw.update({p["d"]: float(p["c"]) for p in _load("gold-closes.json", {}).get("points", []) if 500 < float(p.get("c", 0)) < 50000})
CLOSES, _prev = {}, None
for _d in sorted(_raw):
    if datetime.date.fromisoformat(_d).weekday() < 5 and _raw[_d] != _prev:
        CLOSES[_d] = _raw[_d]
    _prev = _raw[_d]

# Exchange-rate snapshots: append the current fx-ref.json when it is new.
_FXH = os.path.join(DATA, "fx-history.json")
_fxh = _load("fx-history.json", {"snapshots": {}})
_cur = _load("fx-ref.json", {})
if _cur.get("updated") and _cur["updated"] not in _fxh["snapshots"] and all(float(_cur["rates"].get(c, 0)) > 0 for c in FX_CURS + ("EUR",)):
    _fxh["snapshots"][_cur["updated"]] = {c: _cur["rates"][c] for c in ("GBP", "EUR", "CAD", "AUD")}
    _fxh["snapshots"] = dict(sorted(_fxh["snapshots"].items()))
    with open(_FXH, "w", encoding="utf-8") as _f:
        json.dump(_fxh, _f, indent=1)
        _f.write("\n")
FX_BY_DAY = {}
for _u, _r in sorted(_fxh.get("snapshots", {}).items()):
    FX_BY_DAY.setdefault(_u[:10], (_u, _r))  # first snapshot of each UTC day


def fx_for(day):
    """The snapshot taken on the UTC day after the close, or None."""
    nxt = (datetime.date.fromisoformat(day) + datetime.timedelta(days=1)).isoformat()
    return FX_BY_DAY.get(nxt)


def dday(day):
    d = datetime.date.fromisoformat(day)
    return f"{d.day} {d.strftime('%B %Y')}"


def sday(day):
    d = datetime.date.fromisoformat(day)
    return f"{d.strftime('%a')} {d.day} {d.strftime('%b')}"


def m(v, cur="USD", dp=2):
    return f"{SYM[cur]}{v:,.{dp}f}"


def pct(a, b):
    return (b - a) / a * 100


def sgn(v, dp=2):
    return f"+{v:,.{dp}f}" if v > 0 else f"\u2212{-v:,.{dp}f}" if v < 0 else f"{v:,.{dp}f}"


def months():
    """Complete months (before the current UTC month) with at least 15 closes, newest first."""
    this = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m")
    ms = sorted({d[:7] for d in CLOSES if d[:7] < this})
    return [k for k in reversed(ms) if k >= FIRST_MONTH and sum(1 for d in CLOSES if d[:7] == k) >= 15]


def path_of(ym):
    y, mo = ym.split("-")
    return f"/gold-price/{datetime.date(int(y), int(mo), 1).strftime('%B').lower()}-{y}/"


def name_of(ym):
    y, mo = ym.split("-")
    return datetime.date(int(y), int(mo), 1).strftime("%B %Y")


def month_links():
    return [(path_of(k), name_of(k)) for k in months()]


def _chart(days, vals, label):
    w, h, px, py = 640, 260, 78, 24
    lo, hi = min(vals), max(vals)
    pad = (hi - lo) * 0.08 or 1
    lo, hi = lo - pad, hi + pad
    xs = [px + i * (w - px - 14) / max(1, len(vals) - 1) for i in range(len(vals))]
    ys = [py + (hi - v) / (hi - lo) * (h - 2 * py - 18) for v in vals]
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys))
    grid = ""
    for i in range(4):
        v = lo + (hi - lo) * i / 3
        y = py + (hi - v) / (hi - lo) * (h - 2 * py - 18)
        grid += f'<line x1="{px}" x2="{w - 14}" y1="{y:.1f}" y2="{y:.1f}" stroke="#E6DCC6" stroke-width="1"/><text x="{px - 6}" y="{y + 4:.1f}" text-anchor="end" font-size="18" fill="#6b6252">{v:,.0f}</text>'
    ticks = ""
    for i, d in enumerate(days):
        if i in (0, len(days) - 1) or (i % 5 == 0 and len(days) - 1 - i > 2):
            ticks += f'<text x="{xs[i]:.1f}" y="{h - 4}" text-anchor="middle" font-size="18" fill="#6b6252">{datetime.date.fromisoformat(d).day}</text>'
    dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="#8A6A1F"/>' for x, y in zip(xs, ys))
    return (f'<figure class="card" style="padding:14px;margin:18px 0"><svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="{e(label)}" style="display:block;max-width:100%;height:auto">'
            f'{grid}<polyline points="{pts}" fill="none" stroke="#B8892B" stroke-width="2.4" stroke-linejoin="round"/>{dots}{ticks}</svg>'
            f'<figcaption class="small muted">{e(label)}. Day of the month along the bottom.</figcaption></figure>')


def _stats(days, vals):
    hi_i, lo_i = max(range(len(vals)), key=vals.__getitem__), min(range(len(vals)), key=vals.__getitem__)
    return dict(first=(days[0], vals[0]), last=(days[-1], vals[-1]), hi=(days[hi_i], vals[hi_i]), lo=(days[lo_i], vals[lo_i]),
                avg=sum(vals) / len(vals), n=len(vals))


def build_month(ym):
    name, path = name_of(ym), path_of(ym)
    days = sorted(d for d in CLOSES if d[:7] == ym)
    usd = [CLOSES[d] for d in days]
    before = [d for d in CLOSES if d < days[0]]
    prev_day = before[-1] if before else None
    prev = CLOSES[prev_day] if prev_day else None
    st = _stats(days, usd)
    fx = {d: fx_for(d) for d in days}
    fx_days = [d for d in days if fx[d]]
    moves = [(days[i], pct(usd[i - 1] if i else prev, usd[i])) for i in range(len(days)) if i or prev]
    up = max(moves, key=lambda t: t[1]) if moves else None
    down = min(moves, key=lambda t: t[1]) if moves else None
    last_d, last_c = st["last"]

    # Answer first.
    if prev:
        ch = last_c - prev
        lead = (f'<p><strong>Gold closed {name} at {m(last_c)} a troy ounce on {dday(last_d)}, '
                f'{"down" if ch < 0 else "up"} {m(abs(ch))} ({abs(pct(prev, last_c)):.1f}%) from the {dday(prev_day)} close of {m(prev)}.</strong> '
                f'Over the month\'s {st["n"]} trading days the highest close was {m(st["hi"][1])} on {dday(st["hi"][0])}, the lowest {m(st["lo"][1])} on {dday(st["lo"][0])}, '
                f'and the average of the daily closes was {m(st["avg"])}.</p>')
    else:
        lead = f'<p><strong>Gold closed {name} at {m(last_c)} a troy ounce on {dday(last_d)}.</strong></p>'
    gbp_line = ""
    if fx_days:
        g = [CLOSES[d] * fx[d][1]["GBP"] for d in fx_days]
        gs = _stats(fx_days, g)
        partial = fx_days[0] != days[0]
        gbp_line = (f'<p>In pounds, gold closed the month at {m(g[-1], "GBP")} an ounce ({m(g[-1] / OZT_G, "GBP")} a gram of 24 carat). '
                    + (f'From {dday(fx_days[0])}, the first close our exchange-rate record covers, to {dday(fx_days[-1])} it moved from {m(g[0], "GBP")} to {m(g[-1], "GBP")} ({sgn(pct(g[0], g[-1]), 1)}%). '
                       if partial else f'Its highest close in pounds was {m(gs["hi"][1], "GBP")} on {dday(gs["hi"][0])} and its lowest {m(gs["lo"][1], "GBP")} on {dday(gs["lo"][0])}. ')
                    + f'At the month-end rate, the US dollar close was {m(last_c * fx[last_d][1]["CAD"], "CAD")} in Canadian dollars and {m(last_c * fx[last_d][1]["AUD"], "AUD")} in Australian dollars.</p>'
                    if fx.get(last_d) else "")
    moves_line = ""
    if up and down:
        moves_line = (f'<p>The largest one-day rise was {sgn(up[1])}% on {dday(up[0])} and the largest one-day fall {abs(down[1]):.2f}% on {dday(down[0])}. '
                      'What moved the price each day is in our <a href="/gold-market-report/">daily market reports</a>, linked from the dates in the table below.</p>')

    # Month-end per gram by karat.
    kcur = ["USD"] + ([c for c in FX_CURS] if fx.get(last_d) else [])
    rate = lambda c: 1 if c == "USD" else fx[last_d][1][c]
    krows = "".join(f'<tr><th scope="row"><a href="/gold-price/{k}k/">{k}K</a> ({KLABEL[k]})</th>'
                    + "".join(f'<td>{m(last_c / OZT_G * PURITY[k] * rate(c), c)}</td>' for c in kcur) + "</tr>" for k in KARATS)
    ktable = ('<div class="tbl-wrap"><table class="tbl"><caption>Gold price per gram by karat at the ' + dday(last_d) + ' close</caption><thead><tr><th scope="col">Karat</th>'
              + "".join(f'<th scope="col"><a href="/gold-price/{c.lower()}/">{c}</a></th>' for c in kcur) + f'</tr></thead><tbody>{krows}</tbody></table></div>')

    # Daily table.
    try:
        from content_reports import DAYS as REPORT_DAYS
        REPORT_DAYS = set(REPORT_DAYS)
    except Exception:
        REPORT_DAYS = set()
    rows, csv = "", ["date,usd_per_oz,usd_per_gram_24k,change_pct,gbp_per_oz,gbp_per_gram_24k,cad_per_oz,aud_per_oz,fx_snapshot_utc"]
    for i, d in enumerate(days):
        c = CLOSES[d]
        p = usd[i - 1] if i else prev
        chg = f"{sgn(pct(p, c))}%" if p else ""
        dcell = f'<a href="/gold-market-report/{d}/">{sday(d)}</a>' if d in REPORT_DAYS else sday(d)
        f = fx[d]
        if f:
            r = f[1]
            fxc = f'<td>{m(c * r["GBP"], "GBP")}</td><td>{m(c * r["GBP"] / OZT_G, "GBP")}</td><td>{m(c * r["CAD"], "CAD")}</td><td>{m(c * r["AUD"], "AUD")}</td>'
            csv.append(f'{d},{c:.2f},{c / OZT_G:.2f},{pct(p, c) if p else 0:.2f},{c * r["GBP"]:.2f},{c * r["GBP"] / OZT_G:.2f},{c * r["CAD"]:.2f},{c * r["AUD"]:.2f},{f[0]}')
        else:
            fxc = '<td class="muted">not recorded</td><td></td><td></td><td></td>'
            csv.append(f'{d},{c:.2f},{c / OZT_G:.2f},{pct(p, c) if p else 0:.2f},,,,,')
        rows += f'<tr><th scope="row"><time datetime="{d}">{dcell}</time></th><td>{m(c)}</td><td>{chg}</td><td>{m(c / OZT_G)}</td>{fxc}</tr>'
    dtable = (f'<div class="tbl-wrap"><table class="tbl tbl-dates"><caption>Daily closing gold price, {name}: per troy ounce and per gram of 24 carat</caption><thead><tr>'
              '<th scope="col">Date</th><th scope="col">USD per oz</th><th scope="col">Day change</th><th scope="col">USD per gram</th>'
              '<th scope="col">GBP per oz</th><th scope="col">GBP per gram</th><th scope="col">CAD per oz</th><th scope="col">AUD per oz</th>'
              f'</tr></thead><tbody>{rows}</tbody></table></div>')
    csv_name = f"gold-price-{ym}.csv"
    csv_txt = "\n".join(csv) + "\n"
    cp = os.path.join(DATA, csv_name)
    try:
        old = open(cp, encoding="utf-8").read()
    except Exception:
        old = None
    if old != csv_txt:
        with open(cp, "w", encoding="utf-8") as fh:
            fh.write(csv_txt)

    gap = ""
    if fx_days and fx_days[0] != days[0]:
        gap = (f'<p class="small">Pound, Canadian and Australian dollar figures start with the {dday(fx_days[0])} close, because our daily exchange-rate record starts on '
               f'{dday((datetime.date.fromisoformat(fx_days[0]) + datetime.timedelta(days=1)).isoformat())}. We do not fill the earlier days with a later rate.</p>')
    chart = _chart(days, usd, f"Daily closing gold price in US dollars per troy ounce, {name}")
    today = datetime.datetime.now(datetime.timezone.utc).date()
    cite = f'{BRAND}, "Gold price in {name}: daily closes", {DOMAIN}{path}, accessed {today.day} {today.strftime("%B %Y")}.'
    others = "".join(f'<li><a href="{p}">{n}</a></li>' for p, n in month_links() if p != path)
    others = f'<h2>Other months</h2><ul>{others}</ul>' if others else ""
    faqs = [(f"What was the gold price at the end of {name}?",
             f"The last close of {name} was {m(last_c)} per troy ounce on {dday(last_d)}, or {m(last_c / OZT_G)} per gram of 24 carat gold"
             + (f", which is {m(last_c * fx[last_d][1]['GBP'], 'GBP')} an ounce in pounds." if fx.get(last_d) else ".")),
            (f"What was the average gold price in {name}?",
             f"The average of the {st['n']} daily closes was {m(st['avg'])} per troy ounce. That is a simple average of our daily closes, not the LBMA monthly average, which is worked out from the LBMA Gold Price auctions and can differ slightly."),
            ("Can I use these figures for tax or a valuation?",
             "Use them as a dated reference for your records. They are spot prices for the metal, not a valuation of any item. Tax authorities often name the price or the valuer they accept, so check their rules first.")]
    faq_html = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"

    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>Gold price in {name}: daily closes in dollars and pounds</h1>
<p class="lede">Every trading day's closing gold price in {name}, per troy ounce and per gram, in US dollars, pounds, Canadian and Australian dollars, with the month's high, low and average. Data from our own daily records.</p></div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap"><div class="prose">
{lead}{gbp_line}{moves_line}
{chart}
<h2>Price per gram by karat at the month-end close</h2>
{ktable}
<p class="small">Per gram = price per troy ounce ÷ 31.1034768 × purity. Spot value of the metal only, before dealer premiums, making charges, VAT or sales tax. Buyers of scrap and coins pay less than these figures: see the <a href="/tools/scrap-gold-calculator/">scrap gold calculator</a> and the <a href="/tools/gold-coin-melt-value/">gold coin melt value table</a> for today's figures.</p>
<h2>Daily closing prices</h2>
{dtable}
{gap}
<p><a class="btn btn-line" href="/data/{csv_name}" download>Download the table (CSV)</a></p>
<h2>How these figures are made</h2>
<p>The US dollar figures are the daily closing spot prices published by <a href="https://xaus.com" rel="noopener">xaus.com</a>, the same series that drives our <a href="/gold-price/usd/">live gold price</a> and the <a href="/tools/gold-price-on-a-date/">gold price on a date</a> tool. We save each close the day after it is made. The day change compares each close with the one before it, including the last close of the previous month.</p>
<p>Each close is converted into pounds, Canadian and Australian dollars at the <a href="https://www.exchangerate-api.com" rel="noopener">ExchangeRate-API</a> rate our site recorded at about 00:02 UTC the next morning, the first rate after that close. That rate is a mid-market reference, so a bank or dealer quote in pounds will differ a little. A day with no recorded rate is left blank.</p>
<p>These are not the <a href="https://www.lbma.org.uk" rel="noopener">LBMA Gold Price</a> benchmarks, which are set by auction twice each London business day in dollars and published in pounds and euros too. The two series track each other closely but are taken at different times of day, so they differ by a few dollars.</p>
<h2>How to cite this page</h2>
<p>You may quote these figures with a link to this page. Suggested citation:</p>
<p class="card" style="padding:12px 14px">{e(cite)}</p>
{others}
</div></div></section>
<section class="band band-cream2"><div class="wrap two"><div class="prose"><h2>Today's price</h2><p>This page records a finished month and does not change. For today's price, open the live gold price in <a href="/gold-price/usd/">US dollars</a>, <a href="/gold-price/gbp/">pounds</a>, <a href="/gold-price/cad/">Canadian dollars</a> or <a href="/gold-price/aud/">Australian dollars</a>, or read <a href="/guides/gold-price-2026/">gold in 2026: the year in data</a>.</p></div>
<div><h2 style="margin-bottom:12px">Questions</h2>{faq_html}</div></div></section>'''

    y, mo = ym.split("-")
    start = f"{ym}-01"
    end = days[-1]
    dataset = {"@context": "https://schema.org", "@type": "Dataset", "name": f"Daily closing gold price, {name}",
               "description": f"Daily closing spot gold price per troy ounce and per gram of 24 carat gold for {name}, in US dollars, with pounds, Canadian and Australian dollars converted at the next morning's recorded exchange rate.",
               "url": DOMAIN + path, "temporalCoverage": f"{start}/{end}", "isAccessibleForFree": True, "creator": ORG_REF, "publisher": ORG_REF,
               "variableMeasured": ["Gold price, US dollars per troy ounce", "Gold price, pounds per troy ounce", "Gold price, Canadian dollars per troy ounce", "Gold price, Australian dollars per troy ounce"],
               "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": f"{DOMAIN}/data/{csv_name}"}],
               "isBasedOn": ["https://xaus.com/api/v1/history", "https://open.er-api.com/v6/latest/USD"]}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    title = f"Gold Price {name}: Daily Closes in USD and GBP"
    desc = (f"Gold closed {name} at {m(last_c)} an ounce. Every daily close in USD, GBP, CAD and AUD, per ounce and per gram, with the high, low and average.")
    page(path, title, desc, body, schema=[dataset, faq_ld], crumbs=[("/gold-price/", "Live prices"), (None, name)], nav="price", priority="0.7")


for _ym in months():
    build_month(_ym)
