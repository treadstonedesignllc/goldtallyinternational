"""Gold Market Signal page: a scheduled AI brief (fundamentals, news, calendar) plus a live
technical reading computed in the browser. It reads market conditions and never tells
readers to buy or sell."""
import json, math, os, datetime
from html import escape as e
from registry import page, DOMAIN, BRAND

HERE = os.path.dirname(__file__)
B = json.load(open(os.path.join(HERE, "..", "src", "static", "data", "market-brief.json"), encoding="utf-8"))

ZONES = [(-2, -1.2, "#8E3B2A"), (-1.2, -0.4, "#B5523B"), (-0.4, 0.4, "#C9A24B"), (0.4, 1.2, "#3E8E63"), (1.2, 2, "#2C6B48")]


def _pt(s, r):
    a = math.pi * (1 - (s + 2) / 4)
    return 200 + r * math.cos(a), 200 - r * math.sin(a)


def gauge():
    arcs = ""
    for a, b, c in ZONES:
        x1, y1 = _pt(a + 0.03, 160)
        x2, y2 = _pt(b - 0.03, 160)
        arcs += f'<path d="M{x1:.1f} {y1:.1f} A160 160 0 0 1 {x2:.1f} {y2:.1f}" stroke="{c}" stroke-width="30" fill="none" stroke-linecap="butt"/>'
    ticks = "".join(f'<line x1="{_pt(s, 128)[0]:.1f}" y1="{_pt(s, 128)[1]:.1f}" x2="{_pt(s, 118)[0]:.1f}" y2="{_pt(s, 118)[1]:.1f}" stroke="#6B6457" stroke-width="2"/>' for s in (-2, -1, 0, 1, 2))
    labels = (f'<text x="{_pt(-2, 186)[0] + 8:.0f}" y="222" class="sg-gl" text-anchor="start">Bearish</text>'
              f'<text x="200" y="18" class="sg-gl" text-anchor="middle">Neutral</text>'
              f'<text x="{_pt(2, 186)[0] - 8:.0f}" y="222" class="sg-gl" text-anchor="end">Bullish</text>')
    return (f'<svg class="sg-gauge" viewBox="0 0 400 232" role="img" aria-label="Gold market reading gauge">{arcs}{ticks}{labels}'
            f'<g id="sg-needle" class="sg-needle"><path d="M196 200 L200 62 L204 200 Z" fill="#F6F1E6"/></g>'
            f'<circle cx="200" cy="200" r="14" fill="#F6F1E6"/><circle cx="200" cy="200" r="6" fill="#C9A24B"/></svg>')


def fmt_when(iso):
    d = datetime.datetime.fromisoformat(iso.replace("Z", "+00:00"))
    return d.strftime("%a %d %b %Y, %H:%M UTC").replace(" 0", " ")


def fmt_date(s):
    d = datetime.date.fromisoformat(s)
    return d.strftime("%d %b %Y").lstrip("0")


def pill(d):
    return f'<span class="sg-pill sg-{d}">{d.capitalize()}</span>'


def band_label(s):
    for hi, name in ((-1.2, "Strong bearish"), (-0.4, "Bearish"), (0.4, "Neutral"), (1.2, "Bullish"), (9, "Strong bullish")):
        if s <= hi:
            return name


f = B["fundamental"]["score"]
factors = "".join(f'''<div class="sg-factor"><div class="sg-fh"><h3>{e(x["name"])}</h3>{pill(x["direction"])}</div>
<p>{e(x["detail"])}</p><div class="sg-w" aria-label="Weight {x["weight"]} of 3">{"".join("<i class=on></i>" if i < x["weight"] else "<i></i>" for i in range(3))}<span>Weight</span></div>
<a class="sg-src" href="{e(x["source"]["url"])}" rel="noopener nofollow" target="_blank">{e(x["source"]["title"])}</a></div>''' for x in B["factors"])
news = "".join(f'''<li><div class="sg-nmeta"><time datetime="{x["date"]}">{fmt_date(x["date"])}</time>{pill(x["impact"])}</div>
<a href="{e(x["url"])}" rel="noopener nofollow" target="_blank">{e(x["title"])}</a><span class="sg-nsrc">{e(x["source"])}</span><p>{e(x["why"])}</p></li>''' for x in B["news"])
cal = "".join(f'''<li><time datetime="{x["when"]}" data-lt>{fmt_when(x["when"])}</time><div><b>{e(x["event"])}</b> <small>{e(x["country"])}</small><p>{e(x["why"])}</p></div></li>''' for x in B["calendar"])
watch = "".join(f"<li>{e(x)}</li>" for x in B["watch"])
hist = B.get("history", [])[-30:]
hbars = "".join(f'<div class="sg-hb" title="{fmt_when(h["updated"])}: {band_label(h["fundamental"])} ({h["fundamental"]:+.2f})"><i style="height:{abs(h["fundamental"]) / 2 * 50 + 2:.0f}%;{"bottom:50%" if h["fundamental"] >= 0 else "top:50%"}" class="{"up" if h["fundamental"] >= 0 else "dn"}"></i></div>' for h in hist)

body = f'''<div id="signal" class="signal" data-fund="{f}" data-updated="{B["updated"]}">
<section class="sg-hero"><div class="wrap sg-hero-grid">
<div>{{CRUMBS}}<p class="v-kicker"><span class="v-live-dot"></span>AI market reading · updated <span id="sg-ago">{fmt_when(B["updated"])}</span></p>
<h1>Gold market signal today</h1>
<p class="lede">An AI reading of the gold market that combines a live technical analysis of the price with a regularly updated brief on interest rates, the dollar, central banks, economic data and the news. Scored from strong bearish to strong bullish, with every reason and source shown.</p>
<p class="sg-disc-s">A reading of market conditions, not advice to buy or sell. <a href="#disclaimer">Read the disclaimer</a>.</p>
<p id="sg-stale" class="sg-stale" hidden>This brief is older than usual. The technical reading below is still live.</p>
</div>
<div class="sg-gcard"><div class="sg-gtop"><span id="sg-status" class="sg-status">Loading live data</span><span class="sg-price" id="sg-price">…</span></div>
{gauge()}
<div class="sg-read"><b id="sg-label">{band_label(f)}</b><span id="sg-conf"></span></div>
<p class="sg-scoreline">Overall score <b id="sg-score">…</b> on a scale of −2 to +2</p></div>
</div></section>

<section class="band band-ink sg-cards-band"><div class="wrap"><div class="sg-cards">
<div class="sg-card"><p class="sg-ct">Technical reading <small>live</small></p><div class="sg-cv" id="sg-tech">…</div><p>Trend, momentum and strength from daily closing prices, recalculated every time you open this page.</p></div>
<div class="sg-card"><p class="sg-ct">Fundamentals and news <small>AI brief</small></p><div class="sg-cv" id="sg-fundc"><b>{band_label(f)}</b><span>{f:+.2f}</span></div><p>Interest rates, the dollar, inflation, central banks, geopolitics and the latest news, weighed by our AI analyst.</p></div>
<div class="sg-card sg-card-main"><p class="sg-ct">Overall reading</p><div class="sg-cv" id="sg-overall">…</div><p>The average of the two. Agreement shows whether they point the same way.</p></div>
</div></div></section>

<section class="band"><div class="wrap">
<div class="sg-brief"><p class="sg-kick">AI brief · {fmt_when(B["updated"])}</p><h2>{e(B["headline"])}</h2>
<p class="sg-sum">{e(B["summary"])}</p><p class="sg-pn">{e(B["price_note"])}</p></div>
<h2 class="mt2">What is driving gold</h2><div class="sg-factors">{factors}</div>
</div></section>

<section class="band band-cream2"><div class="wrap">
<div class="sec-head"><div><h2>Technical analysis</h2><p>Gold price over the last year with its 50-day and 200-day moving averages. Live from daily closes.</p></div></div>
<div class="sg-tgrid"><div class="sg-chartwrap"><div id="sg-chart" class="sg-chart"></div>
<div class="sg-legend"><span class="lp">Gold price</span><span class="l50">50-day average</span><span class="l200">200-day average</span></div></div>
<div class="sg-levels" id="sg-levels"></div></div>
<div class="tbl-wrap mt2"><table class="tbl sg-ind"><caption>Technical indicators</caption><thead><tr><th>Indicator</th><th>Value</th><th>Reading</th><th>What it means</th></tr></thead><tbody id="sg-ind"></tbody></table></div>
</div></section>

<section class="band"><div class="wrap sg-two">
<div><h2>Latest news</h2><ul class="sg-news">{news}</ul></div>
<div><h2>Economic calendar</h2><p class="sm">Scheduled events that often move gold. Times shown in your local time where your browser allows.</p>
<ul class="sg-calist">{cal}</ul>
<h2 class="mt2">What to watch</h2><ul class="sg-watch">{watch}</ul></div>
</div></section>

<section class="band band-ink"><div class="wrap sg-two">
<div><h2>Reading history</h2><p>The fundamentals and news score from each AI brief, oldest on the left. Above the line is bullish, below is bearish.</p><div class="sg-hist">{hbars}</div></div>
<div><h2>How the signal works</h2>
<ol class="sg-how"><li><b>Technical reading (live).</b> Six checks on daily closing prices: price against its 50-day and 200-day averages, the 50-day against the 200-day, MACD, the 14-day RSI and 20-day momentum. Each counts as bullish, bearish or neutral and the total is scaled from −2 to +2.</li>
<li><b>Fundamentals and news (AI brief).</b> Several times a day our AI analyst reads central bank and government releases, the economic calendar and financial news, weighs each factor and scores the backdrop from −2 to +2. Every factor links to its source.</li>
<li><b>Overall.</b> The average of the two. When both point the same way, agreement is high. When they point opposite ways, it is low.</li></ol>
<p class="sm">Readings: −2 to −1.2 strong bearish, −1.2 to −0.4 bearish, −0.4 to +0.4 neutral, +0.4 to +1.2 bullish, +1.2 to +2 strong bullish. See also our <a href="/methodology/">methodology</a>.</p></div>
</div></section>

<section class="band" id="disclaimer"><div class="wrap narrow">
<h2>Important: this is not investment advice</h2>
<p>The Gold Market Signal describes market conditions using public data and an automated analysis. It is general information for everyone, not a personal recommendation, and it does not tell you to buy, sell or hold gold or any product. {BRAND} is not licensed to give investment advice. Readings can be wrong, can change quickly and do not predict future prices. Gold prices can fall as well as rise, and trading with leverage, such as futures, CFDs or margin accounts, can lose more than your deposit. Make your own decisions and speak to a licensed financial adviser in your country before you invest or trade.</p>
<p class="sm">Price data: xaus.com. News and data sources are linked beside each item.</p>
<p class="mt2"><a class="btn" href="/alerts/">Get a free gold price alert</a> <a class="btn btn-ghost" href="/guides/how-to-invest-in-gold/">How to invest in gold</a></p>
</div></section>
</div>
<script src="{{SIGNAL_JS}}" defer></script>'''

faqs = [("What does the gold market signal show?", "A score from strong bearish to strong bullish that combines a live technical reading of the gold price with an AI brief on interest rates, the dollar, central banks, economic data and news."),
        ("Is the gold market signal a buy or sell recommendation?", "No. It describes market conditions. It does not tell anyone to buy, sell or hold, and it is not investment advice."),
        ("How often is the gold signal updated?", "The technical reading recalculates every time the page opens. The AI brief on fundamentals and news is updated several times a day."),
        ("Where does the data come from?", "Daily gold prices from xaus.com, and official sources such as the US Federal Reserve, the US Bureau of Labor Statistics and the World Gold Council, plus financial news. Each item links to its source.")]
body = body.replace("</div>\n<script", '<section class="band band-cream2"><div class="wrap narrow"><h2>Questions</h2>' + "".join(f"<details class=faq><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs) + "</div></section></div>\n<script", 1)

page("/gold-market-signal/", "Gold market signal today: AI analysis of trend and news",
     "Free AI gold market signal: a live technical reading plus analysis of rates, the dollar, central banks and news, scored bearish to bullish with sources shown.",
     body,
     schema=[{"@context": "https://schema.org", "@type": "WebApplication", "name": "Gold Market Signal", "url": DOMAIN + "/gold-market-signal/",
              "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
              "description": "AI reading of the gold market combining live technical analysis with a regularly updated brief on fundamentals and news.", "dateModified": B["updated"]},
             {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}],
     crumbs=[(None, "Gold market signal")], nav="signal", priority="0.9")
