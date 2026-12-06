"""Tool pages and the tools hub."""
from registry import page, DOMAIN, TOOLS, tool_grid, BRAND
import art, ui
from figs import g, money, melt, SPOT


def faq_block(faqs):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"


def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def app_ld(name, path, desc):
    return {"@context": "https://schema.org", "@type": "WebApplication", "name": f"{name} | {BRAND}", "url": DOMAIN + path,
            "description": desc, "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "browserRequirements": "Requires JavaScript",
            "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "publisher": {"@type": "Organization", "name": BRAND, "url": DOMAIN + "/"}}


def tool_page(path, name, title, desc, h1, lede, artsvg, tool_html, how, faqs, guides, priority="0.9"):
    rel_guides = "".join(f'<a class="card pagecard" href="{h}" style="text-decoration:none"><h3>{t}</h3><p>{d}</p></a>' for h, t, d in guides)
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>{h1}</h1><p class="lede">{lede}</p></div><div class="art">{artsvg}</div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap">{tool_html}</div></section>
<section class="band band-cream2"><div class="wrap two"><div class="prose">{how}</div>
<div><h2 style="margin-bottom:12px">Questions</h2>{faq_block(faqs)}</div></div></section>
<section class="band"><div class="wrap"><div class="sec-head"><div><h2>Related guides</h2></div></div><div class="related">{rel_guides}</div>
<div class="sec-head mt2"><div><h2>More gold tools</h2></div></div>{tool_grid(lambda x: x, exclude=path)}</div></section>'''
    page(path, title, desc, body, schema=[app_ld(name, path, desc), faq_ld(faqs)], crumbs=[("/tools/", "Tools"), (None, name)], nav="tools", priority=priority)


G = lambda slug, t, d: (f"/guides/{slug}/", t, d)

tool_page("/tools/gold-value-calculator/", "Gold Value Calculator", "Gold value calculator: what your gold is worth today",
          "Enter weight and karat to see the melt value of your gold in 36 currencies, with the formula shown and a guide to what buyers pay.",
          "Gold value calculator", "Enter the weight and karat to see the melt value of your gold, the pure gold inside it, and what a buyer's percentage offer is really worth.",
          art.art_value(), ui.value_tool("v", heading=False),
          f'''<h2>How the value is calculated</h2>
<p><strong>Melt value = weight in grams × purity × spot price per gram of pure gold.</strong></p>
<p>Purity comes from the karat: 24K is calculated as pure gold, 22K as 91.67%, 21K as 87.5%, 18K as 75%, 14K as 58.5%, 10K as 41.7% and 9K as 37.5%. Weights in tola, troy ounces, pennyweight or kilos are converted to grams first.</p>
<p>Example: 10 g of 14K gold at an example spot price of {money(SPOT)} per ounce: 10 × 0.585 × {money(g())} = {money(melt(10, 14))}.</p>
<h2>Melt value is not the offer</h2>
<p>Melt value is the value of the metal at the international price. Buyers deduct refining costs and their margin, so offers are lower. Move the slider to the percentage a buyer quotes and the calculator shows what you would receive.</p>''',
          [("What is melt value?", "The value of the pure gold in an item at the current spot price, before any buyer's deductions."),
           ("Why does the calculator use grams?", "The spot price is set per troy ounce, and dividing by 31.1034768 gives the price per gram. Grams are the most precise unit for jewellery, and every other unit converts from them."),
           ("How accurate is the result?", "As accurate as the weight and karat you enter and the price feed. Results are calculated before rounding. A buyer's own test may find a slightly different purity."),
           ("Does it include stones?", "No. Weigh gold without stones where you can. Stones are valued separately, if at all.")],
          [G("how-much-is-a-14k-gold-chain-worth", "How much is a 14K chain worth?", "Melt value, deductions and how to get a better offer."),
           G("how-to-sell-gold-safely", "How to sell gold safely", "Eight steps to a fair price."), G("gold-hallmarks-explained", "Gold hallmarks explained", "Read the stamp before you weigh.")], "1.0")

tool_page("/tools/gold-unit-converter/", "Unit Converter", "Gold unit converter: grams, troy ounces, tola, pennyweight, tael",
          "Convert gold weights between grams, troy ounces, tola, pennyweight, kilograms and tael, and see the value at any karat.",
          "Gold unit converter", "Grams, troy ounces, tola, pennyweight, kilograms and tael, converted at once, with the value at the karat you choose.",
          art.art_convert(), ui.convert_tool(),
          '''<h2>The conversion factors</h2>
<div class="tbl-wrap"><table class="tbl"><thead><tr><th scope="col">Unit</th><th scope="col">Grams</th></tr></thead><tbody>
<tr><th scope="row">Troy ounce</th><td>31.1034768</td></tr><tr><th scope="row">Tola</th><td>11.6638</td></tr><tr><th scope="row">Pennyweight (dwt)</th><td>1.55517384</td></tr>
<tr><th scope="row">Kilogram</th><td>1,000</td></tr><tr><th scope="row">Tael, Hong Kong</th><td>37.429</td></tr><tr><th scope="row">Tael, mainland China</th><td>50</td></tr><tr><th scope="row">Avoirdupois ounce</th><td>28.3495</td></tr></tbody></table></div>
<p>Every conversion goes through grams: <strong>amount × grams per unit = grams</strong>, then <strong>grams ÷ grams per target unit</strong>.</p>
<p>Gold is priced in troy ounces. A troy ounce is about 10% heavier than the ounce used for food and parcels, so never weigh gold on a scale set to ordinary ounces and compare it with a price per troy ounce.</p>''',
          [("How many grams are in a troy ounce?", "31.1034768 grams."), ("How many grams is 1 tola?", "11.6638 grams."),
           ("What is a pennyweight?", "One twentieth of a troy ounce, 1.555 grams. It is still used by some buyers in the United States."),
           ("Which tael does Gold Tally International use?", "Both common ones: the Hong Kong tael of 37.429 g, used in Hong Kong gold trading, and the 50 g tael used in mainland China.")],
          [G("tola-to-grams", "Tola to grams", "The full tola table, plus masha and ratti."), G("how-to-sell-gold-safely", "How to sell gold safely", "Why pennyweight quotes can mislead."),
           G("22k-vs-24k-gold", "22K vs 24K gold", "Purity, price and which to buy.")])

tool_page("/tools/jewellery-price-calculator/", "Jewellery Price Calculator", "Jewellery price calculator: gold value, making charge and tax",
          "Work out the real price of gold jewellery: gold value plus making charge (percentage or per gram), stones and local tax, in any currency.",
          "Jewellery price calculator", "Gold value, making charge, stones and tax, added up the way a shop does it. Use the spot-based rate or type the rate on your jeweller's board.",
          art.art_jewel(), ui.jewel_tool(),
          f'''<h2>The formula</h2>
<p><strong>Total = gold value + making charge + stones and other charges + tax.</strong></p>
<ul><li>Gold value = weight × rate per gram for the karat.</li><li>Making charge = a percentage of gold value, or an amount per gram.</li><li>Tax = rate × (gold value + making charge + other charges).</li></ul>
<p>The spot-based rate is the international price for that karat with nothing added. Shop rates are usually a little higher. For an exact bill, switch to "My jeweller's" and type the rate the shop shows.</p>
<p>The result also shows the effective price per gram and how far the bill sits above the gold value. That second figure is the part you do not get back when you sell.</p>''',
          [("What is a making charge?", "The cost of design, labour and the shop's margin, charged as a percentage of the gold value, an amount per gram or a fixed price."),
           ("Which tax rate should I use?", "The rate charged where you buy. The presets cover common rates, and you can type any other. Rates change, so confirm with the shop."),
           ("Is wastage included?", "Add any wastage or value addition charge to the making charge percentage. Both are charges on top of the gold value."),
           ("Why is my shop's rate different from the spot-based rate?", "Shops add a margin and may round rates. Type the shop's rate to match its bill exactly.")],
          [G("how-jewellery-prices-are-calculated", "How jewellery prices are calculated", "Every line on the bill, explained."), G("is-gold-cheaper-in-dubai", "Is gold cheaper in Dubai?", "Where the saving comes from."),
           G("22k-vs-24k-gold", "22K vs 24K gold", "Which karat suits jewellery.")])

tool_page("/tools/zakat-on-gold-calculator/", "Zakat on Gold", "Zakat on gold calculator: gold and silver nisab, 2.5%",
          "Calculate zakat on gold by karat, using the 85 g gold nisab or 595 g silver nisab and the 2.5% rate, with every step of the working shown.",
          "Zakat on gold calculator", "Enter your gold by karat. The calculator finds the pure gold, compares it with the nisab you follow and shows the 2.5% due, step by step.",
          art.art_zakat(), ui.zakat_tool(),
          '''<h2>How it works</h2>
<ol class="steps-list"><li>Each weight is multiplied by its purity to find the pure gold.</li><li>Pure gold is valued at today's price per gram of 24K gold.</li>
<li>Cash and other assets you enter are added.</li><li>The total is compared with the nisab: 85 g of gold or 595 g of silver at today's price.</li>
<li>If the total is at or above the nisab, zakat is 2.5% of the whole total.</li></ol>
<p>Zakat is due on wealth held at or above the nisab for a full lunar year. Scholars differ on jewellery worn regularly and on which nisab to use. Our guide <a href="/guides/zakat-on-gold-explained/">zakat on gold explained</a> sets out the main views.</p>
<p class="callout">This calculator does the arithmetic. It is not a religious ruling. Please confirm what applies to you with a trusted scholar.</p>''',
          [("What is the nisab for gold?", "85 grams of pure gold. The calculator shows its value in your currency today."),
           ("What is the nisab for silver?", "595 grams of pure silver. Because silver costs far less than gold, the silver nisab is a lower amount of money."),
           ("Is zakat paid on the whole amount or only the part above the nisab?", "On the whole zakatable amount, once it reaches the nisab."),
           ("Does Gold Tally International decide whether my jewellery is zakatable?", "No. Schools of thought differ. Enter the gold that is zakatable according to the guidance you follow.")],
          [G("zakat-on-gold-explained", "Zakat on gold explained", "Nisab, hawl, jewellery and a worked example."), G("tola-to-grams", "Tola to grams", "For weights recorded in tola."),
           G("gold-hallmarks-explained", "Gold hallmarks explained", "Find the karat of each piece.")])

tool_page("/tools/karat-purity-converter/", "Karat and Purity", "Karat to purity converter: karat, percentage, hallmark and value",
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
