"""My Gold Vault page."""
from registry import page, DOMAIN, BRAND, REF, REF_FX, OZT_G, PURITY, money_ref

VAULT_DOOR = '''<svg class="vdoor anim" viewBox="0 0 400 400" role="img" aria-label="Gold vault">
<defs><radialGradient id="vdg" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#F7E3A6"/><stop offset=".45" stop-color="#C9A24B"/><stop offset="1" stop-color="#5B4512"/></radialGradient>
<linearGradient id="vds" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2B2822"/><stop offset="1" stop-color="#0F0E0C"/></linearGradient></defs>
<circle cx="200" cy="200" r="190" fill="url(#vds)" stroke="#3A362E" stroke-width="2"/>
<circle cx="200" cy="200" r="160" fill="none" stroke="url(#vdg)" stroke-width="18"/>
<g class="vd-bolts">''' + "".join(f'<circle cx="{200 + 175 * __import__("math").cos(a * 3.14159 / 6):.1f}" cy="{200 + 175 * __import__("math").sin(a * 3.14159 / 6):.1f}" r="6" fill="#C9A24B"/>' for a in range(12)) + '''</g>
<g class="vd-dial"><circle cx="200" cy="200" r="96" fill="url(#vdg)"/><circle cx="200" cy="200" r="74" fill="#1C1A16"/>
''' + "".join(f'<line x1="{200 + 80 * __import__("math").cos(a * 3.14159 / 20):.1f}" y1="{200 + 80 * __import__("math").sin(a * 3.14159 / 20):.1f}" x2="{200 + 90 * __import__("math").cos(a * 3.14159 / 20):.1f}" y2="{200 + 90 * __import__("math").sin(a * 3.14159 / 20):.1f}" stroke="#0F0E0C" stroke-width="3"/>' for a in range(40)) + '''
<path d="M200 140v40M200 220v40M140 200h40M220 200h40" stroke="#C9A24B" stroke-width="10" stroke-linecap="round"/><circle cx="200" cy="200" r="16" fill="#E4C77F"/></g>
<g class="vd-glint"><path d="M80 120 A150 150 0 0 1 150 60" fill="none" stroke="#FFF3CE" stroke-width="5" stroke-linecap="round" opacity=".55"/></g>
</svg>'''

body = f'''<div id="vault" class="vault">
<section class="v-hero"><div class="wrap v-hero-grid">
<div>{{CRUMBS}}<p class="v-kicker"><span class="v-live-dot"></span><span data-i18n="live">Live</span></p>
<h1 data-v="title">My Gold Vault</h1>
<p class="lede" data-v="sub">Add each piece of gold you own. See what it is worth today, piece by piece and in total.</p>
<div class="v-cta"><button type="button" class="btn v-big" data-add data-v="add">Add a piece of gold</button><button type="button" class="btn btn-ghost" data-example data-v="try_ex">See an example</button></div></div>
<div class="v-door-wrap">{VAULT_DOOR}</div>
</div></section>

<section class="v-main"><div class="wrap">
<div id="v-example" class="v-exbar" hidden><span data-v="example"></span><button type="button" class="btn" data-clear-ex data-v="clear_ex"></button></div>

<div id="v-empty" class="v-empty"><div class="v-empty-art" aria-hidden="true"><svg viewBox="0 0 80 72"><defs><linearGradient id="ve" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F7E3A6"/><stop offset="1" stop-color="#8E6A22"/></linearGradient></defs><ellipse cx="40" cy="42" rx="27" ry="23" fill="none" stroke="url(#ve)" stroke-width="9"/></svg></div>
<h2 data-v="empty_t">Your vault is empty</h2><p data-v="empty_b">Add your first piece. It takes five quick questions.</p>
<button type="button" class="btn v-big" data-add data-v="add">Add a piece of gold</button></div>

<div id="v-dash" class="v-dash" hidden>
<div class="v-row1">
<div class="v-total-card"><div class="v-glow" aria-hidden="true"></div>
<p class="v-lbl"><span data-v="total">Your gold is worth</span> <span id="v-live" class="v-live" hidden><i></i><span data-i18n="live">Live</span></span></p>
<div id="v-total" class="v-total">…</div>
<p class="v-basis" id="v-basis"></p>
<p id="v-change" class="v-change"></p>
<p id="v-gain" class="v-change" hidden></p>
<div class="v-stats"><div><span data-v="pure">Pure gold</span><b id="v-pure"></b></div><div><span data-v="weight_total">Total weight</span><b id="v-weight"></b></div><div><span>&nbsp;</span><b id="v-count"></b></div></div>
<button type="button" class="btn v-add2" data-add data-v="add">Add a piece of gold</button>
</div>
<div class="v-card v-compare-card"><div id="v-compare" class="v-compare"></div></div>
</div>

<div id="v-items" class="v-items"></div>

<div class="v-row3">
<div class="v-card"><h3 data-v="by_item">Value by piece</h3><div class="v-donut-wrap"><div id="v-donut" class="v-donut"></div><ul id="v-legend" class="v-legend"></ul></div></div>
<div class="v-card"><h3 data-v="by_karat">Value by karat</h3><div id="v-karats" class="v-karats"></div></div>
<div class="v-card v-zakat-card"><h3 data-v="zakat">Zakat</h3><div id="v-zakat"></div></div>
</div>

<div class="v-card v-hist-card"><div class="v-hist-head"><h3 data-v="history">Your gold over time</h3><span id="v-hist-chg"></span></div><p class="v-note" id="v-hist-note"></p><div id="v-hist" class="v-hist"></div></div>
<p id="v-src" class="v-src"></p>
</div>

<div id="v-account" class="v-card v-account"></div>
<div id="v-next" class="v-card v-next" hidden><h3 data-v="next_t">What next</h3><ul class="v-next-l"><li><a href="/alerts/" data-v="next_alert">Get an email when 24K gold reaches your price</a></li><li><a href="/gold-market-signal/" data-v="next_signal">See what is moving the gold market</a></li></ul></div>
</div></section>

<div id="v-wizard" class="vw" hidden role="dialog" aria-modal="true" aria-labelledby="vw-title">
<div class="vw-card"><div class="vw-head"><span class="vw-step" id="vw-title"></span><button type="button" class="vw-close" aria-label="Close">×</button></div>
<div class="vw-bar"><i></i></div>
<div class="vw-body"></div>
<div class="vw-foot"><button type="button" class="btn btn-ghost vw-back" data-v="back">Back</button><span><button type="button" class="btn btn-ghost vw-skip" data-v="skip" hidden>Skip</button> <button type="button" class="btn vw-next" data-v="next">Next</button></span></div>
</div></div>
</div>
<script src="{{VAULT_JS}}" defer></script>'''

# Server-rendered explainer (A29, task 202612090525 from A34): the app above is built by vault.js, so crawlers
# that do not run scripts read about 80 words. This block states what the vault does, the units and karats it
# accepts with their gram and purity figures (the same numbers vault.js and calc.js use), the formula, where
# prices come from, where the pieces are stored, and the questions people ask. English only; the app keeps
# its 15 languages.
UNIT_ROWS = [
    ("Gram", "1 g", "Everywhere; the default outside South Asia"),
    ("Troy ounce", "31.1035 g", "Coins, bars and world prices"),
    ("Tola", "11.6638 g", "India, Pakistan and Nepal"),
    ("Masha", "0.97198 g (1/12 tola)", "India and Pakistan, with the tola"),
    ("Ratti", "0.1215 g (1/8 masha)", "India and Pakistan, with the tola"),
    ("Vori (bhori)", "11.664 g", "Bangladesh, as BAJUS publishes it"),
    ("Ana", "0.729 g (1/16 vori)", "Bangladesh, with the vori"),
    ("Rati", "0.1215 g (1/6 ana)", "Bangladesh, with the vori"),
    ("Point", "0.01215 g (1/10 rati)", "Bangladesh, with the vori"),
]
KARAT_ROWS = [(24, "99.9%", "999"), (22, "91.67%", "916"), (21, "87.5%", "875"), (18, "75%", "750"), (14, "58.5%", "585"), (10, "41.7%", "417"), (9, "37.5%", "375")]

VAULT_FAQ = [
    ("Is My Gold Vault free?", "Yes. You can add as many pieces as you like without an account and without paying."),
    ("Where are my pieces stored?", "In your own browser, on your device. Nothing is sent to us unless you choose to sign in with your email, which saves your pieces to your account so you can see them on another device. Clearing your browser data removes pieces that are stored only in the browser."),
    ("Can I enter weight in vori, tola or ounces?", "Yes. Choose grams, troy ounces, tola with masha and ratti, or vori with ana, rati and point. The vault converts every entry to grams with the figures in the table on this page and shows the gram total."),
    ("Why is a shop's price different from the vault's international value?", "The international value is the pure gold in your piece at the world spot price, before any making charge, dealer margin or tax. A shop's buying price is usually lower and its selling price higher. Where a national jewellers' body publishes a rate per gram, the vault shows that rate and the exchange and cash sale values next to it."),
    ("Does the vault count stones?", "Yes, if you tell it. Enter the weight of stones or other non-gold parts and the vault subtracts it before working out the gold value."),
]


def about_html():
    units = "".join(f"<tr><th scope=row>{u}</th><td>{g}</td><td>{w}</td></tr>" for u, g, w in UNIT_ROWS)
    karats = "".join(f"<tr><th scope=row>{k}K</th><td>{p}</td><td>{m}</td></tr>" for k, p, m in KARAT_ROWS)
    ex = ""
    if REF:
        g24 = REF["oz"] / OZT_G
        pure = 10 * PURITY[22]
        when = REF["updated"].strftime("%d %B %Y, %H:%M UTC").lstrip("0")
        ex = (f'<div class="callout"><p><strong>Example at the last reported price.</strong> A 10 gram 22K chain with no stones holds '
              f'10 × 0.9167 = {pure:.3f} grams of pure gold. At {money_ref(REF["oz"], "USD", 2)} an ounce, the price in the '
              f'<a href="/gold-market-signal/">Gold Market Signal</a> brief of {when}, pure gold is {money_ref(g24, "USD", 2)} a gram, '
              f'so the chain\'s international value is about {money_ref(pure * g24, "USD", 0)}'
              + (f' ({money_ref(pure * g24, "INR", 0)}, {money_ref(pure * g24, "AED", 0)} or {money_ref(pure * g24, "BDT", 0)} at the '
                 f'<a href="https://www.exchangerate-api.com" rel="noopener">ExchangeRate-API</a> rates of {REF_FX["updated"].strftime("%d %B %Y").lstrip("0")})' if REF_FX else "")
              + '. The vault above uses the live price when it opens.</p></div>')
    faq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in VAULT_FAQ) + "</div>"
    return f'''<section class="band band-cream2" id="how-it-works"><div class="wrap two"><div class="prose">
<h2>How My Gold Vault works</h2>
<p>My Gold Vault values each piece of gold you own and adds them up. For every piece you give five answers: what it is, its weight, its karat, whether it has stones, and optionally the year and price you paid. The vault then shows the value of each piece, the total, the weight of pure gold you hold, the value by karat and by piece, a zakat check against the nisab, and how the value of your pure gold has moved over the past 12 months.</p>
<h3>The formula</h3>
<p>Gold weight = total weight minus the weight of stones. Pure gold = gold weight × karat purity. International value = pure gold in grams × spot price per troy ounce ÷ 31.1035 × your currency's exchange rate.</p>
<p>In Bangladesh, India, Pakistan and the UAE the vault also shows the shop rate per gram that the national jewellers' body last published (BAJUS, IBJA, the All Pakistan Sarafa Gems and Jewellers Association, and the Dubai Gold and Jewellery Group as reported by Gulf News), with the date the rate took effect. Exchange and cash sale values use the deductions the body publishes; where it publishes none, the vault says the deductions are examples.</p>
{ex}
<h3>Units it accepts</h3>
<div class="tbl-wrap"><table class="tbl"><caption class="sr">Weight units in My Gold Vault</caption><thead><tr><th scope="col">Unit</th><th scope="col">Grams</th><th scope="col">Used in</th></tr></thead><tbody>{units}</tbody></table></div>
<p class="small">More unit figures and sources: <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> and <a href="/guides/tola-to-grams/">tola to grams</a>. To convert without saving a piece, use the <a href="/tools/gold-unit-converter/">gold unit converter</a>.</p>
<h3>Karats it accepts</h3>
<div class="tbl-wrap"><table class="tbl"><caption class="sr">Karats and purity in My Gold Vault</caption><thead><tr><th scope="col">Karat</th><th scope="col">Gold content</th><th scope="col">Hallmark</th></tr></thead><tbody>{karats}</tbody></table></div>
<p>With a Bangladesh location the vault also offers traditional (sanatan) gold, valued from the BAJUS traditional rate. See <a href="/guides/gold-karats-explained/">gold karats explained</a> for how purity is marked.</p>
<h3>Where the prices come from</h3>
<p>The spot price of gold in US dollars comes from xaus.com and loads in your browser each time you open the vault. Exchange rates come from <a href="https://www.exchangerate-api.com" rel="noopener">ExchangeRate-API</a> and are updated daily. The 12 month chart uses daily closing prices from xaus.com. If the live price does not load, the vault uses the last reported price from our Gold Market Signal brief and labels it with its date.</p>
<h3>Your privacy</h3>
<p>Your pieces are kept in your browser's storage on your device. Nobody else can see them. If you sign in with your email, your pieces are also saved to your account so you can open them on another device; no password is needed. The vault values gold. It does not tell you to buy or sell, and a shop's offer depends on the shop.</p>
</div>
<div><h2 style="margin-bottom:12px">Questions</h2>{faq}
<p class="small mt2">Related: <a href="/guides/how-to-calculate-gold-value-at-home/">how to calculate gold value at home</a>, <a href="/guides/how-to-value-inherited-gold/">how to value inherited gold</a>, <a href="/tools/zakat-on-gold-calculator/">zakat on gold calculator</a>.</p></div>
</div></section>'''


# Inserted for the English page only; /bn/my-gold/ (content_local.py) reuses `body` and adds its own Bangla guide.
_i = body.index('<script src="{VAULT_JS}"')
en_body = body[:_i] + about_html() + "\n" + body[_i:]

page("/my-gold/", "My Gold Vault: what your gold is worth today",
     "Add your gold jewellery, coins and bars in your own units, like vori, tola or grams, and see live value per piece and in total, in your language.",
     en_body, schema=[{"@context": "https://schema.org", "@type": "WebApplication", "@id": DOMAIN + "/my-gold/#app", "name": "My Gold Vault", "url": DOMAIN + "/my-gold/", "publisher": {"@id": DOMAIN + "/#org"},
                    "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "isAccessibleForFree": True,
                    "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                    "description": "Personal gold dashboard: value of each piece and total, in local units and currency, with local jewellers' rates where available."},
                    {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in VAULT_FAQ]}],
     crumbs=[(None, "My Gold Vault")], nav="vault", priority="1.0")
