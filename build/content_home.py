"""Home page: built around the two flagship tools, My Gold Vault and the Gold Market Signal.
Everything else (prices, other tools, guides) supports them further down the page."""
import json, os, datetime
from html import escape as e
from registry import page, DOMAIN, BRAND, COMPANY, COMPANY_URL, TOOLS, ORG_ID, SITE_ID, org_node, REF, ref_mk, ref_stamp, ref_karat_g, money_ref, OZT_G, TOLA_G
import ui
from figs import melt
from content_guides import card, newest

HERE = os.path.dirname(__file__)
BRIEF = json.load(open(os.path.join(HERE, "..", "src", "static", "data", "market-brief.json"), encoding="utf-8"))

POP = [("/gold-price/aed/", "AED", "United Arab Emirates"), ("/gold-price/inr/", "INR", "India"), ("/gold-price/pkr/", "PKR", "Pakistan"), ("/gold-price/sar/", "SAR", "Saudi Arabia"),
       ("/gold-price/usd/", "USD", "United States"), ("/gold-price/gbp/", "GBP", "United Kingdom"), ("/gold-price/eur/", "EUR", "Eurozone"), ("/gold-price/bdt/", "BDT", "Bangladesh")]

HOME_FAQ = [
    ("What is My Gold Vault?", "A free tool that values every piece of gold you own. Answer five quick questions per piece, in your own units such as vori, tola or grams, and see each piece and your total valued at today's price, in your language. Use it without an account; sign in only if you want to save it."),
    ("What is the Gold Market Signal?", "A free reading of the gold market from our analysis desk. It combines a live technical analysis of the price with a brief on interest rates, the dollar, central banks, economic data and news, updated four times a day and scored from strong bearish to strong bullish. It describes conditions and is not investment advice."),
    ("What is the gold price per gram today?", "The price bar at the top of every page shows 24K, 22K, 21K, 18K and 14K gold per gram in your chosen currency, with its source. The live gold price page has per tola, per ounce and per kilo prices in 36 currencies."),
    ("How is the price of 22K gold calculated?", "Take the price of one gram of pure gold and multiply by 0.9167. Pure gold per gram is the spot price per troy ounce divided by 31.1034768, converted to your currency."),
    ("Does Gold Tally International predict gold prices?", "No. We report prices with their source and time, show the working behind every calculation, and never forecast prices or tell anyone to buy or sell."),
]


def ind(n):
    """Indian and Bangladeshi digit grouping: 6,10,222."""
    s = str(int(round(n)))
    if len(s) <= 3:
        return s
    head, tail, parts = s[:-3], s[-3:], []
    while len(head) > 2:
        parts.insert(0, head[-2:])
        head = head[:-2]
    if head:
        parts.insert(0, head)
    return ",".join(parts) + "," + tail


BN = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
# Bangladesh example uses BAJUS shop rates per gram (22K 17,955, 21K 17,145) and 1 vori = 11.664 g, 1 ana = 0.729 g, 1 rati = 0.1215 g
_bd = [("নেকলেস", "21K", "১ ভরি ১ আনা ৩ রতি", (11.664 + 0.729 + 3 * 0.1215) * 17145), ("ব্রেসলেট", "22K", "১ ভরি", 11.664 * 17955),
       ("পাকা Gold", "22K", "১২ আনা", 12 * 0.729 * 17955), ("আংটি", "21K", "২ আনা", 2 * 0.729 * 17145)]
_en = [("Necklace", "22K", "20 g", melt(20, 22)), ("Wedding ring", "18K", "6 g", melt(6, 18)), ("Gold coin", "24K", "1 oz", melt(31.1035, 24))]
_ae = [("سوار", "22K", "25 g", melt(25, 22, "AED")), ("سلسلة", "21K", "12 g", melt(12, 21, "AED")), ("خاتم", "18K", "5 g", melt(5, 18, "AED"))]
_in = [("हार", "22K", "2 tola", melt(2 * 11.6638, 22, "INR")), ("कंगन", "22K", "1.5 tola", melt(1.5 * 11.6638, 22, "INR")), ("सिक्का", "24K", "10 g", melt(10, 24, "INR"))]
SLIDES = [
    ("en", "ltr", "My Gold Vault", "Your gold is worth", f"${sum(x[3] for x in _en):,.0f}", [(a, b, c, f"${d:,.0f}") for a, b, c, d in _en], "United States · US dollars"),
    ("bn", "ltr", "আমার Gold ভল্ট", "আপনার Gold-এর মোট মূল্য", "৳" + ind(sum(x[3] for x in _bd)).translate(BN), [(a, b, c, "৳" + ind(d).translate(BN)) for a, b, c, d in _bd], "Bangladesh · BAJUS shop rate"),
    ("ar", "rtl", "خزنة الذهب الخاصة بي", "قيمة الذهب الخاص بك", "AED " + f"{sum(x[3] for x in _ae):,.0f}", [(a, b, c, f"AED {d:,.0f}") for a, b, c, d in _ae], "UAE · dirhams"),
    ("hi", "ltr", "मेरा Gold खज़ाना", "आपके Gold की कुल कीमत", "₹" + ind(sum(x[3] for x in _in)), [(a, b, c, "₹" + ind(d)) for a, b, c, d in _in], "India · tola"),
]
ICONS = ["◆", "◎", "▣", "○"]


def slide(i, s):
    lang, d, title, tlabel, total, items, note = s
    rows = "".join(f'<li style="--i:{j}"><i>{ICONS[j % 4]}</i><span><b>{e(a)}</b><small>{b} · {e(c)}</small></span><em>{e(v)}</em></li>' for j, (a, b, c, v) in enumerate(items))
    return (f'<div class="vm-slide{" on" if i == 0 else ""}" lang="{lang}" dir="{d}"><p class="vm-t">{e(title)}</p><div class="vm-total"><span>{e(tlabel)}</span><b>{total}</b>'
            f'<div class="vm-bar"><i></i><i></i><i></i></div></div><ul class="vm-items">{rows}</ul><p class="vm-note" dir="ltr">Example · {e(note)}</p></div>')


phone = (f'<div class="vm-phone" id="vmock" aria-hidden="true"><div class="vm-notch"></div><div class="vm-screen">'
         + "".join(slide(i, s) for i, s in enumerate(SLIDES)) + '<div class="vm-dots"><i class="on"></i><i></i><i></i><i></i></div></div></div>')

LANGS = ["English", "বাংলা", "हिन्दी", "اردو", "العربية", "فارسی", "Türkçe", "Bahasa Indonesia", "Bahasa Melayu", "中文", "Español", "Français", "Português", "Русский", "Deutsch"]
lang_strip = "".join(f"<span>{l}</span>" for l in LANGS)

f = BRIEF["fundamental"]["score"]
now = datetime.datetime.now(datetime.timezone.utc)
nxt = next((x for x in BRIEF["calendar"] if datetime.datetime.fromisoformat(x["when"].replace("Z", "+00:00")) > now), None)
forces = "".join(f'<li class="hs-{x["direction"]}"><i></i>{e(x["name"])}<b>{x["direction"].capitalize()}</b></li>' for x in sorted(BRIEF["factors"], key=lambda x: -x["weight"])[:4])
ticks = "".join(f'<line x1="150" y1="{6 if k % 5 == 0 else 10}" x2="150" y2="16" transform="rotate({k * 6} 150 150)"/>' for k in range(60))


def band_label(s):
    for hi, name in ((-1.2, "Strong bearish"), (-0.4, "Bearish"), (0.4, "Neutral"), (1.2, "Bullish"), (9, "Strong bullish")):
        if s <= hi:
            return name


more = [t for t in TOOLS if t[0] not in ("/my-gold/", "/gold-market-signal/")]
more_html = "".join(f'<a href="{h}"><b>{e(n)}</b><span>{e(d)}</span></a>' for h, n, d, _ in more)

nxt_html = ""
if nxt:
    nxt_html = (f'<div class="hs-next"><p>Next market event</p><b>{e(nxt["event"])}</b><time datetime="{nxt["when"]}" data-lt>{nxt["when"][:16].replace("T", " ")} UTC</time>'
                f'<div class="sx-cd" data-cd="{nxt["when"]}"><span><b>--</b>d</span><span><b>--</b>h</span><span><b>--</b>m</span><span><b>--</b>s</span></div></div>')

def today_strip():
    """Answer-first price strip at the top of the home page (A33, 11 Dec, task 202612101734): searchers for
    "gold price for today" see spot per ounce and per gram, the time and karat rows before anything else.
    data-board="compact" lets app.js repaint it live in the visitor's currency; the HTML carries the dated reference price."""
    oz = money_ref(REF["oz"]) if REF else "…"
    g = money_ref(REF["oz"] / OZT_G) if REF else "…"
    rows = "".join(f"<tr><th scope=row>{k}K <small>{m}</small></th>" + (f"<td>{money_ref(ref_karat_g(k))}</td><td>{money_ref(ref_karat_g(k) * TOLA_G)}</td>" if REF else "<td>…</td><td>…</td>") + "</tr>"
                   for k, m in ui.KARATS)
    return f'''<section class="h2-today" data-board="compact" aria-label="Gold price today"><div class="wrap h2-today-grid">
<div><p class="h2-today-k">Gold price today</p>
<p class="h2-today-a"><strong>Spot gold <span data-o="oz">{oz}</span> per troy ounce, 24K <span data-o="g">{g}</span> per gram</strong> <span data-o="change"></span></p>
<p class="h2-today-n">Currency: <span data-o="curname">US dollar</span>. Before tax, dealer premium and making charges. Change currency from the menu at the top. <a href="/gold-price/">Gold price in 36 currencies</a> · <a href="/gold-price/usd/">USA</a> · <a href="/gold-price/inr/">India</a> · <a href="/gold-price/aed/">UAE</a> · <a href="/gold-price/pkr/">Pakistan</a></p>
<div class="stamp" data-stamp>{ref_stamp(note=False)}</div></div>
<div class="tbl-wrap"><table class="tbl h2-today-t"><caption class="sr">Gold price today by karat</caption><thead><tr><th scope=col>Karat</th><th scope=col>Per gram</th><th scope=col>Per tola</th></tr></thead><tbody data-o="rows">{rows}</tbody></table></div>
</div></section>'''


# Spot chip: the dated reference price in the HTML instead of "…" (A34, 13 Dec); signal.js replaces both with live figures.
_sg_ref = f"${REF['oz']:,.2f}" if REF else "…"
_sg_day = ("reported " + REF["updated"].strftime("%d %b").lstrip("0")) if REF else ""
body = f'''<div class="home2">
{today_strip()}
<section class="h2-hero"><canvas id="sx-flow" aria-hidden="true"></canvas><div class="sx-grid-bg" aria-hidden="true"></div>
<div class="wrap h2-grid">
<div class="h2-copy">
<p class="sx-kicker"><span class="sx-ping"></span>Two free tools for everyone who owns or follows gold</p>
<h1>Know what your gold is worth. <span class="sx-shine">Understand what moves it.</span></h1>
<p class="sx-lede">Value every piece you own, in your own units and language, with My Gold Vault. Then see what is pushing the gold price today with the Gold Market Signal. Free, live, and no sign-up needed.</p>
<div class="h2-pick">
<a class="h2-card h2-card-v" href="/my-gold/"><span class="h2-n">01</span><span class="h2-ic">{{VAULT_ICON}}</span><span><b>My Gold Vault</b><small>Value every piece you own, live</small></span><i>→</i></a>
<a class="h2-card h2-card-s" href="/gold-market-signal/"><span class="h2-n">02</span><span class="h2-ic">{{SIGNAL_ICON}}</span><span><b>Gold Market Signal</b><small>A clear reading of the market, updated daily</small></span><i>→</i></a>
</div>
<p class="h2-trust"><span>15 languages</span><span>Vori, tola, grams and more</span><span>Sources on every figure</span></p>
</div>
<div class="h2-visual">{phone}
<a class="hs-float" href="/gold-market-signal/" aria-label="Open the Gold Market Signal"><div class="hs-mini"><div class="sx-arc"></div><svg viewBox="0 0 300 300" aria-hidden="true"><g class="sx-needle" data-sig="needle"><path d="M146 150 L150 52 L154 150 Z"/><circle cx="150" cy="150" r="12"/></g></svg></div>
<span><small>Market signal · live</small><b data-sig="label">{band_label(f)}</b><em data-sig="score">…</em></span></a>
</div>
</div></section>

<section class="h2-sec h2-vault"><div class="wrap h2-split">
<div class="rv"><p class="h2-num">01</p><p class="sx-eye sx-eye-d">My Gold Vault</p>
<h2>All your gold, valued live. Piece by piece.</h2>
<p class="h2-p">Most families know what they paid for their gold, not what it is worth today. Add each necklace, bangle, ring, coin or bar in the units you actually use, and the vault values every piece and your total at today's price.</p>
<ul class="h2-feats">
<li><b>Your units.</b> Vori, ana and rati, tola, grams or troy ounces.</li>
<li><b>Local shop rates.</b> In Bangladesh, BAJUS rates with exchange and cash values shown.</li>
<li><b>Your language.</b> 15 languages, chosen for your country automatically.</li>
<li><b>Private by default.</b> Use it without an account. Sign in only to save it across devices.</li>
</ul>
<div class="sx-cta"><a class="btn v-big" href="/my-gold/">Open My Gold Vault, free</a><a class="btn btn-line" href="/my-gold/#example">See an example</a></div>
</div>
<div class="h2-steps rv" style="--d:120ms">
<div class="h2-step"><span>1</span><div><b>Add a piece</b><p>Necklace, bangle, ring, chain, earrings, coin or bar.</p><div class="h2-tiles"><i>Necklace</i><i>Bangle</i><i>Ring</i><i>Coin</i><i>Bar</i></div></div></div>
<div class="h2-step"><span>2</span><div><b>Answer five quick questions</b><p>Type, weight, karat, stones, and when you bought it.</p><div class="h2-q"><i style="--w:100%"></i></div></div></div>
<div class="h2-step"><span>3</span><div><b>See it valued, live</b><p>Each piece and your total at today's price, with charts, karat breakdown and zakat.</p><div class="h2-bars"><i style="--h:60%"></i><i style="--h:85%"></i><i style="--h:45%"></i><i style="--h:70%"></i><i style="--h:95%"></i></div></div></div>
</div>
</div>
<div class="h2-langs" aria-label="Available languages"><div>{lang_strip}{lang_strip}</div></div>
</section>

<section class="h2-sec h2-signal sx" id="hsig" data-fund="{f}" data-updated="{BRIEF["updated"]}"><div class="wrap h2-split h2-split-r">
<div class="h2-gauge rv">
<div class="sx-core"><div class="sx-ring-out"><svg viewBox="0 0 300 300" aria-hidden="true"><g class="sx-tickring">{ticks}</g></svg></div>
<div class="sx-arc"></div><div class="sx-arc-glow"></div>
<svg class="sx-needle-svg" viewBox="0 0 300 300" aria-hidden="true"><g id="sg-needle" class="sx-needle"><path d="M146 150 L150 44 L154 150 Z"/><circle cx="150" cy="150" r="8"/></g></svg>
<div class="sx-center"><span class="sx-cl">Overall</span><b id="sg-score" class="sx-num">0.00</b><strong id="sg-label">{band_label(f)}</strong><span id="sg-conf" class="sx-conf">Calculating</span></div>
<span class="sx-end sx-end-l">Bearish</span><span class="sx-end sx-end-r">Bullish</span><div class="sx-status" id="sg-status">Connecting to live data</div></div>
<div class="sx-chips h2-chips"><div class="sx-chip"><span>Spot gold</span><b id="sg-price" class="sx-num">{_sg_ref}</b><em id="sg-chg">{_sg_day}</em></div><div class="sx-chip"><span>Technical</span><b id="sg-tech-l">…</b><em id="sg-tech-s"></em></div><div class="sx-chip"><span>Fundamental</span><b>{band_label(f)}</b><em>{f:+.2f}</em></div></div>
</div>
<div class="rv" style="--d:120ms"><p class="h2-num">02</p><p class="sx-eye">Gold Market Signal</p>
<h2>The gold market, read for you. Four times a day.</h2>
<p class="h2-p">Our analysis desk reads central bank decisions, economic data and financial news, and a live engine reads the price chart. Together they give one clear reading, with every reason and source shown.</p>
<div class="hs-brief"><p class="hs-k">Latest market brief <span id="sg-ago">{BRIEF["updated"][:10]}</span></p><b>{e(BRIEF["headline"])}</b><ul class="hs-forces">{forces}</ul></div>
{nxt_html}
<div class="sx-cta"><a class="btn v-big" href="/gold-market-signal/">Open the Market Signal</a><a class="btn sx-btn-glass" href="/gold-market-signal/#how">How it works</a></div>
<p class="sx-disc">A reading of market conditions, not advice to buy or sell.</p>
</div>
</div></section>

<section class="h2-sec h2-prices"><div class="wrap">
<div class="sec-head"><div><p class="sx-eye sx-eye-d">Live prices</p><h2>Gold price in your currency</h2><p>24K and 22K per gram in the markets our readers ask about most.</p></div><a class="btn btn-line" href="/gold-price/">All 36 currencies</a></div>
<div class="markets" data-markets="{",".join(c for _, c, _ in POP)}" data-base="{{CURBASE}}" data-suffix="{{CURSUFFIX}}">{"".join(f'<a class="mk" href="{h}">{ref_mk(c, n)}</a>' for h, c, n in POP)}</div>
</div></section>

<section class="h2-sec h2-more"><div class="wrap">
<div class="sec-head"><div><p class="sx-eye sx-eye-d">More free tools</p><h2>Every other gold calculation</h2></div><a class="btn btn-ink" href="/tools/">All tools</a></div>
<div class="h2-tools">{more_html}</div>
</div></section>

<section class="band band-ink"><div class="wrap">
<div class="sec-head"><div><h2>Latest guides</h2><p>Plain answers to the questions people ask most, with the working shown. New guides every day.</p></div><a class="btn" href="/guides/">All guides</a></div>
<div class="ggrid">{"".join(card(x) for x in newest(4))}</div>
</div></section>

<section class="band band-cream2"><div class="wrap two">
<div><h2>Numbers first. Sources always.</h2><p class="muted mt1">Every price names its source and time. Every tool shows its formula with your numbers. We never forecast prices or tell anyone to buy or sell.</p>
<p class="mt2"><a class="btn btn-ink" href="/methodology/">Our methodology</a></p></div>
<div class="faq">{"".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in HOME_FAQ)}</div></div></section>

<section class="band band-gold" id="alerts"><div class="wrap alert-grid">
<div><h2>Get a price alert</h2><p class="mt1">Choose a price per gram in your currency. We email you once when 24K gold reaches it, and you can add a short weekly summary of prices and new guides.</p></div>
{ui.alert_form("home-al")}
</div></section>
</div>
<script src="{{SIGNAL_JS}}" defer></script>'''

VAULT_ICON = '<svg viewBox="0 0 40 40" aria-hidden="true" focusable="false"><rect x="5" y="7" width="30" height="26" rx="5" fill="none" stroke="currentColor" stroke-width="2.4"/><circle cx="20" cy="20" r="6" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M20 14v-2M20 28v-2M14 20h-2M28 20h-2" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>'
SIGNAL_ICON = '<svg viewBox="0 0 40 40" aria-hidden="true" focusable="false"><path d="M7 28a13 13 0 0 1 26 0" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/><path d="M20 28 27 16" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/><circle cx="20" cy="28" r="2.6" fill="currentColor"/></svg>'
body = body.replace("{VAULT_ICON}", VAULT_ICON).replace("{SIGNAL_ICON}", SIGNAL_ICON)

def home_desc():
    """Dated spot and per gram figures first in the snippet (A41, 17 Dec, row 2): the home page is seen for
    "gold price for today" (5.2) and "gold rate today", so the description opens with the answer; refreshed at every build."""
    if not REF:
        return "Value all your gold live in vori, tola or grams with My Gold Vault, and read the market with our free Gold Market Signal. Live prices in 36 currencies."
    day = f'{REF["updated"].day} {REF["updated"].strftime("%b")}'
    return (f"{day}: spot gold {money_ref(REF['oz'])} an ounce, 24K {money_ref(ref_karat_g(24))} a gram, 22K {money_ref(ref_karat_g(22))}. "
            "Live prices in 36 currencies, and value your own gold free.")


page("/", "Gold Price Today: Spot Per Ounce, 24K to 9K Per Gram, Tola",
     home_desc(),
     body, schema=[
         org_node(),
         {"@context": "https://schema.org", "@type": "WebApplication", "@id": DOMAIN + "/my-gold/#app", "name": "My Gold Vault", "url": DOMAIN + "/my-gold/", "applicationCategory": "FinanceApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "inLanguage": ["en", "bn", "hi", "ur", "ar", "fa", "tr", "id", "ms", "zh", "es", "fr", "pt", "ru", "de"],
          "description": "Value every piece of gold you own, in vori, tola, grams or ounces, at today's price, in 15 languages.", "publisher": {"@id": DOMAIN + "/#org"}},
         {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE_ID, "name": BRAND, "url": DOMAIN + "/", "inLanguage": "en", "description": "Value your gold live and read the gold market clearly.", "publisher": {"@id": ORG_ID}},
         {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in HOME_FAQ]}],
     nav=None, priority="1.0")
