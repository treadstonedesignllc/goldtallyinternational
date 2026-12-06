"""Home page."""
from registry import page, DOMAIN, BRAND, COMPANY, COMPANY_URL, tool_grid
import art, ui
from content_guides import G, card, newest
from registry import TOOLS as _T
_n_tools = {8: "Eight", 9: "Nine", 10: "Ten", 11: "Eleven", 12: "Twelve"}.get(len(_T), str(len(_T)))

POP = [("/gold-price/aed/", "Gold rate in Dubai"), ("/gold-price/inr/", "Gold rate in India"), ("/gold-price/pkr/", "Gold rate in Pakistan"),
       ("/gold-price/usd/", "Gold price in USD"), ("/gold-price/gbp/", "Gold price in GBP"), ("/gold-price/sar/", "Saudi Arabia"),
       ("/gold-price/eur/", "Gold price in EUR"), ("/gold-price/cad/", "Canada"), ("/gold-price/aud/", "Australia"), ("/gold-price/bdt/", "Bangladesh")]

TRUST_ICON = {
    "src": '<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="10" fill="#0F0E0C"/><circle cx="20" cy="20" r="9" fill="none" stroke="#E4C77F" stroke-width="2.5"/><path d="M20 15v5l3 3" stroke="#C9A24B" stroke-width="2.5" fill="none" stroke-linecap="round"/></svg>',
    "fx": '<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="10" fill="#0F0E0C"/><text x="20" y="26" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="15" fill="#E4C77F">f(x)</text></svg>',
    "no": '<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="10" fill="#0F0E0C"/><polyline points="10,26 17,19 22,23 30,14" fill="none" stroke="#C9A24B" stroke-width="2.5" stroke-linecap="round"/><line x1="10" y1="12" x2="30" y2="30" stroke="#E4C77F" stroke-width="2.5" stroke-linecap="round"/></svg>',
}


HOME_FAQ = [
    ("What is the gold price per gram today?", "The live board at the top of this page shows the price per gram for 24K, 22K, 21K, 18K and 14K gold in your chosen currency, with its source and update time. Change currency from the menu at the top of any page."),
    ("How is the price of 22K gold calculated?", "Take the price of one gram of pure gold and multiply by 0.9167. Pure gold per gram is the spot price per troy ounce divided by 31.1034768, converted to your currency."),
    ("How much is 1 tola of gold in grams?", "One tola is 11.6638 grams. The price per tola is the price per gram multiplied by 11.6638."),
    ("Why do gold buyers offer less than the price shown?", "The prices shown are spot-based. Buyers deduct refining costs and their margin, so they pay a percentage of melt value. Use the gold value calculator to see what any offer is worth as a share of melt."),
    ("Does Gold Tally International predict gold prices?", "No. We report prices with their source and time and show the working behind every calculation. We never forecast prices or tell anyone to buy or sell."),
]

body = f'''<style>
.hero .tool{{grid-template-columns:minmax(0,1fr) minmax(0,.92fr)}}
.hero .tool-in,.hero .tool-out{{padding:20px}}
.hero .tool .fgrid{{grid-template-columns:minmax(0,1fr)}}
.hero .tool .big{{font-size:clamp(32px,3.2vw,42px)}}
.hero .tool .note,.hero .tool-out .stamp{{display:none}}
.hero h1{{font-size:clamp(34px,3.7vw,50px)}}
.hero .tool .formula{{font-size:13px;padding:11px 13px}}
.hero .seg span{{min-width:46px;height:40px;padding:0 9px}}
.chips{{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 22px}}
.chips a{{background:var(--paper);border:1px solid var(--line);padding:7px 13px;border-radius:999px;text-decoration:none;font-weight:600;font-size:14px;white-space:nowrap}}
.chips a:hover{{background:var(--ink);color:var(--gold-l);border-color:var(--ink)}}
.pop{{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px}}
.pop a{{display:flex;justify-content:space-between;align-items:center;gap:8px;background:var(--ink);color:#fff;text-decoration:none;padding:15px 16px;border-radius:12px;font-weight:600;font-size:15px}}
.pop a::after{{content:"→";color:var(--gold)}}
.pop a:hover{{background:var(--ink3)}}
@media (max-width:1000px){{.pop{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@media (max-width:620px){{.hero .tool{{grid-template-columns:minmax(0,1fr)}}}}
</style>
<section class="hero"><div class="wrap hero-grid">
<div><h1>Every gold calculation, in one place.</h1>
<p class="lede">Gold prices in every major currency, what your gold is really worth, the true jewellery bill and zakat in seconds. Numbers first, sources always.</p>
<div class="chips"><a href="/gold-price/">22K price per gram</a><a href="/guides/tola-to-grams/">Tola to grams</a><a href="/tools/zakat-on-gold-calculator/">Zakat on gold</a><a href="/tools/dubai-vs-home-gold-price/">Dubai or home?</a></div>
{ui.value_tool("h", heading=False)}
</div>
<div>{ui.board(False)}<p class="small muted mt1" style="margin-bottom:0">Spot-based prices before tax and making charges. <a href="/gold-price/">Full price table and chart</a></p></div>
</div></section>

<section class="band v-promo"><div class="wrap v-promo-grid">
<div><p class="v-kicker"><span class="v-live-dot"></span><span data-i18n="nav_vault">My Gold</span></p>
<h2>What is all your gold worth today?</h2>
<p class="lede">Add each necklace, ring, bangle or bar in your own units, such as vori, tola or grams. See every piece valued live, your total, and what a shop would pay. In your language.</p>
<p class="mt2"><a class="btn v-big" href="/my-gold/">Open My Gold Vault</a></p></div>
<div class="v-promo-cards" aria-hidden="true"><div class="vp-total"><span>Your gold is worth</span><b>৳6,10,222</b><small>Example</small></div>
<div class="vp-item"><i></i><span>Necklace · 21K</span><b>1 vori 1 ana 3 rati</b></div><div class="vp-item"><i></i><span>Bracelet · 22K</span><b>1 vori</b></div></div>
</div></section>

<section class="band band-cream2"><div class="wrap">
<div class="sec-head"><div><h2>{_n_tools} tools for every gold question</h2><p>From the price of a gram to the bill at the counter. Every tool shows its formula with your numbers.</p></div><a class="btn btn-ink" href="/tools/">All tools</a></div>
{tool_grid(lambda x: x)}
</div></section>

<section class="band" style="padding-top:clamp(36px,5vw,64px);padding-bottom:clamp(36px,5vw,64px)"><div class="wrap">
<div class="sec-head"><div><h2>Gold price in your currency</h2><p>24K and 22K per gram in the markets our readers ask about most. Select a market for per tola, per ounce and per kilo prices.</p></div><a class="btn btn-line" href="/gold-price/">All 36 currencies</a></div>
<div class="markets" data-markets="AED,INR,PKR,SAR,USD,GBP,EUR,BDT" data-base="{{CURBASE}}" data-suffix="{{CURSUFFIX}}"><a class="mk" href="/gold-price/aed/"><span class="mk-h"><b>AED</b><small>United Arab Emirates</small></span><span class="mk-v">…<small>24K per gram</small></span><span class="mk-s">22K …</span></a><a class="mk" href="/gold-price/inr/"><span class="mk-h"><b>INR</b><small>India</small></span><span class="mk-v">…<small>24K per gram</small></span><span class="mk-s">22K …</span></a><a class="mk" href="/gold-price/pkr/"><span class="mk-h"><b>PKR</b><small>Pakistan</small></span><span class="mk-v">…<small>24K per gram</small></span><span class="mk-s">22K …</span></a><a class="mk" href="/gold-price/sar/"><span class="mk-h"><b>SAR</b><small>Saudi Arabia</small></span><span class="mk-v">…<small>24K per gram</small></span><span class="mk-s">22K …</span></a><a class="mk" href="/gold-price/usd/"><span class="mk-h"><b>USD</b><small>United States</small></span><span class="mk-v">…<small>24K per gram</small></span><span class="mk-s">22K …</span></a><a class="mk" href="/gold-price/gbp/"><span class="mk-h"><b>GBP</b><small>United Kingdom</small></span><span class="mk-v">…<small>24K per gram</small></span><span class="mk-s">22K …</span></a><a class="mk" href="/gold-price/eur/"><span class="mk-h"><b>EUR</b><small>Eurozone</small></span><span class="mk-v">…<small>24K per gram</small></span><span class="mk-s">22K …</span></a><a class="mk" href="/gold-price/bdt/"><span class="mk-h"><b>BDT</b><small>Bangladesh</small></span><span class="mk-v">…<small>24K per gram</small></span><span class="mk-s">22K …</span></a></div>
</div></section>

<section class="band band-cream2"><div class="wrap two" style="align-items:center">
<div class="prose"><h2>Know your karat</h2><p>Karat tells you how much of a piece is pure gold. Every price on Gold Tally International starts from pure gold and multiplies by purity. Here is how much gold each grade really contains, with the hallmark you will find stamped inside.</p>
<p><a class="btn btn-ink" href="/tools/karat-purity-converter/">Open the karat converter</a></p></div>
<div class="kscale anim" aria-label="Gold content by karat"><a class="ks-row" href="/gold-price/24k/"><span class="ks-k">24K</span><span class="ks-bar"><i style="width:100%"></i></span><span class="ks-m">999</span><span class="ks-p">99.9%</span></a><a class="ks-row" href="/gold-price/22k/"><span class="ks-k">22K</span><span class="ks-bar"><i style="width:91.67%"></i></span><span class="ks-m">916</span><span class="ks-p">91.67%</span></a><a class="ks-row" href="/gold-price/21k/"><span class="ks-k">21K</span><span class="ks-bar"><i style="width:87.5%"></i></span><span class="ks-m">875</span><span class="ks-p">87.5%</span></a><a class="ks-row" href="/gold-price/18k/"><span class="ks-k">18K</span><span class="ks-bar"><i style="width:75%"></i></span><span class="ks-m">750</span><span class="ks-p">75%</span></a><a class="ks-row" href="/gold-price/14k/"><span class="ks-k">14K</span><span class="ks-bar"><i style="width:58.5%"></i></span><span class="ks-m">585</span><span class="ks-p">58.5%</span></a><a class="ks-row" href="/gold-price/10k/"><span class="ks-k">10K</span><span class="ks-bar"><i style="width:41.7%"></i></span><span class="ks-m">417</span><span class="ks-p">41.7%</span></a><a class="ks-row" href="/gold-price/9k/"><span class="ks-k">9K</span><span class="ks-bar"><i style="width:37.5%"></i></span><span class="ks-m">375</span><span class="ks-p">37.5%</span></a></div>
</div></section>

<section class="band band-ink"><div class="wrap">
<div class="sec-head"><div><h2>Latest guides</h2><p>Finished, plain-English answers to the questions people ask most, with the working shown.</p></div><a class="btn" href="/guides/">All guides</a></div>
<div class="ggrid">{"".join(card(x) for x in newest(4))}</div>
</div></section>

<section class="band"><div class="wrap">
<div class="sec-head"><div><h2>Numbers first. Sources always.</h2><p>How Gold Tally International earns your trust, one figure at a time.</p></div><a class="btn btn-line" href="/methodology/">Our methodology</a></div>
<div class="trust">
<div>{TRUST_ICON["src"]}<h3>Source and time on every price</h3><p>Every figure names where it comes from and when it was updated. Example figures are always labelled as examples.</p></div>
<div>{TRUST_ICON["fx"]}<h3>Formulas you can check</h3><p>Each tool shows its formula filled in with your numbers, so you can follow the working and repeat it by hand.</p></div>
<div>{TRUST_ICON["no"]}<h3>No predictions, no hype</h3><p>We never forecast prices or tell you to buy. Sponsors and affiliate links are labelled and kept out of every calculator.</p></div>
</div></div></section>

<section class="band band-cream2"><div class="wrap two">
<div><h2>Gold questions, answered</h2><p class="muted mt1">Short answers to what people ask us most. Each one links to the tool or guide with the full working.</p>
<p class="mt2"><a class="btn btn-ink" href="/guides/">Read the guides</a></p></div>
<div class="faq">{"".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in HOME_FAQ)}</div></div></section>

<section class="band band-gold" id="alerts"><div class="wrap alert-grid">
<div><h2>Get a price alert</h2><p class="mt1">Choose a price per gram in your currency. We email you once when 24K gold reaches it, and you can add a short weekly summary of prices and new guides.</p></div>
{ui.alert_form("home-al")}
</div></section>'''

page("/", "Gold price today and gold calculators: Gold Tally International", "Live gold prices in 30+ currencies, gold value, jewellery price and zakat calculators, unit converter and clear guides. Every number shows its source.",
     body, schema=[
         {"@context": "https://schema.org", "@type": "Organization", "name": BRAND, "url": DOMAIN + "/", "logo": DOMAIN + "/assets/img/logo-512.png",
          "parentOrganization": {"@type": "Organization", "name": COMPANY, "url": COMPANY_URL}},
         {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": DOMAIN + "/", "description": "Every gold calculation, in one place."},
         {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in HOME_FAQ]}],
     nav=None, priority="1.0")
