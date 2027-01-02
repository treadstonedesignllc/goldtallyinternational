"""Tool pages and the tools hub."""
from registry import CLOSES, page, DOMAIN, TOOLS, tool_grid, BRAND, ORG_REF, REF, REF_FX, ref_has, money_ref, _ref_fx, OZT_G, CURRENCIES, PURITY, ref_karat_g
import art, ui
from figs import g, money, melt, SPOT


def faq_block(faqs):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"


def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def app_ld(name, path, desc):
    return {"@context": "https://schema.org", "@type": "WebApplication", "name": name, "url": DOMAIN + path,
            "description": desc, "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "browserRequirements": "Requires JavaScript",
            "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "publisher": ORG_REF}


def tool_page(path, name, title, desc, h1, lede, artsvg, tool_html, how, faqs, guides, priority="0.9", extra=""):
    rel_guides = "".join(f'<a class="card pagecard" href="{h}" style="text-decoration:none"><h3>{t}</h3><p>{d}</p></a>' for h, t, d in guides)
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>{h1}</h1><p class="lede">{lede}</p></div><div class="art">{artsvg}</div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap">{tool_html}</div></section>
{extra}<section class="band band-cream2"><div class="wrap two"><div class="prose">{how}</div>
<div><h2 style="margin-bottom:12px">Questions</h2>{faq_block(faqs)}</div></div></section>
<section class="band"><div class="wrap"><div class="sec-head"><div><h2>Related guides</h2></div></div><div class="related">{rel_guides}</div>
<div class="sec-head mt2"><div><h2>More gold tools</h2></div></div>{tool_grid(lambda x: x, exclude=path)}</div></section>'''
    page(path, title, desc, body, schema=[app_ld(title.split(":")[0], path, desc), faq_ld(faqs)], crumbs=[("/tools/", "Tools"), (None, name)], nav="tools", priority=priority)


NISAB_CURS = ("USD", "GBP", "EUR", "CAD", "AUD", "AED", "SAR", "QAR", "KWD", "INR", "PKR", "BDT", "MYR", "SGD", "IDR", "TRY", "EGP", "NGN", "ZAR", "KES")


def nisab_today():
    """Server-rendered gold nisab (85 g and 87.48 g of pure gold) in 20 currencies at the dated reference price.
    The sentence is fixed text with figures only, so the page key without digits changes only when the text does."""
    names = {c: n for c, n, _ in CURRENCIES}
    if REF:
        g = REF["oz"] / OZT_G
        rows = "".join(f'<tr><th scope="row"><a href="/gold-price/{c.lower()}/">{names[c]}</a></th><td>{money_ref(g * 85, c, 0)}</td><td>{money_ref(g * 87.48, c, 0)}</td></tr>'
                       for c in NISAB_CURS if ref_has(c))
        when = REF["updated"].strftime("%d %B %Y, %H:%M UTC").lstrip("0")
        fx = f' and exchange rates from <a href="https://www.exchangerate-api.com" rel="noopener">ExchangeRate-API</a> ({REF_FX["updated"].strftime("%d %B %Y").lstrip("0")})' if REF_FX else ""
        lead = (f'<p><strong>The gold nisab today is about {money_ref(g * 85, "USD", 0)}: the value of 85 grams of pure gold at the last reported spot price of '
                f'{money_ref(REF["oz"], "USD", 0)} an ounce. Zakat bodies that use 87.48 grams (7.5 tola) put it at about {money_ref(g * 87.48, "USD", 0)}.</strong></p>')
        table = (f'<div class="tbl-wrap"><table class="tbl"><caption class="sr">Gold nisab in 20 currencies</caption><thead><tr><th scope="col">Currency</th>'
                 f'<th scope="col">85 g of pure gold</th><th scope="col">87.48 g of pure gold</th></tr></thead><tbody>{rows}</tbody></table></div>'
                 f'<p class="small">Spot price from the <a href="/gold-market-signal/">Gold Market Signal</a> brief of {when}{fx}. Spot value only, before any dealer margin. '
                 'The calculator above uses the live price in your currency.</p>')
    else:
        lead = '<p><strong>The gold nisab is the value of 85 grams of pure gold at today\'s price, or 87.48 grams (7.5 tola) for zakat bodies that use that figure.</strong> The calculator above shows it in your currency at the live price.</p>'
        table = ""
    ex = ""
    if REF:
        pure = 100 * PURITY[22]
        val = pure * g
        ex = ('<h3>Worked example: zakat on 100 grams of 22K gold</h3>'
              f'<p>100 g of 22K gold holds 100 × 91.67% = {pure:.2f} g of pure gold, which is above the 85 g nisab on its own. '
              f'At the spot price above it is worth about {money_ref(val, "USD", 0)}, so zakat at 2.5% is about {money_ref(val * 0.025, "USD", 0)}, '
              f'the value of {pure * 0.025:.2f} g of pure gold. This is an example at the spot price; value your own gold at the price on your zakat date, '
              'and use the <a href="/gold-price/22k/">22K gold price today</a> or your local rate. To find the purity of other marks, use the '
              '<a href="/tools/karat-purity-converter/">karat and purity converter</a>.</p>')
    silver = silver_nisab_today()
    sil_txt = ('the <a href="#silver-nisab-today">silver nisab table</a> above gives its value in each currency.' if silver
               else "choose Silver in the calculator to see its value today.")
    return f'''<section class="band"><div class="wrap"><div class="prose">
<h2>Nisab today</h2>{lead}{table}{ex}{silver}
<h3>Which nisab figure should I use?</h3>
<p>Both 85 g and 87.48 g describe the classical 20 mithqal of gold; zakat bodies convert it differently. The silver nisab is 595 g of pure silver, a much lower amount of money; {sil_txt} Many scholars advise the silver nisab when gold is held together with cash and other assets. Our guide <a href="/guides/zakat-on-gold-explained/">zakat on gold explained</a> lists which bodies use which figure. Please confirm the nisab you follow with a scholar you trust.</p>
</div></div></section>
'''


def _silver_ref():
    """Dated silver spot from src/static/data/silver-ref.json, with the same 96-hour limit as the silver price pages
    (build/content_silver.py _sref). Read here rather than imported so content_silver's pages keep their build order."""
    import json, os
    from datetime import datetime, timezone
    try:
        with open(os.path.join(os.path.dirname(__file__), "..", "src", "static", "data", "silver-ref.json"), encoding="utf-8") as f:
            d = json.load(f)
        upd = datetime.fromisoformat(d["updated"].replace("Z", "+00:00"))
        oz = float(d["usd_oz"])
        if not (5 < oz < 500) or (datetime.now(timezone.utc) - upd).total_seconds() / 3600 > 96:
            return None
        return {"oz": oz, "updated": upd, "source": d.get("source", ""), "source_url": d.get("source_url", "")}
    except Exception:
        return None


def silver_nisab_today():
    """Server-rendered silver nisab (595 g, and 612.36 g for the National Zakat Foundation) in the 20 nisab currencies at
    the dated silver reference price (A29, task 202612111038, A21). Left out entirely when no dated silver price exists."""
    s = _silver_ref()
    fx = _ref_fx()
    if not s:
        return ""
    names = {c: n for c, n, _ in CURRENCIES}
    gpure = s["oz"] / OZT_G

    def m(v, c, dp=0):
        return f"${v:,.{dp}f}" if c == "USD" else f"{c} {v * fx['rates'][c]:,.{dp}f}"
    curs = [c for c in NISAB_CURS if c == "USD" or (fx and c in fx["rates"])]
    rows = "".join(f'<tr><th scope="row">{names[c]}</th><td>{m(gpure * 595, c)}</td><td>{m(gpure * 612.36, c)}</td></tr>' for c in curs)
    when = s["updated"].strftime("%d %B %Y, %H:%M UTC").lstrip("0")
    src = f'<a href="{s["source_url"]}" rel="noopener">{s["source"]}</a>' if s["source_url"] else s["source"]
    fxs = f' and exchange rates from <a href="https://www.exchangerate-api.com" rel="noopener">ExchangeRate-API</a> ({fx["updated"].strftime("%d %B %Y").lstrip("0")})' if fx else ""
    return (f'<h3 id="silver-nisab-today">Silver nisab today</h3>'
            f'<p><strong>The silver nisab today is about {m(gpure * 595, "USD")}: the value of 595 grams of pure silver at the last reported spot price of '
            f'${s["oz"]:,.2f} an ounce. At the National Zakat Foundation\'s 612.36 grams it is about {m(gpure * 612.36, "USD")}.</strong></p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption class="sr">Silver nisab in {len(curs)} currencies</caption><thead><tr><th scope="col">Currency</th>'
            f'<th scope="col">595 g of pure silver</th><th scope="col">612.36 g of pure silver</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p class="small">Silver spot price from {src}, {when}{fxs}. Spot value only; a dealer\'s buying price is usually lower. '
            'Choose Silver in the calculator above for the live figure. Why the figures differ, and how to count sterling and other alloys, is in our guide '
            '<a href="/guides/zakat-on-silver/">zakat on silver</a>.</p>')


G = lambda slug, t, d: (f"/guides/{slug}/", t, d)

def value_today():
    """Server-rendered melt value per gram and per 10 g by karat at the dated reference price (USD)."""
    if not REF:
        return ""
    ks = (24, 22, 21, 18, 14, 10, 9)
    rows = "".join(f'<tr><th scope="row">{k}K</th><td>{PURITY[k] * 100:.2f}%</td><td>{money_ref(ref_karat_g(k))}</td><td>{money_ref(ref_karat_g(k) * 10)}</td></tr>' for k in ks)
    when = REF["updated"].strftime("%d %B %Y, %H:%M UTC").lstrip("0")
    return f'''<section class="band"><div class="wrap"><div class="prose">
<h2>What gold is worth per gram today, by karat</h2>
<p><strong>At the last reported spot price of {money_ref(REF["oz"], "USD", 2)} an ounce, 1 gram of 24K gold is worth {money_ref(ref_karat_g(24))}, 1 gram of 22K {money_ref(ref_karat_g(22))}, 1 gram of 18K {money_ref(ref_karat_g(18))} and 1 gram of 14K {money_ref(ref_karat_g(14))} as metal.</strong></p>
<div class="tbl-wrap"><table class="tbl"><caption>Melt value of gold by karat in US dollars (spot value, {when})</caption><thead><tr><th scope="col">Karat</th><th scope="col">Pure gold</th><th scope="col">1 gram</th><th scope="col">10 grams</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="small">Spot price from the <a href="/gold-market-signal/">Gold Market Signal</a> brief of {when}. Spot value only, before any buyer's deduction. Purity figures are the legal fineness of each karat, listed on our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page. The calculator above uses the live price in your currency.</p>
</div></div></section>
'''


def value_desc():
    """Dated per gram value by karat first in the snippet (A41, 17 Dec, queue row 7): the calculator is seen for
    "37 grams of 22k gold worth", "14.5 grams of 10k gold worth" and "21 grams 18k gold worth today"; refreshed at every build."""
    if not REF:
        return "How much is your gold worth? Enter the weight in grams, tola or ounces and the karat to see its melt value at the live price and what a buyer pays."
    day = f'{REF["updated"].day} {REF["updated"].strftime("%b")}'
    return (f"{day}: 1 gram of 22K gold is worth {money_ref(ref_karat_g(22))}, 18K {money_ref(ref_karat_g(18))}, 14K {money_ref(ref_karat_g(14))} as metal. "
            "Enter any weight and karat for its value in 36 currencies.")


def value_lede():
    """Answer-first lede for the gold value calculator (A41, queue row 7): the rule, then the dated value of 1 gram by karat."""
    rule = "Your gold is worth its weight in grams × its purity × the price of 1 gram of pure gold. "
    end = " Enter the weight and karat below for the live value in 36 currencies, and what a buyer pays after its deduction."
    if not REF:
        return rule + "So 10 g of 14K gold holds 5.85 g of pure gold." + end
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    return (rule + f'At the last reported spot price of {money_ref(REF["oz"], "USD", 0)} an ounce ({when}), 1 gram of '
            f'<a href="/gold-price/22k/">22K gold</a> is worth {money_ref(ref_karat_g(22))}, 1 gram of <a href="/gold-price/18k/">18K</a> '
            f'{money_ref(ref_karat_g(18))} and 1 gram of <a href="/gold-price/14k/">14K</a> {money_ref(ref_karat_g(14))} as metal, '
            f'so 10 g of 14K holds 5.85 g of pure gold worth {money_ref(ref_karat_g(14) * 10)}.' + end)


def value_faq_weight():
    """FAQ on the value of a common weight (A41, row 7): searchers type "N grams of 22k gold worth"."""
    q = "How much is 10 grams of 22K, 18K or 14K gold worth today?"
    if not REF:
        return (q, "Multiply 10 by the purity (0.9167 for 22K, 0.75 for 18K, 0.585 for 14K) and by today's price of 1 gram of pure gold. Enter 10 g in the calculator for the live figure in your currency.")
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    return (q, f"At the last reported spot price ({when}), 10 grams of 22K gold is worth {money_ref(ref_karat_g(22) * 10)} as metal, "
               f"18K {money_ref(ref_karat_g(18) * 10)} and 14K {money_ref(ref_karat_g(14) * 10)}. For any other weight, such as 37 g or 14.5 g, "
               "enter it in the calculator. A buyer pays less than these figures after its deduction.")


tool_page("/tools/gold-value-calculator/", "Gold Value Calculator", "Gold Value Calculator: What Is My Gold Worth Per Gram Today?",
          value_desc(),
          "Gold value calculator: how much is your gold worth?", value_lede(),
          art.art_value(), ui.value_tool("v", heading=False, nxt=True),
          f'''<h2>How the value is calculated</h2>
<p><strong>Melt value = weight in grams × purity × spot price per gram of pure gold.</strong></p>
<p>Purity comes from the karat: 24K is calculated as pure gold, 22K as 91.67%, 21K as 87.5%, 18K as 75%, 14K as 58.5%, 10K as 41.7% and 9K as 37.5%. Weights in tola, troy ounces, pennyweight or kilos are converted to grams first.</p>
<p>Example: 10 g of 14K gold at an example spot price of {money(SPOT)} per ounce: 10 × 0.585 × {money(g())} = {money(melt(10, 14))}.</p>
<h2>What shops deduct, and why an offer differs from the result</h2>
<p>The calculator gives melt value: the pure gold in the piece at the international spot price. A shop or gold buyer pays less than that, because it has to turn your item back into pure gold and sell it on. An offer is usually stated as a percentage of melt value, or as a price per gram that is already below the spot rate for that karat. Broken and unwanted jewellery sold this way is scrap gold; <a href="/guides/scrap-gold-explained/">scrap gold explained</a> shows how buyers price it. To value a bag of mixed karats in pennyweight or grams at once, use the <a href="/tools/scrap-gold-calculator/">scrap gold calculator</a>.</p>
<div class="tbl-wrap"><table class="tbl"><caption>Why a buyer's offer is lower than melt value</caption><thead><tr><th scope="col">What the buyer allows for</th><th scope="col">What it means for your offer</th></tr></thead><tbody>
<tr><th scope="row">Refining</th><td>Old jewellery is melted and refined back to pure gold before it can be sold again. The buyer pays for that work and for any metal lost in it.</td></tr>
<tr><th scope="row">Margin</th><td>The buyer's profit and running costs. This is the part that differs most from one buyer to the next.</td></tr>
<tr><th scope="row">Tested purity</th><td>The buyer tests the gold. If the test finds less gold than the stamp claims, the offer is based on the lower figure.</td></tr>
<tr><th scope="row">Weight that is not gold</th><td>Stones, steel springs in clasps, solder and any lower karat parts are deducted from the weight or valued at a lower purity.</td></tr>
<tr><th scope="row">The buyer's price</th><td>The buyer may price your gold at a buying rate it sets itself, not the live spot price the calculator uses.</td></tr>
</tbody></table></div>
<p>Worked example: a 10 g 14K chain has a melt value of {money(melt(10, 14))} at an example spot price of {money(SPOT)} per ounce. If a buyer offers 80% of melt value, you receive {money(melt(10, 14) * 0.8)}; at 70% you receive {money(melt(10, 14) * 0.7)}. These percentages are examples to show the arithmetic, not typical rates. Move the slider to the percentage a buyer actually quotes and the calculator shows what you would receive.</p>
<p>Before you accept an offer, ask each buyer three things: the weight it measured in grams, the purity it found, and the price per gram of pure gold or the percentage of melt value it pays. With those figures you can check the offer here and compare buyers like for like. Our guides <a href="/guides/how-to-sell-gold-safely/">how to sell gold safely</a> and <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">how to get the best price selling gold jewellery</a> explain how to compare offers.</p>
<h2>Check the weight and karat first</h2>
<p>The result is only as good as the two figures you enter. Weigh the piece in grams on a scale that reads to 0.01 g, and read the karat from its hallmark: 585 means 14K, 750 means 18K and 916 means 22K. Our guide <a href="/guides/how-to-calculate-gold-value-at-home/">how to calculate gold value at home</a> walks through both steps, and the <a href="/gold-price/14k/">14K gold price page</a> shows today's rate per gram in every currency.</p>
<h2>Where the conversion and purity figures come from</h2>
<p>The unit factors are those published by the US National Institute of Standards and Technology (NIST): 1 troy ounce is 31.1034768 g, 1 pennyweight is 1.55517384 g (a twentieth of a troy ounce) and 1 grain is 0.06479891 g. NIST also explains that an item marked 24K is 99.9% gold and one marked 18K is 75% gold. The hallmark numbers match the legal standards of fineness in the UK Hallmarking Act 1973: 375 (9 carat), 585 (14 carat), 750 (18 carat), 916 (22 carat), 990 and 999 parts per thousand.</p>
<ul>
<li><a href="https://www.nist.gov/document/precious-metals-conversion-information-march2015pdf" rel="noopener" target="_blank">NIST Office of Weights and Measures: Conversion Factors for Precious Metal Sales</a></li>
<li><a href="https://www.nist.gov/document/2027-hb-44-appendix-c" rel="noopener" target="_blank">NIST Handbook 44 (2027), Appendix C: General Tables of Units of Measurement</a></li>
<li><a href="https://www.legislation.gov.uk/ukpga/1973/43/schedules" rel="noopener" target="_blank">UK Hallmarking Act 1973, Schedule 2: standards of fineness</a></li>
</ul>''',
          [("How much is my gold worth?", "Multiply its weight in grams by its purity and by today's price of 1 gram of pure gold. That is its melt value. A buyer pays a percentage of melt value after deducting refining costs and margin, so ask for that percentage before you sell."),
           value_faq_weight(),
           ("What is melt value?", "The value of the pure gold in an item at the current spot price, before any buyer's deductions."),
           ("Why does the calculator use grams?", "The spot price is set per troy ounce, and dividing by 31.1034768 gives the price per gram. Grams are the most precise unit for jewellery, and every other unit converts from them."),
           ("How accurate is the result?", "As accurate as the weight and karat you enter and the price feed. Results are calculated before rounding. A buyer's own test may find a slightly different purity."),
           ("Does it include stones?", "No. Weigh gold without stones where you can. Stones are valued separately, if at all.")],
          [G("how-much-is-a-14k-gold-chain-worth", "How much is a 14K chain worth?", "Melt value, deductions and how to get a better offer."),
           G("how-to-sell-gold-safely", "How to sell gold safely", "Eight steps to a fair price."), G("gold-hallmarks-explained", "Gold hallmarks explained", "Read the stamp before you weigh.")], "1.0", extra=value_today())

def convert_lede():
    """Answer-first lede for the gold unit converter (A41, queue row 34): the factors people search, then the dated value of 1 gram and 1 tola."""
    base = ('1 troy ounce is 31.1035 grams, 1 tola is 11.6638 grams, 1 vori (bhori) is 11.664 grams, 1 pavan (sovereign) is 8 grams, 1 pennyweight is 1.5552 grams '
            'and 1 Hong Kong tael is 37.429 grams, so 1 troy ounce is about 2.667 tola or vori. '
            'Enter any amount below and every unit fills in at once, with its value at the karat you choose. ')
    end = (' For the full tola table see <a href="/guides/tola-to-grams/">tola to grams</a>, and for why a troy ounce is heavier than a kitchen ounce, '
           '<a href="/guides/troy-ounce-vs-ounce/">troy ounce vs ounce</a>.')
    if not REF:
        return base + 'Values use today\'s <a href="/gold-price/24k/">24K gold price</a> in your currency.' + end
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    g24 = ref_karat_g(24)
    return (base + f'At the last reported spot price of {money_ref(REF["oz"], "USD", 0)} an ounce ({when}), 1 gram of '
            f'<a href="/gold-price/24k/">24K gold</a> is worth {money_ref(g24)} and 1 tola {money_ref(g24 * 11.6638, "USD", 0)}.' + end)


tool_page("/tools/gold-unit-converter/", "Unit Converter", "Gold Unit Converter: Ounce to Grams, Tola, Vori, Pavan",
          "Convert gold between grams, troy ounces, tola, vori (bhori), pavan (8 g), pennyweight, kilos and tael, with its value at today's gold price.",
          "Gold unit converter: grams, troy ounces, tola, vori, pavan and tael", convert_lede(),
          art.art_convert(), ui.convert_tool(),
          '''<h2>The conversion factors</h2>
<div class="tbl-wrap"><table class="tbl"><thead><tr><th scope="col">Unit</th><th scope="col">Grams</th></tr></thead><tbody>
<tr><th scope="row">Troy ounce</th><td>31.1034768</td></tr><tr><th scope="row">Tola</th><td>11.6638</td></tr>
<tr><th scope="row">Vori or bhori, <a href="/gold-price/bdt/">Bangladesh</a></th><td>11.664</td></tr><tr><th scope="row">Pavan or sovereign, South India; pawn, <a href="/gold-price/lkr/">Sri Lanka</a></th><td>8</td></tr><tr><th scope="row">Pennyweight (dwt)</th><td>1.55517384</td></tr>
<tr><th scope="row">Kilogram</th><td>1,000</td></tr><tr><th scope="row">Tael, Hong Kong</th><td>37.429</td></tr><tr><th scope="row">Tael, mainland China</th><td>50</td></tr><tr><th scope="row">Tahil, Singapore</th><td>37.7994</td></tr><tr><th scope="row">Avoirdupois ounce</th><td>28.3495</td></tr></tbody></table></div>
<p>Every conversion goes through grams: <strong>amount × grams per unit = grams</strong>, then <strong>grams ÷ grams per target unit</strong>.</p>
<p>Gold is priced in troy ounces. A troy ounce is about 10% heavier than the ounce used for food and parcels, so never weigh gold on a scale set to ordinary ounces and compare it with a price per troy ounce.</p>''',
          [("How many grams are in a troy ounce?", "31.1034768 grams."), ("How many grams is 1 tola?", "11.6638 grams."),
           ("How many vori is 1 troy ounce of gold?", "About 2.667 vori. One vori (bhori), the unit of the Bangladesh BAJUS rate, is 11.664 grams, so 31.1035 ÷ 11.664 = 2.667. One ounce is also about 2.667 tola."),
           ("How many grams is 1 pavan or sovereign of gold?", "8 grams. Jewellers in Tamil Nadu and Kerala price gold per pavan (sovereign) of 8 grams, and Sri Lanka quotes per pawn of 8 grams. The British gold sovereign coin is lighter: 7.98 grams, of which 7.32 grams is pure gold."),
           ("What is a pennyweight?", "One twentieth of a troy ounce, 1.555 grams. It is still used by some buyers in the United States."),
           ("Which tael does Gold Tally International use?", "Both common ones: the Hong Kong tael of 37.429 g, used in Hong Kong gold trading, and the 50 g tael used in mainland China."),
           ("How many grams is 1 tahil?", "37.7994 grams. Singapore's Weights and Measures Act lists the tahil among its customary weights: 10 chee make 1 tahil and 16 tahils make 1 kati of 0.6048 kilogram (Third Schedule, as re-enacted by the <a href=\"https://sso.agc.gov.sg/Acts-Supp/30-2005/Published/20051220?DocDate=20051220\">Weights and Measures (Amendment) Act 2005</a>). It is not the Hong Kong gold tael of 37.429 grams, so 1 tahil is about 1.0099 Hong Kong taels."),
           ("How many troy ounces are in 1 kilogram of gold?", "32.1507 troy ounces. A 1 kg bar is about 32.15 oz t, and 100 g is 3.2151 oz t.")],
          [G("tola-to-grams", "Tola to grams", "The full tola table, plus masha and ratti."), G("how-to-sell-gold-safely", "How to sell gold safely", "Why pennyweight quotes can mislead."),
           G("22k-vs-24k-gold", "22K vs 24K gold", "Purity, price and which to buy.")])

def jewel_lede():
    """Answer-first lede for the jewellery price calculator (A41, queue row 33): dated gold value per gram at the reference price."""
    base = ("A jewellery price is the gold value plus the making charge, any stones and tax, added up the way a shop does it. ")
    end = " Use the spot-based rate or type the rate on your jeweller's board."
    if not REF:
        return base + "Gold value is the weight in grams times today's rate per gram for the karat, such as the <a href=\"/gold-price/18k/\">18K</a> or <a href=\"/gold-price/14k/\">14K gold price today</a>." + end
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    return (base + f'At the last reported spot price of {money_ref(REF["oz"], "USD", 0)} an ounce ({when}), the gold in 1 gram of '
            f'<a href="/gold-price/18k/">18K</a> is worth {money_ref(ref_karat_g(18))} and in 1 gram of <a href="/gold-price/14k/">14K</a> {money_ref(ref_karat_g(14))}, '
            f'so a 10 gram 18K chain starts at {money_ref(ref_karat_g(18) * 10, "USD", 0)} before making charges and tax.' + end)


def _jewel_bill(k, w=10, mk=0.12, tax=0.05):
    """One example bill: gold value at the dated reference price (or the example spot), making charge, tax."""
    gv = w * (ref_karat_g(k) if REF else g(k))
    m = gv * mk
    t = (gv + m) * tax
    return gv, m, t, gv + m + t


def _jm(v, dp=2):
    return money_ref(v, "USD", dp) if REF else money(v)


def jewel_extra():
    """Best-answer body for the jewellery price calculator (A33, queue row 33, task 202612111733): a dated worked
    example for 10 g 18K and 14K chains, and how shops add making charges and tax in India, the Gulf and the US."""
    when = REF["updated"].strftime("%d %B %Y").lstrip("0") if REF else ""
    basis = (f'Gold values use the last reported spot price of {money_ref(REF["oz"], "USD", 0)} an ounce ({when}), with no shop margin.'
             if REF else f'Gold values use an example spot price of {money(SPOT)} an ounce.')
    b18, b14 = _jewel_bill(18), _jewel_bill(14)
    g3 = [(b[0] + b[1]) * 1.03 for b in (b18, b14)]
    rows = [("Gold value (10 g × rate per gram)", b18[0], b14[0]), ("Making charge, example 12% of gold value", b18[1], b14[1]),
            ("Tax, example 5% on gold plus making (UAE VAT rate)", b18[2], b14[2]), ("<strong>Total</strong>", b18[3], b14[3])]
    tb = "".join(f'<tr><th scope="row">{n}</th><td>{_jm(a)}</td><td>{_jm(c)}</td></tr>' for n, a, c in rows)
    tb += (f'<tr><th scope="row">Total with 3% tax instead (India GST rate)</th><td>{_jm(g3[0])}</td><td>{_jm(g3[1])}</td></tr>'
           f'<tr><th scope="row">Effective price per gram (5% tax)</th><td>{_jm(b18[3] / 10)}</td><td>{_jm(b14[3] / 10)}</td></tr>'
           f'<tr><th scope="row">Above the gold value</th><td>{(b18[3] / b18[0] - 1) * 100:.1f}%</td><td>{(b14[3] / b14[0] - 1) * 100:.1f}%</td></tr>')
    lnk = lambda u, t: f'<a href="{u}" rel="noopener" target="_blank">{t}</a>'
    return f'''<section class="band"><div class="wrap"><div class="prose">
<h2 id="worked-example">Worked example: what does a 10 gram 18K or 14K chain cost?</h2>
<p><strong>A 10 gram 18K chain costs its gold value ({_jm(b18[0], 0)}) plus the making charge plus tax; with an example 12% making charge and 5% tax, the bill is {_jm(b18[3], 0)}. The same chain in 14K costs {_jm(b14[3], 0)}, because 14K holds 58.5% gold against 75% in 18K.</strong> {basis}</p>
<div class="tbl-wrap"><table class="tbl"><caption class="sr">Example bill for a 10 g 18K and a 10 g 14K chain</caption><thead><tr><th scope="col">Line on the bill</th><th scope="col">18K chain, 10 g</th><th scope="col">14K chain, 10 g</th></tr></thead><tbody>{tb}</tbody></table></div>
<p class="callout"><strong>Example figures only.</strong> The 12% making charge and the tax rates show the method; they are not market rates. Shops set their own gold rate and making charge, so enter the figures from your quote in the calculator above. The gold part of the bill is what a buyer values when you sell; the making charge and tax are not paid back.</p>
<p>The making charge is taken on the gold value, and the tax on gold plus making, so a higher gold price raises both. To see what a chain you already own is worth to a buyer, read <a href="/guides/how-much-is-a-14k-gold-chain-worth/">how much a 14K gold chain is worth</a>; for the price per gram today see the <a href="/gold-price/18k/">18K</a> and <a href="/gold-price/14k/">14K gold price</a>.</p>

<h2 id="by-country">How do shops add making charges in India, the Gulf and the US?</h2>
<p>The sum is the same everywhere: gold value, then the making charge, then tax. What changes is how the making charge is quoted and which tax is added.</p>
<div class="tbl-wrap"><table class="tbl"><caption class="sr">How making charges and tax are added to a jewellery bill in India, the UAE, Saudi Arabia and the US</caption><thead><tr><th scope="col">Market</th><th scope="col">Gold rate and making charge</th><th scope="col">Tax on the bill</th></tr></thead><tbody>
<tr><th scope="row">India</th><td>Shops show a rate for each karat, often per 10 grams. The making charge may be a percentage of the gold value, an amount per gram, or wastage (extra weight charged at the gold rate) plus labour.</td><td>GST 3% of the total transaction value, making charge included, even when it is shown as a separate line. A registered job worker who makes a piece from gold you supply charges 5% GST on the job charges only.</td></tr>
<tr><th scope="row">United Arab Emirates</th><td>A daily rate per gram for each karat, from 24K to 14K, published by the Dubai Jewellery Group. The making charge is added on top, per gram for plain gold or as a fixed amount for detailed pieces.</td><td>VAT 5% on the full price, making charge included. Investment gold of 99% purity or more in a bullion form is zero rated. Visitors can claim most of the VAT back when they leave.</td></tr>
<tr><th scope="row">Saudi Arabia</th><td>Most jewellery is 21K, sold by weight at the day's rate. The sales invoice must state the weight, the type of gold, the weight of any stones and the labour price per gram.</td><td>VAT 15% on jewellery. Investment metal of at least 99% purity, tradable on the international bullion market, can be zero rated.</td></tr>
<tr><th scope="row">United States</th><td>A store may show one tag price for the whole piece instead of a separate making charge. Ask for the weight in grams and the karat: the gold value from this calculator, taken from the tag price, is what you pay for labour, design and margin.</td><td>No federal sales tax; state and local sales tax applies. Bullion exemptions do not always cover jewelry: Texas exempts gold coins and bullion but not jewelry made from them. Type your state and local rate in the tax field.</td></tr>
</tbody></table></div>
<p>For a full walk through each line, read <a href="/guides/gold-making-charges-explained/">how to calculate gold making charges</a> and <a href="/guides/how-jewellery-prices-are-calculated/">how jewellery prices are calculated</a>. Buying abroad? <a href="/guides/how-to-buy-gold-in-dubai/">How to buy gold in Dubai</a> and <a href="/guides/how-to-buy-gold-in-saudi-arabia/">how to buy gold in Saudi Arabia</a> cover the invoice and the VAT refund. Tax rates change with budgets, so confirm the current rate where you buy.</p>
<p class="small">Sources: {lnk("https://gstcouncil.gov.in/sites/default/files/2024-02/sectoral-fq-gems-jewellery.pdf", "CBIC GST sectoral FAQ, gems and jewellery (Q7, Q8)")}; {lnk("https://mof.gov.ae/wp-content/uploads/2026/10/Cabinet-Decision-No.-52-of-2017-of-the-Executive-Regulation-of-Federal-Decree-Law-No-8-of-2017-and-its-amendments_En.pdf", "UAE Cabinet Decision No. 52 of 2017, Article 36")}; {lnk("https://tax.gov.ae/en/services/tourist.vat.refunds.aspx", "UAE Federal Tax Authority, VAT refund for tourists")}; {lnk("https://www.khaleejtimes.com/uae-14k-gold-price-revealed-for-first-time-in-dubai", "Khaleej Times, 29 November 2025, Dubai 14K rate")}; {lnk("https://qanoniah.com/en/File/R3BwpVm2vnpwrAP71AgM0bXra-Implementing-Regulation-of-the-Law-of-Precious-Metals-and-Gemstones", "Saudi Implementing Regulation of the Law of Precious Metals and Gemstones, Article 10")}; {lnk("https://zatca.gov.sa/en/HelpCenter/guidelines/Documents/Guideline-For-the-Investment-Metals-Sector-under-VAT-Provisions.pdf", "ZATCA guideline, investment metals under VAT")}; {lnk("https://regulations.justia.com/states/texas/title-34/part-1/chapter-3/subchapter-o/section-3-336", "Texas 34 TAC §3.336")}; {lnk("https://taxfoundation.org/blog/state-sales-tax-gold-bullion/", "Tax Foundation, state sales tax on gold bullion")}.</p>
</div></div></section>
'''


def _jewel_faq_chain():
    b = _jewel_bill(14)
    when = f' at the spot price of {REF["updated"].strftime("%d %B %Y").lstrip("0")}' if REF else ' at the example spot price'
    return (f"The gold in a 10 g 14K chain was worth {_jm(b[0], 0)}{when}. A shop adds its making charge and tax: with an example 12% making charge "
            f"and 5% tax the price is {_jm(b[3], 0)}. Weight, design and the shop's rate change the figure, so enter your own. "
            "<a href='/guides/how-much-is-a-14k-gold-chain-worth/'>How much is a 14K gold chain worth</a> covers the resale side.")


def jewel_desc():
    """Dated description (A41, row 33, 20 Dec): the gold value of 1 g of 18K at the reference spot price, then what the calculator adds."""
    tail = "Add making charges (% or per gram), stones and GST or VAT to today's gold rate for the full jewellery bill."
    if not REF:
        return tail
    return f'{REF["updated"].strftime("%d %b").lstrip("0")}: 1 g of 18K gold is worth {money_ref(ref_karat_g(18))}. ' + tail


tool_page("/tools/jewellery-price-calculator/", "Jewellery Price Calculator", "Gold Jewellery Price Calculator With Making Charges and Tax",
          jewel_desc(),
          "Gold jewellery price calculator with making charges and tax", jewel_lede(),
          art.art_jewel(), ui.jewel_tool(),
          f'''<h2>The formula</h2>
<p><strong>Total = gold value + making charge + stones and other charges + tax.</strong></p>
<ul><li>Gold value = weight × rate per gram for the karat.</li><li>Making charge = a percentage of gold value, or an amount per gram.</li><li>Tax = rate × (gold value + making charge + other charges).</li></ul>
<p>The spot-based rate is the international price for that karat with nothing added. Shop rates are usually a little higher. For an exact bill, switch to "My jeweller's" and type the rate the shop shows.</p>
<p>The result also shows the effective price per gram and how far the bill sits above the gold value. That second figure is the part you do not get back when you sell.</p>''',
          [("What is a making charge?", "The cost of design, labour and the shop's margin, charged as a percentage of the gold value, an amount per gram or a fixed price. Our guide to <a href='/guides/gold-making-charges-explained/'>gold making charges</a> shows how each method changes the bill."),
           ("Which tax rate should I use?", "The rate charged where you buy. The presets cover common rates, and you can type any other. Rates change, so confirm with the shop."),
           ("Is wastage included?", "Add any wastage or value addition charge to the making charge percentage. Both are charges on top of the gold value."),
           ("Why is my shop's rate different from the spot-based rate?", "Shops add a margin and may round rates. Type the shop's rate to match its bill exactly."),
           ("How much does a 14K gold chain cost?", _jewel_faq_chain()),
           ("Is GST charged on making charges in India?", "Yes. For a retail sale of gold jewellery, GST is 3% of the whole transaction value, making charge included, according to the CBIC sectoral FAQ. The 5% rate applies only to job work on gold you supply."),
           ("Is VAT charged on making charges in Dubai?", "Yes. UAE VAT of 5% applies to the full price of jewellery, making charge included. Visitors who take the piece out of the country can usually claim most of it back.")],
          [G("how-much-is-a-14k-gold-chain-worth", "How much is a 14K gold chain worth?", "Price per gram and what buyers pay."), G("how-jewellery-prices-are-calculated", "How jewellery prices are calculated", "Every line on the bill, explained."),
           G("gold-making-charges-explained", "How to calculate gold making charges", "Percentage, per gram and wastage quotes."), G("is-gold-cheaper-in-dubai", "Is gold cheaper in Dubai?", "Where the saving comes from.")], extra=jewel_extra())

tool_page("/tools/zakat-on-gold-calculator/", "Zakat Calculator", "Zakat on Gold Calculator: Nisab Today and the 2.5% Due",
          "Zakat on gold calculator: enter grams, tola or vori by karat and get the 2.5% due, with today's gold nisab (85 g and 87.48 g) in 20 currencies.",
          "Zakat on gold calculator: nisab today and the 2.5% due", "Zakat on gold is 2.5% of the value of your zakatable gold, once it and your other zakatable wealth reach the nisab of 85 g of pure gold (87.48 g for some bodies). Enter your gold by karat in grams, tola or vori: the calculator finds the pure gold, compares it with the nisab and shows the amount due, step by step.",
          art.art_zakat(), ui.zakat_tool(),
          '''<h2>How it works</h2>
<ol class="steps-list"><li>Each weight is multiplied by its purity to find the pure gold.</li><li>Pure gold is valued at today's price per gram of 24K gold.</li>
<li>Cash and other assets you enter are added, and debts due now, if you enter them, are subtracted.</li><li>The total is compared with the nisab: 85 g of gold or 595 g of silver at today's price.</li>
<li>If the total is at or above the nisab, zakat is 2.5% of the whole total.</li></ol>
<p>Zakat is due on wealth held at or above the nisab for a full lunar year. Scholars differ on jewellery worn regularly and on which nisab to use. Our guide <a href="/guides/zakat-on-gold-explained/">zakat on gold explained</a> sets out the main views, and <a href="/guides/how-to-pay-zakat-on-gold-step-by-step/">how to pay zakat on gold, step by step</a> covers the zakat date and record keeping. For silver you own, see <a href="/guides/zakat-on-silver/">zakat on silver</a>, and for a jeweller's stock held for sale, <a href="/guides/how-to-pay-zakat-on-gold-business-stock/">zakat on jewellery shop stock</a>.</p>
<p class="callout">This calculator does the arithmetic. It is not a religious ruling. Please confirm what applies to you with a trusted scholar.</p>''',
          [("What is the nisab for gold?", "85 grams of pure gold for many zakat bodies, and 87.48 grams (7.5 tola) for others. Both come from the classical measure of 20 mithqal."),
           ("What is the nisab value today?", "It is the value of 85 grams (or 87.48 grams) of pure gold at today's price. The table on this page gives both figures in 20 currencies, and the calculator shows the live figure in your currency."),
           ("What is the nisab for silver?", "595 grams of pure silver. Because silver costs far less than gold, the silver nisab is a lower amount of money. The silver nisab table on this page gives its value at the last reported silver price in 20 currencies."),
           ("How much zakat is due on 10 tola of 22K gold?", "10 tola is 116.64 g. At 22K (91.67%) that is 106.92 g of pure gold, above the 85 g nisab, so zakat is 2.5% of it: the value of 2.67 g of pure gold at the price on your zakat date."),
           ("Is zakat paid on the whole amount or only the part above the nisab?", "On the whole zakatable amount, once it reaches the nisab."),
           ("Can I subtract debts before working out zakat?", "Schools of thought differ on whether debts are deducted and on which debts count. If the scholar you follow allows it, enter the debts due now in the optional field: the calculator subtracts them before comparing the total with the nisab, and the working shows the step."),
           ("Can I enter my gold in vori (bhori)?", "Yes. Choose vori in \"Weights entered in\". The calculator uses 11.664 g per vori, the figure the Bangladesh Jewellers Association (BAJUS) uses in its price lists, so 1 vori of 22K gold holds 10.69 g of pure gold."),
           ("Does Gold Tally International decide whether my jewellery is zakatable?", "No. Schools of thought differ. Enter the gold that is zakatable according to the guidance you follow.")],
          [G("zakat-on-gold-explained", "Zakat on gold explained", "Nisab, hawl, jewellery and a worked example."), G("tola-to-grams", "Tola to grams", "For weights recorded in tola."),
           G("vori-to-gram", "Vori to gram", "Vori, ana and rati for Bangladeshi gold."), G("gold-hallmarks-explained", "Gold hallmarks explained", "Find the karat of each piece.")], extra=nisab_today())

KARAT_SHOWN = ((24, "999", "99.9%"), (22, "916", "91.67%"), (21, "875", "87.5%"), (18, "750", "75%"), (14, "585", "58.5%"), (10, "417", "41.7%"), (9, "375", "37.5%"))


def karat_rows():
    """Server-rendered rows of the converter's grade table at the dated reference price (USD), same columns as app.js, which replaces them live (A41, queue row 46)."""
    if not REF:
        return ""
    return "".join(f'<tr{" class=on" if k == 18 else ""}><th scope=row>{k}K</th><td>{m}</td><td>{p}</td><td>{money_ref(ref_karat_g(k), "USD", 2)}</td></tr>' for k, m, p in KARAT_SHOWN)


def karat_lede():
    """Answer-first lede for the karat converter: the rule and the common grades, then a dated value per gram (A41, queue row 46)."""
    base = ('<strong>Gold purity is karat ÷ 24: 22K is 91.67% gold (hallmark 916), 21K is 87.5% (875), 18K is 75% (750), 14K is 58.5% (585) and 9K is 37.5% (375).</strong> ')
    tail = ' Type a karat or a percentage, or pick a hallmark, and the other two fill in with the value per gram, tola and ounce.'
    if not REF:
        return base + 'A gram of 18K is worth 75% of the <a href="/gold-price/24k/">24K price per gram</a>.' + tail
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    return (base + f'At the last reported spot price of {money_ref(REF["oz"], "USD", 0)} an ounce ({when}), 1 gram of '
            f'<a href="/gold-price/18k/">18K gold</a> holds about {money_ref(ref_karat_g(18), "USD", 2)} of gold and 1 gram of '
            f'<a href="/gold-price/14k/">14K</a> about {money_ref(ref_karat_g(14), "USD", 2)}, before any dealer margin.' + tail)


tool_page("/tools/karat-purity-converter/", "Karat and Purity", "Gold Karat to Percentage Converter: Purity, Hallmark, Value",
          "Convert gold karat to percentage purity and hallmark number either way, 9K to 24K or any grade such as 20K, with today's value per gram, tola and ounce.",
          "Gold karat to percentage converter: purity, hallmark and value", karat_lede(),
          art.art_karat(), ui.karat_tool(karat_rows()),
          '''<h2>The formula</h2>
<p><strong>Purity = karat ÷ 24.</strong> Standard grades use their legal fineness: 14K is 58.5% (585) and 22K is 91.67% (916). 24K is calculated as pure gold.</p>
<p><strong>Value per gram = spot price per gram × purity.</strong></p>
<p>Hallmark numbers are parts per 1,000: 750 means 75% gold. A purity of 75% is 18 parts in 24, so 18K.</p>
<h2>Grades the table does not list</h2>
<p>Type any karat and the converter works it out. Two grades people often ask about are 20K and 23K. 20K is 20 ÷ 24 = 83.33% gold, hallmarked 833, and 23K is 95.83%, hallmarked 958. Both are among the six grades the <a href="https://www.bis.gov.in/hallmarking-overview/hallmarking-faqs/hallmarking-faq" rel="noopener">Bureau of Indian Standards</a> hallmarks in India (14, 18, 20, 22, 23 and 24 carat). The United Kingdom sets six gold standards of fineness instead: 375, 585, 750, 916, 990 and 999 (<a href="https://www.legislation.gov.uk/ukpga/1973/43/schedules" rel="noopener">Hallmarking Act 1973, Schedule 2</a>).</p>
<p>The full <a href="/guides/gold-karats-explained/">gold karat chart</a> shows where each karat is sold and how colour and strength change. To value a piece by weight, use the <a href="/tools/gold-value-calculator/">gold value calculator</a>.</p>''',
          [("How do I convert karat to percentage?", "Divide the karat by 24 and multiply by 100. 18K is 18 ÷ 24 = 75%."),
           ("Why is 14K 58.5% and not 58.33%?", "14 ÷ 24 is 58.33%, but most 14K gold is made to the 585 standard, which allows a small margin above the minimum. Gold Tally International uses 58.5%."),
           ("What percentage is 20K gold?", "83.33% (20 ÷ 24), hallmarked 833. It is a BIS grade in India and less common elsewhere."),
           ("What karat is 916?", "22K."), ("What karat is 875?", "21K, widely sold in the Gulf and Egypt.")],
          [G("gold-karats-explained", "Gold karat chart", "24K to 9K: purity, marks and where each is sold."), G("gold-hallmarks-explained", "Gold hallmarks explained", "Every common mark and what it means."),
           G("how-much-is-a-14k-gold-chain-worth", "How much is a 14K chain worth?", "Purity in practice.")])

tool_page("/tools/dubai-vs-home-gold-price/", "Dubai vs Home", "Dubai vs home gold price: is gold cheaper in Dubai?",
          "Compare Dubai gold prices with India, Pakistan, the UK, US and more in your own currency, with spot figures kept apart from retail costs.",
          "Dubai vs home gold price", "Compare a piece of gold in Dubai with the same piece at home, in your currency. Spot-based figures and retail costs are shown separately, so you see exactly where any saving comes from.",
          art.art_compare(), ui.compare_tool(),
          '''<h2>How to read the comparison</h2>
<p><strong>1. Spot-based figures</strong> are the international price converted into each currency. They are the same metal at the same price, so they match. Any difference you see here comes only from exchange rates.</p>
<p><strong>2. Estimated retail</strong> adds what you actually pay: making charges, dealer premiums, duty and tax. These differ by country and by shop, and they decide which place is cheaper.</p>
<p>Starting values for tax and duty are common published rates for jewellery. Rules change and shops differ, so edit any value, or switch to "I have a local quote" and type the rate your jeweller gives you.</p>
<p>For the full picture, including customs allowances and card fees, read <a href="/guides/is-gold-cheaper-in-dubai/">is gold cheaper in Dubai?</a></p>''',
          [("Why are the spot-based figures the same?", "Gold has one international price. Converted at the same exchange rate, a gram is worth the same in Dubai as anywhere else. Retail costs are where places differ."),
           ("Does the comparison include customs at home?", "No. Customs allowances and duty depend on your country, your residency and how much you carry. Check with your customs authority. Our guides cover <a href='/guides/dubai-gold-customs-allowance/'>how much gold you can take from Dubai</a> and <a href='/guides/bringing-gold-to-india-from-abroad/'>how much gold you can bring to India</a>."),
           ("Can I get the 5% VAT back?", "Visitors may reclaim part of the UAE VAT on eligible purchases through the tourist refund scheme, after a processing fee. Untick VAT to see the price without it."),
           ("Where do the starting tax values come from?", "They are common published rates for gold jewellery. Confirm the current rate for your purchase.")],
          [G("is-gold-cheaper-in-dubai", "Is gold cheaper in Dubai?", "Savings, hidden costs and how to compare."), G("how-jewellery-prices-are-calculated", "How jewellery prices are calculated", "Making charges and tax."),
           G("tola-to-grams", "Tola to grams", "For prices quoted per tola.")])

def save_lede():
    """Answer-first lede for the gold savings planner (A41, queue row 44): the rule, then a dated worked example at the reference price."""
    base = ('Set a goal in grams, tola or ounces and a date. The planner divides the cost of the gold you still need, at today\'s price, by the months you have. ')
    if not REF:
        return base + 'For example, 100 g of 22K gold holds 91.67 g of pure gold; its cost at today\'s <a href="/gold-price/22k/">22K gold price</a>, divided by 12, is the monthly saving for a one year goal.'
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    c = 100 * ref_karat_g(22)
    return (base + f'At the last reported spot price of {money_ref(REF["oz"], "USD", 0)} an ounce ({when}), 100 g of '
            f'<a href="/gold-price/22k/">22K gold</a> costs about {money_ref(c, "USD", 0)} as metal, so owning it in 12 months means saving about '
            f'{money_ref(c / 12, "USD", 0)} a month, or {money_ref(c / 24, "USD", 0)} a month over 24 months, before any dealer premium.')


def save_today():
    """Server-rendered monthly saving for common gold goals at the dated reference price (USD)."""
    if not REF:
        return ""
    TOLA, OZ = 11.6638, OZT_G
    goals = (("10 g of 24K", 10, 24), ("1 tola of 22K", TOLA, 22), ("50 g of 22K", 50, 22), ("1 troy ounce of 24K", OZ, 24), ("100 g of 24K", 100, 24))
    rows = "".join(f'<tr><th scope="row">{n}</th><td>{money_ref(w * ref_karat_g(k), "USD", 0)}</td><td>{money_ref(w * ref_karat_g(k) / 12, "USD", 0)}</td><td>{money_ref(w * ref_karat_g(k) / 24, "USD", 0)}</td></tr>'
                   for n, w, k in goals)
    when = REF["updated"].strftime("%d %B %Y, %H:%M UTC").lstrip("0")
    return f'''<section class="band"><div class="wrap"><div class="prose">
<h2>How much to save each month for common gold goals</h2>
<div class="tbl-wrap"><table class="tbl"><caption>Monthly saving for common gold goals in US dollars at the spot price of {when}</caption><thead><tr><th scope="col">Goal</th><th scope="col">Cost today as metal</th><th scope="col">Over 12 months</th><th scope="col">Over 24 months</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="small">Spot price from the <a href="/gold-market-signal/">Gold Market Signal</a> brief of {when}. Spot value only: bars, coins and jewellery cost more (see <a href="/guides/gold-premium-over-spot/">gold premium over spot</a>). These are not forecasts; the price when you buy will differ. The planner above uses the live price in your currency.</p>
</div></div></section>
'''


tool_page("/tools/gold-savings-planner/", "Gold Savings Planner", "Gold Savings Plan Calculator: How Much to Save Each Month",
          "Set a gold goal in grams, tola or ounces and a date. See the monthly saving at today's price, common goals in a table, and what-if figures. No forecasts.",
          "Gold savings plan calculator: how much to save each month", save_lede(),
          art.art_save(), ui.save_tool(),
          '''<h2>How the plan is calculated</h2>
<p><strong>Monthly saving = (target − gold already owned) × purity × today's price per gram ÷ months.</strong></p>
<p>The plan uses today's price only. Gold prices move every day, up and down, and Gold Tally International does not predict them. The what-if table shows the monthly figure if the price is 10% lower, or 10% or 20% higher, when you buy.</p>
<p>When you are ready to buy, compare dealer premiums over spot, keep invoices, and store gold securely. Revisit the plan every month or two with the current price. Our guide <a href="/guides/how-to-start-a-gold-savings-plan/">how to start a gold savings plan</a> compares the ways to save in gold, from buying small bars yourself to jewellers' schemes, with their costs and risks.</p>''',
          [("How much do I need to save each month to buy gold?", "Divide the cost of the gold you still need, at today's price, by the number of months until your date. The table above shows common goals over 12 and 24 months; the planner works it out for your own goal and currency."),
           ("Does the planner predict gold prices?", "No. It uses today's price and shows what-if figures for higher and lower prices. It never forecasts."),
           ("Should I buy all at once or monthly?", "That is a personal decision. Buying in regular amounts spreads your purchases across different prices. Gold Tally International does not give financial advice."),
           ("Does it include dealer premiums?", "No. It uses the spot-based price. Bars, coins and jewellery cost more than spot; add a margin to your goal if you plan to buy jewellery.")],
          [G("how-to-start-a-gold-savings-plan", "How to start a gold savings plan", "Ways to save in gold, costs and risks."),
           G("22k-vs-24k-gold", "22K vs 24K gold", "Which suits saving."), G("how-jewellery-prices-are-calculated", "How jewellery prices are calculated", "Why jewellery costs more than spot."),
           G("tola-to-grams", "Tola to grams", "Goals in tola.")], extra=save_today())

def _dday(d):
    return f'{d.strftime("%a")} {d.day} {d.strftime("%b %Y")}'


def ondate_lede():
    """Answer-first lede for /tools/gold-price-on-a-date/ (A29, task 202612091039): the method, then the latest close as a dated example."""
    base = ("Pick a day and see the gold spot price on that date per gram, per troy ounce, per 10 grams and per tola, for 24K down to 14K, "
            "with the change from then to the latest close. Prices are daily closes in US dollars from xaus.com. ")
    if not CLOSES:
        return base + "Dirham, riyal and other pegged currencies convert at the fixed peg; for any other currency, enter that day's dollar rate."
    d, c = CLOSES["points"][-1]
    return base + (f"For example, on {_dday(d)} gold closed at ${c:,.2f} an ounce, which is ${c / OZT_G:,.2f} a gram of 24K "
                   f"and ${c / OZT_G * PURITY[22]:,.2f} a gram of 22K.")


def ondate_first():
    """First day of the daily history (A29, task 202612170055): the feed's first close if recorded, else the oldest close we hold."""
    if not CLOSES:
        return None
    hf = CLOSES.get("history_from") or ""
    try:
        from datetime import datetime as _dt
        f = _dt.strptime(hf[:10], "%Y-%m-%d") if hf else None
    except ValueError:
        f = None
    oldest = CLOSES["points"][0][0]
    return min(f, oldest) if f else oldest


def ondate_desc():
    f = ondate_first()
    if not f:
        return "Find the gold price on a past date in our daily history: the daily close per gram, ounce, 10 g and tola, 24K to 14K, in dollars or your currency."
    return (f"Gold price on a past date, from {f.day} {f.strftime('%b %Y')}: the daily close per gram, ounce, 10 g and tola, "
            "24K to 14K, in dollars or your currency, with the change since.")


def ondate_range_faq():
    f = ondate_first()
    base = ("The date box accepts every trading day in our daily history, which runs from its first close to the latest one. "
            "Pick a day outside it and the tool names the range instead of guessing.")
    if not f:
        return base
    lead = (f"Our daily history starts on {_dday(f)}, so the tool returns closes from that day to the latest close. " if CLOSES.get("history_from")
            else f"Our daily history reaches back to at least {_dday(f)}; the exact first date shows under the tool when the history loads. ")
    return (lead + base.split(". ", 1)[1] +
            " For older years, our guide to gold price history gives key yearly prices from 1971.")


def ondate_recent():
    """Server-rendered table of the last 10 daily closes (gold-closes.json, when fresh) so the page carries real dated figures without the script."""
    if not CLOSES:
        return ""
    pts = CLOSES["points"][-10:]
    rows = "".join(f'<tr><th scope="row">{_dday(d)}</th><td>${c:,.2f}</td><td>${c / OZT_G:,.2f}</td><td>${c / OZT_G * PURITY[22]:,.2f}</td>'
                   f'<td>${c / OZT_G * PURITY[21]:,.2f}</td><td>${c / OZT_G * PURITY[18]:,.2f}</td></tr>' for d, c in reversed(pts))
    return ('<section class="band"><div class="wrap"><div class="prose">\n<h2>Gold price on recent dates</h2>\n'
            f'<div class="tbl-wrap"><table class="tbl tbl-dates"><caption>Daily closing gold price in US dollars, last 10 trading days to {_dday(pts[-1][0])}</caption>'
            '<thead><tr><th scope="col">Date</th><th scope="col">Per troy ounce</th><th scope="col">24K per gram</th><th scope="col">22K per gram</th>'
            f'<th scope="col">21K per gram</th><th scope="col">18K per gram</th></tr></thead><tbody>{rows}</tbody></table></div>\n'
            '<p class="small">Daily closing spot prices from <a href="https://xaus.com" rel="noopener">xaus.com</a>. Per gram = price per ounce ÷ 31.1035 × purity '
            '(22K 91.67%, 21K 87.5%, 18K 75%). Spot value only, before dealer premium, making charges and tax. Use the tool above for older dates and other currencies.</p'
            + _month_pages_line() + '\n'
            '</div></div></section>\n')


def _month_pages_line():
    """Links to the monthly data pages (A54, build/content_data.py), when any are built."""
    try:
        import content_data
        ls = content_data.month_links()
    except Exception:
        ls = []
    if not ls:
        return ""
    return ('<p>Every close of a finished month, in US dollars, pounds, Canadian and Australian dollars: '
            + ", ".join(f'<a href="{p}">{n}</a>' for p, n in ls[:6]) + '.</p>')


ONDATE_HOW = '''<h2>How the price on a date is worked out</h2>
<p><strong>Price per gram on a date = that day's closing price per troy ounce ÷ 31.1035 × purity × the dollar rate for your currency.</strong> One troy ounce is 31.1035 grams and one tola is 11.6638 grams (see <a href="/guides/gold-facts-and-figures/">gold facts and figures</a>). Purity is 91.67% for 22K, 87.5% for 21K, 75% for 18K and 58.5% for 14K; 24K is counted as pure.</p>
<h3>Weekends and holidays</h3>
<p>Gold has no daily close on days the market is shut. If you pick a Saturday, a Sunday or a holiday, the tool shows the last close before it and says so.</p>
<h3>Why other currencies need your rate</h3>
<p>The closes are in US dollars. The UAE dirham, Saudi riyal, Qatari riyal, Bahraini dinar and Omani rial are pegged to the dollar, so the tool converts them at the peg. Every other currency moves against the dollar each day, and converting an old price at today's rate would give a figure nobody paid. Enter the rate your central bank or tax authority published for that day, and the tool converts with it.</p>
<h3>What the figure is for</h3>
<p>It is the spot price of the metal on that day: useful for records, for checking an old receipt, or as a starting point for an inheritance or a tax question. It is not a valuation. Tax authorities and courts often name the price or the valuer they accept, so check their rules first. Our guide <a href="/guides/how-to-value-inherited-gold/">how to value inherited gold</a> explains the date of death value, and the <a href="/tools/gold-value-calculator/">gold value calculator</a> values gold at today's price.</p>'''


tool_page("/tools/gold-price-on-a-date/", "Gold Price on a Date", "Gold Price on a Past Date: Daily Close per Gram and Tola",
          ondate_desc(),
          "Gold price on a date", ondate_lede(), art.art_date(), ui.ondate_tool(), ONDATE_HOW,
          [("How do I find the gold price on a specific date?", "Pick the date in the tool above. It shows the daily closing spot price for that day per gram, per troy ounce, per 10 grams and per tola, for the karat you choose, from daily closes in US dollars."),
           ("Why does the tool show a different date from the one I picked?", "Gold has no closing price on weekends and market holidays. The tool then shows the last close before the date you picked and tells you so."),
           ("Can I see the old price in my own currency?", "Yes. Dirhams, Saudi and Qatari riyals, Bahraini dinars and Omani rials convert at their fixed dollar peg. For any other currency, enter the dollar exchange rate for that day, for example from your central bank, and the tool converts at that rate. It never uses today's rate for a past price."),
           ("Can I use this price for tax or an inheritance?", "Use it as a reference for your records. It is the spot price of the metal, not a valuation. Tax authorities often say which price or valuer they accept, so confirm with them or a tax professional."),
           ("How far back does the history go?", ondate_range_faq())],
          [G("how-to-value-inherited-gold", "How to value inherited gold", "Date of death value, melt value and tax rules."),
           G("gold-price-history-explained", "Gold price history explained", "Key prices from 1971 to 2025."),
           G("how-to-pay-tax-on-selling-gold-in-the-uk", "Tax on gold in the UK", "Capital gains tax and exempt coins."),
           G("how-to-pay-tax-on-selling-gold-in-the-us", "Tax on selling gold in the US", "Collectibles rate and cost basis.")],
          priority="0.8", extra=ondate_recent())

# Scrap gold calculator (A54, 31 Dec 2026; tier 1 queue row 4, "how much is 14k gold worth": top 10 is ten small calculator sites)
DWT_G = 1.55517384


def _scrap_figs():
    from registry import ref_has
    if not REF:
        return None
    w = REF["updated"].strftime("%d %B %Y").lstrip("0")
    f = {"when": w, "oz": money_ref(REF["oz"], "USD", 0),
         "d14": money_ref(ref_karat_g(14) * DWT_G), "d10": money_ref(ref_karat_g(10) * DWT_G), "d18": money_ref(ref_karat_g(18) * DWT_G),
         "g14": money_ref(ref_karat_g(14)), "g10": money_ref(ref_karat_g(10))}
    for c in ("GBP", "CAD", "AUD"):
        f[c] = ref_has(c)
    if f["GBP"]:
        f["g9gbp"] = money_ref(ref_karat_g(9), "GBP")
        f["g18gbp"] = money_ref(ref_karat_g(18), "GBP")
    if f["CAD"]:
        f["g14cad"] = money_ref(ref_karat_g(14), "CAD")
    if f["AUD"]:
        f["g18aud"] = money_ref(ref_karat_g(18), "AUD")
    return f


def scrap_lede():
    rule = "Scrap gold is worth its weight × its purity × the price of pure gold. "
    end = " Add each karat on its own line below, in pennyweight, grams or troy ounces, and see the whole lot in US, British, Canadian and Australian money."
    f = _scrap_figs()
    if not f:
        return rule + "So 10 dwt of 14K gold holds 5.85 dwt of pure gold." + end
    uk = f' In the UK, 1 gram of 9ct is worth {f["g9gbp"]} and 1 gram of 18ct {f["g18gbp"]}.' if f["GBP"] else ""
    return (rule + f'At the last reported spot price of {f["oz"]} an ounce ({f["when"]}), 1 pennyweight of <a href="/gold-price/14k/">14K gold</a> is worth {f["d14"]} as metal, '
            f'1 dwt of <a href="/gold-price/10k/">10K</a> {f["d10"]} and 1 dwt of <a href="/gold-price/18k/">18K</a> {f["d18"]}.' + uk + end)


def scrap_desc():
    f = _scrap_figs()
    if not f:
        return "Scrap gold calculator: value a mix of 9K, 10K, 14K, 18K and 22K gold by pennyweight, grams or troy ounces, in USD, GBP, CAD and AUD at the live price."
    day = f'{REF["updated"].day} {REF["updated"].strftime("%b")}'
    return (f"{day}: 14K scrap gold is worth {f['d14']} per dwt, 10K {f['d10']} per dwt as metal. "
            "Value a mixed lot by karat in grams, dwt or ounces, in USD, GBP, CAD and AUD.")


def scrap_faq_dwt():
    q = "How much is 14K scrap gold worth per pennyweight?"
    f = _scrap_figs()
    if not f:
        return (q, "Multiply the price of 1 gram of pure gold by 0.585 (14K) and by 1.5552 (grams in a pennyweight). The calculator shows the live figure in your currency.")
    return (q, f"At the last reported spot price ({f['when']}), 1 dwt of 14K gold holds {f['d14']} of gold as metal, 10K {f['d10']} and 18K {f['d18']}. "
               "A buyer pays a share of these figures. The table in the calculator shows the live price per dwt and per gram for every karat.")


def scrap_faq_uk():
    q = "What is 9ct scrap gold worth per gram in the UK?"
    f = _scrap_figs()
    if not f or not f["GBP"]:
        return (q, "9ct gold is 37.5% gold (hallmark 375), so 1 gram holds 0.375 g of gold. Multiply by today's price of 1 gram of pure gold in pounds; the calculator does it live.")
    return (q, f"At the last reported spot price ({f['when']}), 1 gram of 9ct gold (hallmark 375) holds {f['g9gbp']} of gold as metal and 1 gram of 18ct (750) {f['g18gbp']}. "
               "UK buyers pay a share of this. Set the currency to GBP in the calculator for the live figure.")


SCRAP_HOW = f'''<h2>How the calculator values scrap gold</h2>
<p><strong>Melt value = weight in grams × purity × spot price per gram of pure gold</strong>, worked out for each line and added up.</p>
<p>Pennyweight and troy ounces are converted to grams first: 1 pennyweight (dwt) is 1.55517384 g and 20 dwt make 1 troy ounce of 31.1034768 g. Purity comes from the karat: 24K is calculated as pure gold, 22K as 91.67%, 18K as 75%, 14K as 58.5%, 10K as 41.7% and 9K as 37.5%.</p>
<p>Example at an example spot price of {money(SPOT)} an ounce: 5 dwt of 14K is 7.7759 g × 0.585 = 4.5489 g of pure gold, worth {money(4.5489 * g())}. Add 3 dwt of 10K (4.6655 g × 0.417 = 1.9455 g, {money(1.9455 * g())}) and the lot holds 6.4944 g of gold, worth {money(6.4944 * g())} as metal.</p>
<h2>Sort before you weigh</h2>
<p>Buyers test and pay by karat, so sort your pieces into piles by stamp first: 10K or 417, 14K or 585, 18K or 750, and in the UK 9ct or 375. Weigh each pile on a scale that reads to 0.01 g and enter it on its own line. Put aside anything stamped GF, GP, RGP, HGE or "gold filled": it is a thin layer of gold over base metal and has little scrap value. Take out stones, steel clasp springs and watch movements, or expect the buyer to deduct their weight. Our guides <a href="/guides/14k-gold-stamp-meaning/">what a 14K stamp means</a> and <a href="/guides/gold-hallmarks-explained/">gold hallmarks explained</a> show where to look.</p>
<h2>Why an offer is lower than melt value</h2>
<p>A refiner, dealer, jeweller or pawnbroker has to melt and refine your gold before it can sell it, and it keeps a margin. Its offer is a percentage of melt value, or a price per gram or per dwt already below the spot figure for that karat. Move the slider to the percentage a buyer quotes, or divide a quoted price per dwt by the figure in the table for the same karat. The <a href="/gold-price/14k/#per-gram">14K gold price page</a> works through one such offer step by step. Our guides on <a href="/guides/how-to-sell-gold-in-the-usa/">selling gold in the US</a>, <a href="/guides/how-to-sell-gold-in-the-uk/">selling gold in the UK</a> and <a href="/guides/scrap-gold-explained/">scrap gold explained</a> show how to compare buyers.</p>
<h2>Sources</h2>
<p>Unit factors from the US National Institute of Standards and Technology (NIST): 1 troy ounce is 31.1034768 g and 1 pennyweight is 1.55517384 g. The UK hallmark numbers are the legal standards of fineness in the Hallmarking Act 1973: 375, 585, 750, 916, 990 and 999 parts per thousand.</p>
<ul>
<li><a href="https://www.nist.gov/document/precious-metals-conversion-information-march2015pdf" rel="noopener" target="_blank">NIST Office of Weights and Measures: Conversion Factors for Precious Metal Sales</a></li>
<li><a href="https://www.nist.gov/document/2027-hb-44-appendix-c" rel="noopener" target="_blank">NIST Handbook 44 (2027), Appendix C: General Tables of Units of Measurement</a></li>
<li><a href="https://www.legislation.gov.uk/ukpga/1973/43/schedules" rel="noopener" target="_blank">UK Hallmarking Act 1973, Schedule 2: standards of fineness</a></li>
</ul>'''

tool_page("/tools/scrap-gold-calculator/", "Scrap Gold Calculator", "Scrap Gold Calculator: Value by Karat in DWT, Grams or Ounces",
          scrap_desc(),
          "Scrap gold calculator: what is your mixed gold worth?", scrap_lede(),
          art.art_value(), ui.scrap_tool(), SCRAP_HOW,
          [scrap_faq_dwt(), scrap_faq_uk(),
           ("How do I value a bag of mixed karat gold?", "Sort it into piles by stamp, weigh each pile, and enter each one on its own line with its karat. The calculator adds the pure gold in every line and values the total at the live price."),
           ("What is a pennyweight?", "A unit of weight used in the US jewelry and scrap trade: 1.55517384 grams, or one twentieth of a troy ounce. To turn a price per dwt into a price per gram, divide it by 1.5552."),
           ("Why is a buyer's offer lower than the calculator?", "The calculator gives melt value: the pure gold at spot. A buyer deducts its refining cost and margin, and may test a lower purity than the stamp. Ask each buyer for its measured weight, the purity it found and its percentage of melt, then compare."),
           ("Does gold plated or gold filled jewelry count?", "No. Pieces stamped GP, GF, RGP or HGE have only a thin layer of gold over base metal and are worth little as scrap. Leave them out of the weights you enter.")],
          [G("scrap-gold-explained", "Scrap gold explained", "How buyers price broken and unwanted gold."),
           G("how-to-sell-gold-in-the-usa", "How to sell gold in the US", "Where to sell, what to ask, what gets reported."),
           G("how-to-sell-gold-in-the-uk", "How to sell gold in the UK", "Buyers, hallmarks and what you are paid."),
           G("10k-gold-worth", "How much is 10K gold worth?", "41.7% gold, priced per gram and per dwt.")],
          priority="0.9")

# Gold coin melt value table (A54, 1 Jan 2027; TIER1.md tools list, queue themes "melt value of a gold sovereign",
# "American Gold Eagle melt value"). Coin facts live once, in ui.COINS, each with the mint's own page.
def _coin_figs():
    if not REF:
        return None
    gp = REF["oz"] / OZT_G
    f = {"when": REF["updated"].strftime("%d %B %Y").lstrip("0"), "oz": money_ref(REF["oz"], "USD", 0),
         "sov": money_ref(7.322 * gp), "half": money_ref(3.661 * gp), "GBP": ref_has("GBP")}
    if f["GBP"]:
        f["sovgbp"] = money_ref(7.322 * gp, "GBP")
        f["ozgbp"] = money_ref(REF["oz"], "GBP", 0)
    return f


def coin_lede():
    rule = "A gold coin's melt value is the fine gold in it times the spot price. A 1 oz American Eagle, Buffalo, Maple Leaf, Britannia, Krugerrand or Kangaroo each holds exactly one troy ounce of gold"
    f = _coin_figs()
    if not f:
        return rule + ", and a full sovereign 7.322 g. The table below values each coin at the live price."
    uk = f' In pounds: {f["ozgbp"]} for a 1 oz Britannia and {f["sovgbp"]} for a sovereign.' if f["GBP"] else ""
    return (rule + f', so at the last reported spot price ({f["when"]}) each is worth {f["oz"]} as metal. '
            f'A full <a href="/guides/how-to-buy-gold-sovereigns/">gold sovereign</a> (7.322 g of gold) is worth {f["sov"]} and a half sovereign {f["half"]}.' + uk +
            " The table below updates with the live price.")


def coin_desc():
    f = _coin_figs()
    if not f:
        return "Gold coin melt value at the live price: American Eagle, Buffalo, Maple Leaf, Britannia, Sovereign, Krugerrand and Kangaroo, with each mint's weights."
    day = f'{REF["updated"].day} {REF["updated"].strftime("%b")}'
    return (f"{day}: a 1 oz Eagle, Maple Leaf or Krugerrand holds {f['oz']} of gold, a sovereign {f['sov']}. "
            "Melt value of 11 coins in USD, GBP, CAD, AUD.")


def coin_faq_sov():
    q = "What is the melt value of a gold sovereign?"
    f = _coin_figs()
    if not f:
        return (q, "A full sovereign weighs 7.98 g and is 22 carat, and the Royal Mint gives its gold content as 7.322 g. Multiply 7.322 by today's price of 1 gram of pure gold; the table does it live.")
    gbp = f" ({f['sovgbp']})" if f["GBP"] else ""
    return (q, f"A full sovereign weighs 7.98 g and is 22 carat; the Royal Mint gives its gold content as 7.322 g. At the last reported spot price ({f['when']}) that gold was worth {f['sov']}{gbp}, "
               f"and a half sovereign about {f['half']}. Set the currency above for the live figure.")


def coin_faq_eagle():
    q = "What is the melt value of a 1 oz American Gold Eagle?"
    f = _coin_figs()
    tail = "It weighs 33.931 g because it is 22K: 91.67% gold, 3% silver and the rest copper. The extra weight is alloy, so it adds nothing to the melt value."
    if not f:
        return (q, "The US Mint states that the 1 oz Eagle contains one troy ounce of gold, so its melt value is the spot price of one ounce. " + tail)
    return (q, f"The US Mint states that the 1 oz Eagle contains one troy ounce of gold, so its melt value is the spot price of one ounce: {f['oz']} at the last reported price ({f['when']}). " + tail)


def _coin_spec_table():
    from ui import COINS, COIN_SRC
    rows = "".join(f'<tr><th scope="row">{nm}</th><td>{cty}</td><td>{gw}</td><td>{pur}</td><td>{ft}</td><td><a href="{COIN_SRC[sk][1]}" rel="noopener" target="_blank">mint page</a></td></tr>'
                   for _, nm, cty, gw, pur, _, ft, sk, _ in COINS)
    return ('<div class="tbl-wrap"><table class="tbl"><caption>Official weight, purity and gold content of each coin, from the issuing mint</caption>'
            '<thead><tr><th scope="col">Coin</th><th scope="col">Country</th><th scope="col">Weight</th><th scope="col">Purity</th><th scope="col">Fine gold</th><th scope="col">Source</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')


def coin_how():
    from ui import COIN_SRC
    src = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{t}</a></li>' for t, u in COIN_SRC.values())
    return f'''<h2>How the table values each coin</h2>
<p><strong>Melt value = fine gold in the coin × spot price of pure gold</strong>, in grams: one troy ounce is 31.1034768 g (NIST). The fine gold is the figure each mint publishes, not the weight on a scale.</p>
<p>A 22 carat coin weighs more than the gold in it. A 1 oz <a href="/guides/how-to-buy-krugerrands/">Krugerrand</a> weighs 33.930 g and a 1 oz American Eagle 33.931 g, because copper (and in the Eagle some silver) is added to make the coin harder. Both still contain one troy ounce of gold, the same as a 31.1 g Maple Leaf or Britannia in 99.99% gold. So a Krugerrand and a Maple Leaf have the same melt value.</p>
<p>The sovereign is the exception that is not a whole ounce. The Royal Mint gives 7.980 g at 22 carat, with 7.322 g of gold, about 0.2354 troy oz. The Royal Mint's sizes page lists the half sovereign at 3.99 g in the same 916.7 alloy; we use half of the full coin's 7.322 g, 3.661 g, as its gold content. Our guide on <a href="/guides/sovereign-gold-weight/">sovereign gold weight</a> covers the pawn and pavan units too.</p>
{_coin_spec_table()}
<p class="small muted">The US Mint gives the Buffalo's fine gold (1.000 troy ounce, 99.99%) but not its weight on a scale. The Kangaroo weight is the Perth Mint's minimum.</p>
<h2>Melt value is not the price you pay or receive</h2>
<p>Dealers sell bullion coins for more than their melt value and buy them back for less, and the gap changes with the coin and the market. As one published reference point, the <a href="https://royalmint.com/invest/sell-your-precious-metals" rel="noopener" target="_blank">Royal Mint says</a> it buys back gold bullion coins at 96% of the live gold price. Ask any buyer for its price as a percentage of melt value, and compare. Older coins in poor condition, proofs, rare dates and graded coins are priced by collectors and can be worth well above their gold. Our guides on <a href="/guides/how-to-sell-gold-coins/">selling gold coins</a>, <a href="/guides/how-to-buy-gold-coins/">buying gold coins</a> and <a href="/guides/how-to-spot-fake-gold-coins/">spotting fake gold coins</a> go further.</p>
<h2>Sources</h2>
<p>Coin weights, purity and gold content are from each issuing mint's specification page, checked 1 January 2027. Unit factor from NIST.</p>
<ul>{src}<li><a href="https://www.nist.gov/document/2027-hb-44-appendix-c" rel="noopener" target="_blank">NIST Handbook 44 (2027), Appendix C: General Tables of Units of Measurement</a></li></ul>'''


tool_page("/tools/gold-coin-melt-value/", "Gold Coin Melt Value", "Gold Coin Melt Value: Eagle, Sovereign, Krugerrand and More",
          coin_desc(),
          "Gold coin melt value: what the gold in each coin is worth", coin_lede(),
          art.art_value(), ui.coin_tool(), coin_how(),
          [coin_faq_eagle(), coin_faq_sov(),
           ("Why does a 22 carat coin weigh more than an ounce?", "Because the ounce is the gold in it. A 1 oz Krugerrand or American Eagle is 91.67% gold, so it needs about 33.93 g of metal to hold 31.10 g of gold. The rest is copper, and in the Eagle some silver."),
           ("Is a Krugerrand worth less than a Maple Leaf because it is 22 carat?", "Not as metal. Both hold one troy ounce of gold, so they have the same melt value. Dealers may price them differently because of demand, which is a question of premium, not gold content."),
           ("Will a dealer pay the melt value for my coins?", "Usually a little less. A dealer buys below the spot value of the gold and sells above it. Ask for the offer as a percentage of melt, and get more than one quote."),
           ("Does the face value matter?", "No. The $50 on an Eagle or a Maple Leaf, or the £100 on a Britannia, is legal tender value only. A bullion coin trades on its gold.")],
          [G("how-to-sell-gold-coins", "How to sell gold coins", "Where to sell and how offers compare to melt."),
           G("how-to-buy-gold-sovereigns", "How to buy gold sovereigns", "Sizes, weights and UK tax."),
           G("how-to-buy-krugerrands", "How to buy Krugerrands", "Every size and its gold content."),
           G("how-to-buy-gold-coins", "How to buy gold coins", "Bullion coins compared, with premiums.")],
          priority="0.9")

# hub (the count follows TOOLS, so it stays right when a tool is added)
_N_TOOLS = {8: "eight", 9: "nine", 10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen"}.get(len(TOOLS), str(len(TOOLS)))

# Hub body (A29, task 202612212321): answer-first lede, "Which tool do I need?" table, method and source per tool, FAQs.
# Keyed by href so a tool removed from TOOLS drops out here too; a new tool without a row simply has no row.
HUB_PICK = {
    "/gold-price/": ("What is the gold rate today?", "Currency", "The price per ounce, gram, kilo and tola for 24K down to 9K, with its time"),
    "/tools/gold-value-calculator/": ("What is my gold jewellery worth?", "Weight, karat and currency; optionally a buyer's offer as a % of melt", "The melt value, and what an offer at that % would pay"),
    "/tools/scrap-gold-calculator/": ("What is a mixed lot of scrap gold worth?", "Up to five lines of weight (dwt, grams or troy ounces) and karat, 9K to 24K", "The melt value of the whole lot in USD, GBP, CAD and AUD"),
    "/tools/gold-coin-melt-value/": ("How much gold is in my coins?", "How many of each coin you hold", "The fine gold in each coin and its melt value, with a total"),
    "/tools/gold-unit-converter/": ("How many grams are in a tola or an ounce?", "An amount and its unit", "The same weight in grams, troy ounces, tola, vori, pennyweight, kilos and other units, and its value at a karat"),
    "/tools/jewellery-price-calculator/": ("Why is a jewellery bill higher than the gold rate?", "Weight, karat, the rate per gram, making charge, other charges and tax", "The gold value, making charge, tax, total bill and cost per gram"),
    "/tools/zakat-on-gold-calculator/": ("How much zakat do I owe on my gold?", "Gold by karat in grams, tola or vori; optionally cash and debts", "The pure gold, the nisab check and the 2.5% due, step by step"),
    "/tools/karat-purity-converter/": ("What do 916, 750 and 585 mean?", "A karat, a purity percentage or a hallmark", "The other two, and the value of a gram at that purity"),
    "/tools/dubai-vs-home-gold-price/": ("Is gold cheaper in Dubai than at home?", "Home country, weight, karat, making charges, VAT, duty or a local quote", "Both prices side by side, with spot figures kept apart from retail costs"),
    "/tools/gold-price-on-a-date/": ("What was the gold price on a past date?", "A date, a currency and a karat", "The daily close per gram, ounce, 10 g and tola, and the change since"),
    "/tools/gold-savings-planner/": ("How much should I save each month to own gold?", "The gold you want, its karat, what you own now and a target date", "The monthly saving needed at today's price"),
    "/my-gold/": ("What is all the gold I own worth?", "Each piece: what it is, weight, karat, stones and, optionally, what you paid", "The value of each piece and the total, by karat, with a zakat check"),
    "/gold-market-signal/": ("What is moving the gold price?", "Nothing: open the page", "A reading scored from bearish to bullish, with the forces behind it"),
    "/tools/gold-price-widget/": ("How do I show gold prices on my website?", "Currency, unit, karats and style", "One line of code that shows live prices on your page"),
}

HUB_METHOD = {
    "/gold-price/": "Spot gold in US dollars from xaus.com, converted at the day's exchange rate and multiplied by the purity of each karat.",
    "/tools/gold-value-calculator/": "Weight in grams × purity × the price of a gram of pure gold.",
    "/tools/scrap-gold-calculator/": "The same melt formula for each line, with pennyweight and troy ounces converted to grams at the NIST factors, then added up.",
    "/tools/gold-coin-melt-value/": "The fine gold in each coin, from the issuing mint's specification page, × the spot price.",
    "/tools/gold-unit-converter/": "Fixed factors: 31.1034768 g a troy ounce and 1.55517384 g a pennyweight (NIST), 11.6638 g a tola, 11.664 g a vori, 37.429 g a Hong Kong tael, 37.7994 g a Singapore tahil.",
    "/tools/jewellery-price-calculator/": "Gold value + making charge + other charges, then tax on all three. The rate can be the spot-based rate or your jeweller's own.",
    "/tools/zakat-on-gold-calculator/": "Pure gold by karat, compared with the nisab of 85 g of gold or 595 g of silver, then 2.5% of the zakatable total.",
    "/tools/karat-purity-converter/": "The fineness of each standard hallmark (916 for 22K, 750 for 18K, 585 for 14K, 375 for 9K); any other karat is karat ÷ 24.",
    "/tools/dubai-vs-home-gold-price/": "One spot price converted into dirhams and your currency; the making charges, VAT and duty you enter are added separately.",
    "/tools/gold-price-on-a-date/": "Daily closing prices in US dollars from xaus.com, held in our daily history; pegged currencies convert at the peg.",
    "/tools/gold-savings-planner/": "Gold still needed × purity × today's price ÷ the months left.",
    "/my-gold/": "The melt formula for each piece at the live price. Your pieces stay in your browser unless you choose to sign in.",
    "/gold-market-signal/": "Technical indicators on daily xaus.com prices, combined with a brief from our analysis desk, updated four times a day, that cites official sources.",
    "/tools/gold-price-widget/": "The live spot feed, reused for up to 5 minutes in each visitor's browser, and exchange rates for up to 6 hours.",
}

HUB_FAQS = [
    ("Are these gold calculators free?", "Yes. Every tool is free to use, with no account and no limit. My Gold Vault works without signing in; an email sign-in is optional and only saves your pieces to an account."),
    ("Which gold price do the tools use?", "The international spot price of gold in US dollars per troy ounce, from xaus.com, converted into your currency at the daily rate from ExchangeRate-API. The price of a karat is that spot price × its purity, for example 0.9167 for 22K and 0.75 for 18K. The jewellery and Dubai tools also accept a rate you were quoted."),
    ("How often do the prices update?", "Your browser fetches the spot price when a page opens and keeps it for 60 seconds, and each page shows the time of the price next to its figures. Exchange rates update once a day. At weekends the price is the last close from Friday. If the feed cannot be reached, the tools show a fixed example set labelled as examples, never an old price presented as current."),
    ("Is the result the price a shop will charge or pay?", "No. The tools give spot-based values: what the gold itself is worth at the international price. Shops charge more because of making charges, dealer premiums, duty and tax, and buyers pay less than melt value. The jewellery price, scrap and value calculators let you add those costs or a buyer's percentage to see a realistic figure."),
]


def hub_pick_table():
    names = {h: n for h, n, _, _ in TOOLS}
    rows = "".join(f'<tr><th scope="row" data-l="Question">{HUB_PICK[h][0]}</th><td data-l="Tool"><a href="{h}">{names[h]}</a></td><td data-l="You enter">{HUB_PICK[h][1]}</td><td data-l="You get">{HUB_PICK[h][2]}</td></tr>'
                   for h, _, _, _ in TOOLS if h in HUB_PICK)
    return ('<div class="tbl-wrap tbl-stack"><table class="tbl tbl-text"><caption>Which gold tool answers your question</caption>'
            '<thead><tr><th scope="col">Your question</th><th scope="col">Tool</th><th scope="col">You enter</th><th scope="col">You get</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')


def hub_method_list():
    return "<ul>" + "".join(f'<li><a href="{h}"><strong>{n}</strong></a>: {HUB_METHOD[h]}</li>' for h, n, _, _ in TOOLS if h in HUB_METHOD) + "</ul>"


def hub_lede():
    return (f"{_N_TOOLS.capitalize()} free gold tools, each answering one question: what your gold is worth, today's rate by karat, "
            "how much zakat is due, what a unit or a hallmark means. Prices are the live spot price from xaus.com converted at the day's exchange rate, "
            "with the source and time shown beside every figure. Find your question in the table below.")


page("/tools/", "Gold calculators and tools", f"{_N_TOOLS.capitalize()} free gold tools: live prices in 36 currencies, value, unit, jewellery and zakat calculators, karat converter, savings planner and more.",
     f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>Gold calculators</h1><p class="lede">{hub_lede()}</p></div>
<div class="art">{art.art_price()}</div></div></section>
<section class="band"><div class="wrap">{tool_grid(lambda x: x)}</div></section>
<section class="band band-cream2"><div class="wrap"><div class="prose">
<h2>Which tool do I need?</h2>
<p>Start from the question you have. Each row names the tool, what you type in and what it gives back.</p>
{hub_pick_table()}
<h2>How each tool works and where its numbers come from</h2>
<p>Every tool calculates at full precision and rounds only the figure it shows. The formulas, constants and rounding rules are set out in full on our <a href="/methodology/">methodology and sources</a> page, and the standard units and purities, with their sources, are in <a href="/guides/gold-facts-and-figures/">gold facts and figures</a>.</p>
{hub_method_list()}
<h2>Questions</h2>
{faq_block(HUB_FAQS)}
</div></div></section>''',
     schema=[{"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
         {"@type": "ListItem", "position": i + 1, "name": n, "url": DOMAIN + h} for i, (h, n, _, _) in enumerate(TOOLS)]}, faq_ld(HUB_FAQS)],
     crumbs=[(None, "Tools")], nav="tools", priority="0.9")
