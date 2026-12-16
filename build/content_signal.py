"""Gold Market Signal: an animated market command centre. A scheduled market brief (fundamentals,
news, calendar) is rendered into the page at build time; the technical reading, chart, meters,
radar, price ladder, countdowns and particle field run live in the browser.
It reads market conditions and never tells anyone to buy or sell."""
import json, os, datetime
from html import escape as e
from registry import page, DOMAIN, BRAND, REF

HERE = os.path.dirname(__file__)
B = json.load(open(os.path.join(HERE, "..", "src", "static", "data", "market-brief.json"), encoding="utf-8"))


def fmt_when(iso):
    d = datetime.datetime.fromisoformat(iso.replace("Z", "+00:00"))
    return d.strftime("%a %d %b, %H:%M UTC").replace(" 0", " ")


def fmt_date(s):
    return datetime.date.fromisoformat(s).strftime("%d %b %Y").lstrip("0")


def band_label(s):
    for hi, name in ((-1.2, "Strong bearish"), (-0.4, "Bearish"), (0.4, "Neutral"), (1.2, "Bullish"), (9, "Strong bullish")):
        if s <= hi:
            return name


def pill(d):
    return f'<span class="sx-pill sx-{d}">{d.capitalize()}</span>'


f = B["fundamental"]["score"]
F = B["factors"]
bull = [x for x in F if x["direction"] == "bullish"]
bear = [x for x in F if x["direction"] == "bearish"]
neu = [x for x in F if x["direction"] == "neutral"]
wb, wr = sum(x["weight"] for x in bull), sum(x["weight"] for x in bear)
tot = max(1, wb + wr + sum(x["weight"] for x in neu))
tilt = round((wb - wr) / tot * 14, 2)  # degrees; positive tips the bullish (right) side down


def blocks(items, side):
    return "".join(f'<div class="sx-blk sx-blk-{side}" style="--w:{x["weight"]}"><b>{e(x["name"])}</b><i>{"●" * x["weight"]}</i></div>' for x in items) or '<div class="sx-blk sx-blk-empty">None this round</div>'


factor_cards = "".join(f'''<article class="sx-fc sx-fc-{x["direction"]} rv" style="--d:{i * 70}ms"><header><span class="sx-fdot"></span><h3>{e(x["name"])}</h3>{pill(x["direction"])}</header>
<p>{e(x["detail"])}</p><footer><span class="sx-wt" aria-label="Weight {x["weight"]} of 3">{"".join("<i class=on></i>" if j < x["weight"] else "<i></i>" for j in range(3))}</span>
<a href="{e(x["source"]["url"])}" rel="noopener nofollow" target="_blank">{e(x["source"]["title"])}</a></footer></article>''' for i, x in enumerate(F))

news = "".join(f'''<li class="sx-tl-{x["impact"]} rv" style="--d:{i * 60}ms"><span class="sx-node"></span><div class="sx-tlc"><div class="sx-tlm"><time datetime="{x["date"]}">{fmt_date(x["date"])}</time>{pill(x["impact"])}<span>{e(x["source"])}</span></div>
<a href="{e(x["url"])}" rel="noopener nofollow" target="_blank">{e(x["title"])}</a><p>{e(x["why"])}</p></div></li>''' for i, x in enumerate(B["news"]))

events = "".join(f'''<article class="sx-ev rv" style="--d:{i * 70}ms" data-when="{x["when"]}"><div class="sx-cd" data-cd="{x["when"]}"><span><b>--</b>d</span><span><b>--</b>h</span><span><b>--</b>m</span><span><b>--</b>s</span></div>
<h3>{e(x["event"])}</h3><p class="sx-evt"><time datetime="{x["when"]}" data-lt>{fmt_when(x["when"])}</time><span>{e(x["country"])}</span></p><p>{e(x["why"])}</p>
<a class="sx-evs" href="{e(x["source"])}" rel="noopener nofollow" target="_blank">Official calendar</a></article>''' for i, x in enumerate(B["calendar"]))

watch = "".join(f'<li class="rv" style="--d:{i * 60}ms"><span>{i + 1:02d}</span>{e(x)}</li>' for i, x in enumerate(B["watch"]))
hist = B.get("history", [])[-40:]
hbars = "".join(f'<i class="{"up" if h["fundamental"] > 0.05 else "dn" if h["fundamental"] < -0.05 else "nt"}" style="--h:{max(4, abs(h["fundamental"]) / 2 * 100):.0f}%" title="{fmt_when(h["updated"])}: {band_label(h["fundamental"])} ({h["fundamental"]:+.2f})"></i>' for h in hist)

ticks = "".join(f'<line x1="150" y1="{6 if k % 5 == 0 else 10}" x2="150" y2="16" transform="rotate({k * 6} 150 150)"/>' for k in range(60))

# Spot chip: the dated reference price in the HTML instead of "…" (A34, 13 Dec); signal.js replaces both with live figures.
_sg_ref = f"${REF['oz']:,.2f}" if REF else "…"
_sg_day = ("reported " + REF["updated"].strftime("%d %b").lstrip("0")) if REF else ""

body = f'''<div id="signal" class="sx" data-fund="{f}" data-updated="{B["updated"]}">
<section class="sx-hero"><canvas id="sx-flow" aria-hidden="true"></canvas><div class="sx-grid-bg" aria-hidden="true"></div>
<div class="wrap sx-hero-grid">
<div class="sx-hero-copy">{{CRUMBS}}
<p class="sx-kicker"><span class="sx-ping"></span>Live market reading <b>·</b> updated <span id="sg-ago">{fmt_when(B["updated"])}</span></p>
<h1><span class="sx-shine">Gold Market</span> Signal</h1>
<p class="sx-lede">Read the gold market the way a professional desk does. Live technical analysis of the price, combined with a market brief from our analysis desk that tracks interest rates, the dollar, central banks, economic data and the news, all turned into one clear reading.</p>
<div class="sx-chips">
<div class="sx-chip"><span>Spot gold</span><b id="sg-price" class="sx-num">{_sg_ref}</b><em id="sg-chg">{_sg_day}</em></div>
<div class="sx-chip"><span>Technical</span><b id="sg-tech-l">…</b><em id="sg-tech-s"></em></div>
<div class="sx-chip"><span>Fundamental</span><b>{band_label(f)}</b><em>{f:+.2f}</em></div>
</div>
<div class="sx-cta"><a class="btn" href="#forces">See what is moving gold</a><a class="btn sx-btn-glass" href="#how">How the signal works</a></div>
<p class="sx-disc">A reading of market conditions, not advice to buy or sell. <a href="#disclaimer">Disclaimer</a></p>
<p id="sg-stale" class="sx-stale" hidden>This brief is older than usual. The technical reading is still live.</p>
</div>
<div class="sx-core" id="sx-core">
<div class="sx-ring-out"><svg viewBox="0 0 300 300" aria-hidden="true"><g class="sx-tickring">{ticks}</g></svg></div>
<div class="sx-arc"></div><div class="sx-arc-glow"></div>
<svg class="sx-needle-svg" viewBox="0 0 300 300" aria-hidden="true"><g id="sg-needle" class="sx-needle"><path d="M146 150 L150 44 L154 150 Z"/><circle cx="150" cy="150" r="8"/></g></svg>
<div class="sx-center"><span class="sx-cl">Overall</span><b id="sg-score" class="sx-num">0.00</b><strong id="sg-label">{band_label(f)}</strong><span id="sg-conf" class="sx-conf">Calculating</span></div>
<span class="sx-end sx-end-l">Bearish</span><span class="sx-end sx-end-r">Bullish</span>
<div class="sx-status" id="sg-status">Connecting to live data</div>
</div>
</div>
<div class="sx-tape" aria-label="Live indicator readings"><div class="sx-tape-in" id="sx-tape"><span>Loading live indicators</span></div></div>
</section>

<section class="sx-sec sx-dark" id="forces"><div class="wrap">
<div class="sx-head rv"><p class="sx-eye">Balance of forces</p><h2>What is pushing gold up, and what is holding it down</h2>
<p>Our analysis desk weighs every major force on the gold price and places it on the scale. Heavier blocks matter more right now.</p></div>
<div class="sx-scale rv" style="--tilt:{tilt}deg">
<div class="sx-beam"><div class="sx-pan sx-pan-l"><p>Bearish forces <b>{wr}</b></p>{blocks(bear, "dn")}</div><div class="sx-pan sx-pan-r"><p>Bullish forces <b>{wb}</b></p>{blocks(bull, "up")}</div></div>
<div class="sx-pivot"><span></span></div>
<p class="sx-verdict">Fundamental reading: <b class="sx-c-{"u" if f > 0.4 else "b" if f < -0.4 else "n"}">{band_label(f)}</b> ({f:+.2f}) · confidence {B["fundamental"]["confidence"].lower()}</p>
</div>
<div class="sx-fgrid">{factor_cards}</div>
</div></section>

<section class="sx-sec sx-brief-sec"><div class="wrap sx-briefgrid">
<div class="sx-brief rv"><div class="sx-ai"><div class="sx-orb"><i></i><i></i><i></i></div><div><b>Market brief</b><span>{fmt_when(B["updated"])}</span></div><div class="sx-wave" aria-hidden="true">{"<i></i>" * 14}</div></div>
<h2 id="sx-type">{e(B["headline"])}</h2>
<p class="sx-sum">{e(B["summary"])}</p><p class="sx-pn">{e(B["price_note"])}</p></div>
<div class="sx-watch rv" style="--d:100ms"><h3>What to watch next</h3><ol>{watch}</ol><p class="sx-wnext">Want to know when gold reaches a level? <a href="/alerts/">Set a free price alert</a> or <a href="/my-gold/">see what your gold is worth today</a>.</p></div>
</div></section>

<section class="sx-sec sx-lab"><div class="wrap">
<div class="sx-head rv"><p class="sx-eye sx-eye-d">Technical lab · live</p><h2>The price, its trends and its momentum</h2><p>Recalculated from daily closing prices every time you open this page.</p></div>
<div class="sx-labgrid">
<div class="sx-panel sx-chartp rv"><div class="sx-ptop"><b>Gold price, US dollars per ounce</b><div class="sx-tabs"><button type="button" data-range="66">3M</button><button type="button" data-range="130">6M</button><button type="button" data-range="252" class="on">1Y</button><button type="button" data-range="756">3Y</button></div></div>
<div id="sg-chart" class="sx-chart"></div><div class="sx-legend"><span class="lp">Price</span><span class="l50">50-day average</span><span class="l200">200-day average</span></div></div>
<div class="sx-panel sx-ladderp rv" style="--d:80ms"><b>Price ladder</b><p class="sx-sm">Where today's price sits between key levels.</p><div id="sx-ladder" class="sx-ladder"></div></div>
</div>
<div class="sx-labgrid2">
<div class="sx-panel rv"><b>Indicator meters</b><p class="sx-sm">Left of centre is bearish, right is bullish. Longer bars are stronger readings.</p><div id="sx-meters" class="sx-meters"></div></div>
<div class="sx-panel sx-radarp rv" style="--d:80ms"><b>Signal radar</b><p class="sx-sm">The larger the gold shape, the more bullish the indicators are together.</p><div id="sx-radar"></div></div>
</div>
</div></section>

<section class="sx-sec sx-dark"><div class="wrap">
<div class="sx-head rv"><p class="sx-eye">Event radar</p><h2>The next events that can move gold</h2><p>Live countdowns to scheduled releases from official calendars, shown in your local time.</p></div>
<div class="sx-evgrid">{events}</div>
</div></section>

<section class="sx-sec"><div class="wrap sx-two">
<div><div class="sx-head rv"><p class="sx-eye sx-eye-d">News pulse</p><h2>The stories behind the reading</h2></div><ol class="sx-tl">{news}</ol></div>
<div><div class="sx-head rv"><p class="sx-eye sx-eye-d">Reading history</p><h2>How the fundamentals have shifted</h2><p>Each bar is one market brief, oldest on the left. Green above the line is bullish, red below is bearish.</p></div>
<div class="sx-hist rv"><div class="sx-hbars">{hbars}</div><div class="sx-hzero"></div></div></div>
</div></section>

<section class="sx-sec sx-dark" id="how"><div class="wrap">
<div class="sx-head rv"><p class="sx-eye">How it works</p><h2>From raw data to one clear reading</h2></div>
<div class="sx-flow rv"><svg viewBox="0 0 900 40" aria-hidden="true" preserveAspectRatio="none"><path d="M150 20 H750" class="sx-fl"/><path d="M150 20 H750" class="sx-fl-dash"/></svg>
<div class="sx-steps">
<div class="sx-step"><span>1</span><h3>Live technicals</h3><p>Six checks on daily closes: the 50-day and 200-day averages, their crossover, MACD, the 14-day RSI and 20-day momentum. Scored from −2 to +2.</p></div>
<div class="sx-step"><span>2</span><h3>Fundamentals and news</h3><p>Four times a day our analysis desk reads central bank and government releases, the economic calendar and financial news, weighs each force and scores the backdrop from −2 to +2.</p></div>
<div class="sx-step"><span>3</span><h3>One reading</h3><p>The two scores are averaged. When both point the same way agreement is high; when they disagree it is low. Every reason and source is shown.</p></div>
</div></div>
<p class="sx-scale-key rv">Readings: −2 to −1.2 strong bearish · −1.2 to −0.4 bearish · −0.4 to +0.4 neutral · +0.4 to +1.2 bullish · +1.2 to +2 strong bullish. Full details in our <a href="/methodology/">methodology</a>. How interest rates feed into the reading: <a href="/guides/fed-rate-decision-and-gold/">how Fed rate decisions affect the gold price</a>.</p>
</div></section>

<section class="sx-sec sx-disc-sec" id="disclaimer"><div class="wrap narrow">
<h2>Important: this is not investment advice</h2>
<p>The Gold Market Signal describes market conditions using public data and an automated analysis. It is general information for everyone, not a personal recommendation, and it does not tell you to buy, sell or hold gold or any product. {BRAND} is not licensed to give investment advice. Readings can be wrong, can change quickly and do not predict future prices. Gold prices can fall as well as rise, and trading with leverage, such as futures, CFDs or margin accounts, can lose more than your deposit. Make your own decisions and speak to a licensed financial adviser in your country before you invest or trade.</p>
<p class="sm">Price data: xaus.com. News and data sources are linked beside each item.</p>
<div class="sx-cta"><a class="btn" href="/alerts/">Get a free gold price alert</a><a class="btn btn-line" href="/my-gold/">See what your gold is worth</a><a class="btn btn-line" href="/gold-market-report/">Daily market reports</a><a class="btn btn-line" href="/guides/how-to-invest-in-gold/">How to invest in gold</a></div>
</div></section>
[[FAQ]]
</div>
<script src="{{SIGNAL_JS}}" defer></script>'''

faqs = [("What does the gold market signal show?", "A score from strong bearish to strong bullish that combines a live technical reading of the gold price with a brief on interest rates, the dollar, central banks, economic data and news."),
        ("Is the gold market signal a buy or sell recommendation?", "No. It describes market conditions. It does not tell anyone to buy, sell or hold, and it is not investment advice."),
        ("How often is the gold signal updated?", "The technical reading recalculates every time the page opens, and the spot price refreshes every minute. The market brief on fundamentals and news is updated four times a day."),
        ("Where does the data come from?", "Daily gold prices from xaus.com, and official sources such as the US Federal Reserve, the US Bureau of Labor Statistics and the World Gold Council, plus financial news. Each item links to its source.")]
body = body.replace("[[FAQ]]", '<section class="sx-sec sx-faq"><div class="wrap narrow"><h2>Questions</h2>' + "".join(f"<details class=faq><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs) + "</div></section>")

page("/gold-market-signal/", "Gold market signal today: analysis of trend and news",
     "Free gold market signal: a live technical reading plus analysis of rates, the dollar, central banks and news, scored bearish to bullish with sources shown.",
     body,
     schema=[{"@context": "https://schema.org", "@type": "WebApplication", "name": "Gold Market Signal", "url": DOMAIN + "/gold-market-signal/", "publisher": {"@id": DOMAIN + "/#org"},
              "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
              "description": "Reading of the gold market combining live technical analysis with a regularly updated brief on fundamentals and news.", "dateModified": B["updated"]},
             {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}],
     crumbs=[(None, "Gold market signal")], nav="signal", priority="0.9")
