"""Tool pages and the tools hub."""
from registry import page, DOMAIN, TOOLS, tool_grid, BRAND, ORG_REF, REF, REF_FX, ref_has, money_ref, OZT_G, CURRENCIES, PURITY, ref_karat_g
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
    return f'''<section class="band"><div class="wrap"><div class="prose">
<h2>Nisab today</h2>{lead}{table}{ex}
<h3>Which nisab figure should I use?</h3>
<p>Both 85 g and 87.48 g describe the classical 20 mithqal of gold; zakat bodies convert it differently. The silver nisab is 595 g of pure silver, a much lower amount of money; choose Silver in the calculator to see its value today. Many scholars advise the silver nisab when gold is held together with cash and other assets. Our guide <a href="/guides/zakat-on-gold-explained/">zakat on gold explained</a> lists which bodies use which figure. Please confirm the nisab you follow with a scholar you trust.</p>
</div></div></section>
'''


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


tool_page("/tools/gold-value-calculator/", "Gold Value Calculator", "Gold Value Calculator: How Much Is My Gold Worth Today?",
          "How much is your gold worth? Enter the weight in grams, tola or ounces and the karat to see its melt value at the live price and what a buyer pays.",
          "Gold value calculator: how much is your gold worth?", "Enter the weight and karat to see what your gold is worth as metal at the live price, in 36 currencies. The rule is simple: weight in grams × purity × the price of 1 gram of pure gold, so 10 g of 14K gold holds 5.85 g of pure gold.",
          art.art_value(), ui.value_tool("v", heading=False),
          f'''<h2>How the value is calculated</h2>
<p><strong>Melt value = weight in grams × purity × spot price per gram of pure gold.</strong></p>
<p>Purity comes from the karat: 24K is calculated as pure gold, 22K as 91.67%, 21K as 87.5%, 18K as 75%, 14K as 58.5%, 10K as 41.7% and 9K as 37.5%. Weights in tola, troy ounces, pennyweight or kilos are converted to grams first.</p>
<p>Example: 10 g of 14K gold at an example spot price of {money(SPOT)} per ounce: 10 × 0.585 × {money(g())} = {money(melt(10, 14))}.</p>
<h2>What shops deduct, and why an offer differs from the result</h2>
<p>The calculator gives melt value: the pure gold in the piece at the international spot price. A shop or gold buyer pays less than that, because it has to turn your item back into pure gold and sell it on. An offer is usually stated as a percentage of melt value, or as a price per gram that is already below the spot rate for that karat. Broken and unwanted jewellery sold this way is scrap gold; <a href="/guides/scrap-gold-explained/">scrap gold explained</a> shows how buyers price it.</p>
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
<p>The result is only as good as the two figures you enter. Weigh the piece in grams on a scale that reads to 0.01 g, and read the karat from its hallmark: 585 means 14K, 750 means 18K and 916 means 22K. Our guide <a href="/guides/how-to-calculate-gold-value-at-home/">how to calculate gold value at home</a> walks through both steps, and the <a href="/gold-price/14k/">14K gold price page</a> shows today's rate per gram in every currency.</p>''',
          [("How much is my gold worth?", "Multiply its weight in grams by its purity and by today's price of 1 gram of pure gold. That is its melt value. A buyer pays a percentage of melt value after deducting refining costs and margin, so ask for that percentage before you sell."),
           ("What is melt value?", "The value of the pure gold in an item at the current spot price, before any buyer's deductions."),
           ("Why does the calculator use grams?", "The spot price is set per troy ounce, and dividing by 31.1034768 gives the price per gram. Grams are the most precise unit for jewellery, and every other unit converts from them."),
           ("How accurate is the result?", "As accurate as the weight and karat you enter and the price feed. Results are calculated before rounding. A buyer's own test may find a slightly different purity."),
           ("Does it include stones?", "No. Weigh gold without stones where you can. Stones are valued separately, if at all.")],
          [G("how-much-is-a-14k-gold-chain-worth", "How much is a 14K chain worth?", "Melt value, deductions and how to get a better offer."),
           G("how-to-sell-gold-safely", "How to sell gold safely", "Eight steps to a fair price."), G("gold-hallmarks-explained", "Gold hallmarks explained", "Read the stamp before you weigh.")], "1.0", extra=value_today())

def convert_lede():
    """Answer-first lede for the gold unit converter (A41, queue row 34): the factors people search, then the dated value of 1 gram and 1 tola."""
    base = ('1 troy ounce is 31.1035 grams, 1 tola is 11.6638 grams, 1 pennyweight is 1.5552 grams and 1 Hong Kong tael is 37.429 grams. '
            'Enter any amount below and every unit fills in at once, with its value at the karat you choose. ')
    end = (' For the full tola table see <a href="/guides/tola-to-grams/">tola to grams</a>, and for why a troy ounce is heavier than a kitchen ounce, '
           '<a href="/guides/troy-ounce-vs-ounce/">troy ounce vs ounce</a>.')
    if not REF:
        return base + 'Values use today\'s <a href="/gold-price/24k/">24K gold price</a> in your currency.' + end
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    g24 = ref_karat_g(24)
    return (base + f'At the last reported spot price of {money_ref(REF["oz"], "USD", 0)} an ounce ({when}), 1 gram of '
            f'<a href="/gold-price/24k/">24K gold</a> is worth {money_ref(g24)} and 1 tola {money_ref(g24 * 11.6638, "USD", 0)}.' + end)


tool_page("/tools/gold-unit-converter/", "Unit Converter", "Gold Unit Converter: Grams to Troy Ounces, Tola and Tael",
          "Convert gold weight between grams, troy ounces, tola, pennyweight, kilograms and tael (Hong Kong and China), with its value at today's gold price.",
          "Gold unit converter: grams, troy ounces, tola and tael", convert_lede(),
          art.art_convert(), ui.convert_tool(),
          '''<h2>The conversion factors</h2>
<div class="tbl-wrap"><table class="tbl"><thead><tr><th scope="col">Unit</th><th scope="col">Grams</th></tr></thead><tbody>
<tr><th scope="row">Troy ounce</th><td>31.1034768</td></tr><tr><th scope="row">Tola</th><td>11.6638</td></tr><tr><th scope="row">Pennyweight (dwt)</th><td>1.55517384</td></tr>
<tr><th scope="row">Kilogram</th><td>1,000</td></tr><tr><th scope="row">Tael, Hong Kong</th><td>37.429</td></tr><tr><th scope="row">Tael, mainland China</th><td>50</td></tr><tr><th scope="row">Avoirdupois ounce</th><td>28.3495</td></tr></tbody></table></div>
<p>Every conversion goes through grams: <strong>amount × grams per unit = grams</strong>, then <strong>grams ÷ grams per target unit</strong>.</p>
<p>Gold is priced in troy ounces. A troy ounce is about 10% heavier than the ounce used for food and parcels, so never weigh gold on a scale set to ordinary ounces and compare it with a price per troy ounce.</p>''',
          [("How many grams are in a troy ounce?", "31.1034768 grams."), ("How many grams is 1 tola?", "11.6638 grams."),
           ("What is a pennyweight?", "One twentieth of a troy ounce, 1.555 grams. It is still used by some buyers in the United States."),
           ("Which tael does Gold Tally International use?", "Both common ones: the Hong Kong tael of 37.429 g, used in Hong Kong gold trading, and the 50 g tael used in mainland China."),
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


tool_page("/tools/jewellery-price-calculator/", "Jewellery Price Calculator", "Jewellery Price Calculator: Gold Rate, Making Charges, Tax",
          "Jewellery price calculator: weight and karat at today's gold rate, plus making charges (% or per gram), stones and GST or VAT, for the full bill.",
          "Jewellery price calculator: gold rate, making charges and tax", jewel_lede(),
          art.art_jewel(), ui.jewel_tool(),
          f'''<h2>The formula</h2>
<p><strong>Total = gold value + making charge + stones and other charges + tax.</strong></p>
<ul><li>Gold value = weight × rate per gram for the karat.</li><li>Making charge = a percentage of gold value, or an amount per gram.</li><li>Tax = rate × (gold value + making charge + other charges).</li></ul>
<p>The spot-based rate is the international price for that karat with nothing added. Shop rates are usually a little higher. For an exact bill, switch to "My jeweller's" and type the rate the shop shows.</p>
<p>The result also shows the effective price per gram and how far the bill sits above the gold value. That second figure is the part you do not get back when you sell.</p>''',
          [("What is a making charge?", "The cost of design, labour and the shop's margin, charged as a percentage of the gold value, an amount per gram or a fixed price. Our guide to <a href='/guides/gold-making-charges-explained/'>gold making charges</a> shows how each method changes the bill."),
           ("Which tax rate should I use?", "The rate charged where you buy. The presets cover common rates, and you can type any other. Rates change, so confirm with the shop."),
           ("Is wastage included?", "Add any wastage or value addition charge to the making charge percentage. Both are charges on top of the gold value."),
           ("Why is my shop's rate different from the spot-based rate?", "Shops add a margin and may round rates. Type the shop's rate to match its bill exactly.")],
          [G("how-jewellery-prices-are-calculated", "How jewellery prices are calculated", "Every line on the bill, explained."), G("is-gold-cheaper-in-dubai", "Is gold cheaper in Dubai?", "Where the saving comes from."),
           G("22k-vs-24k-gold", "22K vs 24K gold", "Which karat suits jewellery.")])

tool_page("/tools/zakat-on-gold-calculator/", "Zakat on Gold", "Zakat on Gold Calculator: Nisab Today and the 2.5% Due",
          "Zakat on gold calculator: enter grams or tola by karat and get the 2.5% due, with today's gold nisab (85 g and 87.48 g) in 20 currencies.",
          "Zakat on gold calculator: nisab today and the 2.5% due", "Zakat on gold is 2.5% of the value of your zakatable gold, once it and your other zakatable wealth reach the nisab of 85 g of pure gold (87.48 g for some bodies). Enter your gold by karat in grams or tola: the calculator finds the pure gold, compares it with the nisab and shows the amount due, step by step.",
          art.art_zakat(), ui.zakat_tool(),
          '''<h2>How it works</h2>
<ol class="steps-list"><li>Each weight is multiplied by its purity to find the pure gold.</li><li>Pure gold is valued at today's price per gram of 24K gold.</li>
<li>Cash and other assets you enter are added.</li><li>The total is compared with the nisab: 85 g of gold or 595 g of silver at today's price.</li>
<li>If the total is at or above the nisab, zakat is 2.5% of the whole total.</li></ol>
<p>Zakat is due on wealth held at or above the nisab for a full lunar year. Scholars differ on jewellery worn regularly and on which nisab to use. Our guide <a href="/guides/zakat-on-gold-explained/">zakat on gold explained</a> sets out the main views, and <a href="/guides/how-to-pay-zakat-on-gold-step-by-step/">how to pay zakat on gold, step by step</a> covers the zakat date and record keeping. For silver you own, see <a href="/guides/zakat-on-silver/">zakat on silver</a>, and for a jeweller's stock held for sale, <a href="/guides/how-to-pay-zakat-on-gold-business-stock/">zakat on jewellery shop stock</a>.</p>
<p class="callout">This calculator does the arithmetic. It is not a religious ruling. Please confirm what applies to you with a trusted scholar.</p>''',
          [("What is the nisab for gold?", "85 grams of pure gold for many zakat bodies, and 87.48 grams (7.5 tola) for others. Both come from the classical measure of 20 mithqal."),
           ("What is the nisab value today?", "It is the value of 85 grams (or 87.48 grams) of pure gold at today's price. The table on this page gives both figures in 20 currencies, and the calculator shows the live figure in your currency."),
           ("What is the nisab for silver?", "595 grams of pure silver. Because silver costs far less than gold, the silver nisab is a lower amount of money."),
           ("How much zakat is due on 10 tola of 22K gold?", "10 tola is 116.64 g. At 22K (91.67%) that is 106.92 g of pure gold, above the 85 g nisab, so zakat is 2.5% of it: the value of 2.67 g of pure gold at the price on your zakat date."),
           ("Is zakat paid on the whole amount or only the part above the nisab?", "On the whole zakatable amount, once it reaches the nisab."),
           ("Does Gold Tally International decide whether my jewellery is zakatable?", "No. Schools of thought differ. Enter the gold that is zakatable according to the guidance you follow.")],
          [G("zakat-on-gold-explained", "Zakat on gold explained", "Nisab, hawl, jewellery and a worked example."), G("tola-to-grams", "Tola to grams", "For weights recorded in tola."),
           G("gold-hallmarks-explained", "Gold hallmarks explained", "Find the karat of each piece.")], extra=nisab_today())

tool_page("/tools/karat-purity-converter/", "Karat and Purity", "Karat to purity converter: percentage and hallmark",
          "Convert gold karat to percentage purity, hallmark number and value per gram, in either direction, for 9K to 24K and any custom grade.",
          "Karat and purity converter", "Type a karat, a percentage or pick a hallmark. The other two fill in, with the value per gram, per tola and per ounce at today's price.",
          art.art_karat(), ui.karat_tool(),
          '''<h2>The formula</h2>
<p><strong>Purity = karat ÷ 24.</strong> Standard grades use their legal fineness: 14K is 58.5% (585) and 22K is 91.67% (916). 24K is calculated as pure gold.</p>
<p><strong>Value per gram = spot price per gram × purity.</strong></p>
<p>Hallmark numbers are parts per 1,000: 750 means 75% gold. A purity of 75% is 18 parts in 24, so 18K.</p>''',
          [("How do I convert karat to percentage?", "Divide the karat by 24 and multiply by 100. 18K is 18 ÷ 24 = 75%."),
           ("Why is 14K 58.5% and not 58.33%?", "14 ÷ 24 is 58.33%, but most 14K gold is made to the 585 standard, which allows a small margin above the minimum. Gold Tally International uses 58.5%."),
           ("What karat is 916?", "22K."), ("What karat is 875?", "21K, widely sold in the Gulf and Egypt.")],
          [G("gold-hallmarks-explained", "Gold hallmarks explained", "Every common mark and what it means."), G("22k-vs-24k-gold", "22K vs 24K gold", "Strength, colour and price."),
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
           ("Does the comparison include customs at home?", "No. Customs allowances and duty depend on your country, your residency and how much you carry. Check with your customs authority."),
           ("Can I get the 5% VAT back?", "Visitors may reclaim part of the UAE VAT on eligible purchases through the tourist refund scheme, after a processing fee. Untick VAT to see the price without it."),
           ("Where do the starting tax values come from?", "They are common published rates for gold jewellery. Confirm the current rate for your purchase.")],
          [G("is-gold-cheaper-in-dubai", "Is gold cheaper in Dubai?", "Savings, hidden costs and how to compare."), G("how-jewellery-prices-are-calculated", "How jewellery prices are calculated", "Making charges and tax."),
           G("tola-to-grams", "Tola to grams", "For prices quoted per tola.")])

tool_page("/tools/gold-savings-planner/", "Gold Savings Planner", "Gold savings planner: monthly saving to own gold by a date",
          "Find the monthly amount needed to own a set amount of gold by a chosen date, at today's price, with what-if figures and no forecasts.",
          "Gold savings planner", "Set a goal in grams, tola or ounces and a date. The planner shows the monthly saving needed at today's price, and how that changes if the price moves.",
          art.art_save(), ui.save_tool(),
          '''<h2>How the plan is calculated</h2>
<p><strong>Monthly saving = (target − gold already owned) × purity × today's price per gram ÷ months.</strong></p>
<p>The plan uses today's price only. Gold prices move every day, up and down, and Gold Tally International does not predict them. The what-if table shows the monthly figure if the price is 10% lower, or 10% or 20% higher, when you buy.</p>
<p>When you are ready to buy, compare dealer premiums over spot, keep invoices, and store gold securely. Revisit the plan every month or two with the current price.</p>''',
          [("Does the planner predict gold prices?", "No. It uses today's price and shows what-if figures for higher and lower prices. It never forecasts."),
           ("Should I buy all at once or monthly?", "That is a personal decision. Buying in regular amounts spreads your purchases across different prices. Gold Tally International does not give financial advice."),
           ("Does it include dealer premiums?", "No. It uses the spot-based price. Bars, coins and jewellery cost more than spot; add a margin to your goal if you plan to buy jewellery.")],
          [G("22k-vs-24k-gold", "22K vs 24K gold", "Which suits saving."), G("how-jewellery-prices-are-calculated", "How jewellery prices are calculated", "Why jewellery costs more than spot."),
           G("tola-to-grams", "Tola to grams", "Goals in tola.")])

# hub
page("/tools/", "Gold calculators and tools", "Eight free gold tools: live prices, value calculator, unit converter, jewellery price, zakat, karat converter, Dubai comparison and savings planner.",
     f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>Gold calculators</h1><p class="lede">Eight free tools that cover every common gold calculation. Each one shows its formula with your numbers, and the source and time of every price.</p></div>
<div class="art">{art.art_price()}</div></div></section>
<section class="band"><div class="wrap">{tool_grid(lambda x: x)}</div></section>''',
     schema=[{"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
         {"@type": "ListItem", "position": i + 1, "name": n, "url": DOMAIN + h} for i, (h, n, _, _) in enumerate(TOOLS)]}],
     crumbs=[(None, "Tools")], nav="tools", priority="0.9")
