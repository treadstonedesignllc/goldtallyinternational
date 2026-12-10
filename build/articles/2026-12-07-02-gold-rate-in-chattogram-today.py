_ct_vori = 11.664
_ct_rates = [("22K", 204703), ("21K", 195489), ("18K", 167903), ("Traditional", 136877)]
_ct_rows = [[k, f"Tk {p:,}", f"Tk {p / _ct_vori:,.0f}", f"Tk {p / _ct_vori * 10:,.0f}"] for k, p in _ct_rates]
_ct_w = [("2 ana", 2), ("4 ana", 4), ("8 ana", 8), ("1 vori", 16), ("3 vori", 48), ("5 vori", 80)]
_ct_wrows = [[n, f"{a * _ct_vori / 16:.3f} g", f"Tk {204703 * a / 16:,.0f}", f"Tk {167903 * a / 16:,.0f}"] for n, a in _ct_w]

guide("gold-rate-in-chattogram-today", "Gold price in Chittagong today: rates per vori and gram", "Gold price in Chattogram",
      "Gold price in Chittagong (Chattogram) today: BAJUS rates per vori and gram, what common weights cost, the city's gold markets, VAT and selling tips.",
      "tola", 8, live("BDT", "Chattogram") + featured("gold-rate-in-chattogram-today") + f'''
<p><strong>The gold price in Chittagong (Chattogram) is the national rate announced by the Bangladesh Jewellers Association (BAJUS), the same rate used in Dhaka. On 4 December 2026, 22K gold was Tk 204,703 per vori (about Tk 17,550 per gram) and 21K was Tk 195,489 per vori, with VAT included.</strong> Making charges are added by each shop and are where Chattogram jewellers differ. BAJUS revises its rates often, so check the newest announcement on the day you buy.</p>

<h2>BAJUS gold rates used in Chattogram</h2>
<p>BAJUS rates take effect nationwide, so a shop in Hazari Goli and a shop in Dhaka start from the same figure. The rates below took effect on 4 December 2026, as reported by bdnews24.com. Per gram and per 10 g figures are calculated from the per vori rate, with 1 vori = 11.664 g.</p>
{tbl(["Grade", "Per vori, 4 Dec 2026", "Per gram (calculated)", "Per 10 g (calculated)"], _ct_rows, "BAJUS gold rates effective 4 December 2026, VAT included")}
<p>This is a dated record, not today's rate. For a live value based on the world price in taka, see the card above or the <a href="/gold-price/bdt/">gold price in Bangladesh</a> page.</p>

<h2>What common weights cost</h2>
<p>Jewellery in Chattogram is sold in vori and ana, and 16 ana make one vori. The table shows the gold value of common weights at the 4 December 2026 rates for 22K and 18K, before making charges. It shows the method; use the newest BAJUS rate for a real quote.</p>
{tbl(["Weight", "Grams", "22K gold value, 4 Dec 2026", "18K gold value, 4 Dec 2026"], _ct_wrows, "Gold value of common weights at the 4 December 2026 BAJUS rates")}
<p>Prothom Alo reported in January 2026 that a jeweller in the CEPZ area of Chattogram saw wedding orders fall from about five vori of jewellery to two or three as prices rose. The <a href="/tools/gold-unit-converter/">unit converter</a> turns any vori and ana weight into grams.</p>

<h2>Where Chattogram buys gold</h2>
<p>Prothom Alo named Biponi Bitan, Mimi Supermarket, Dewan Bazar and Hazari Lane among the city's jewellery markets in a January 2026 report. Hazari Goli (Hazari Lane) also features in the trade's own events: when BAJUS marked its anniversary in Chattogram in July 2023, the procession passed through Hazari Goli on its way to the association's office in the Court Hill area. BAJUS has a Chattogram divisional committee, and nationally the association reported 40,000 jewellers across 62 organisational districts in 2023.</p>
<p>The shops in these markets apply the same BAJUS rate, so compare three things when you shop around:</p>
<ul>
<li><strong>The making charge,</strong> as a total amount for the piece.</li>
<li><strong>The stated karat,</strong> written on the receipt.</li>
<li><strong>The buy back terms,</strong> including the deduction for cash and for exchange.</li>
</ul>

<h2>VAT and making charges</h2>
<p>Since 18 June 2026 BAJUS rates include VAT, which the 2026 budget set as a fixed Tk 2,500 per vori on gold. Jewellers may not add VAT on gold separately. Before that change, Prothom Alo reported in January 2026 that VAT and making charges together added about 11% to the price of a vori of jewellery. Making charges remain on top of the rate and depend on design. Our guide to <a href="/guides/gold-making-charges-explained/">making charges</a> shows how to turn a quote into a figure you can compare, and the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> builds the full bill.</p>

<h2>Gold brought in through Chattogram airport</h2>
<p>The Daily Star reported in 2022 that travellers legally brought about five tonnes of gold a month into Bangladesh on their person through the airports in Dhaka and Chattogram, with more brought in under baggage rules. Duty free allowances, declaration rules and the duty on gold bars are set by the National Board of Revenue and change with budgets, so check the current baggage rules before you travel. Our guide to the <a href="/guides/bringing-gold-to-bangladesh/">gold allowance at Bangladesh airports</a> sets out the 2025 rules and how to declare. If you are comparing a purchase in the Gulf with Chattogram prices, our guide <a href="/guides/is-gold-cheaper-in-dubai/">Is gold cheaper in Dubai?</a> explains what to include.</p>

<h2>Selling gold in Chattogram</h2>
<p>A jeweller buying your gold starts from the BAJUS rate for its karat, then makes a deduction. Prothom Alo reported in September 2025 that jewellers deduct around 17% of the weight when working out resale value. Deductions differ by shop, and an exchange for new jewellery is often treated differently from a cash sale. Bring the original receipt, ask for the deduction in writing, and compare at least two shops. Our guide to <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">getting the best price for gold jewellery</a> explains how to check an offer against the gold value.</p>

<h2>Checks before you pay</h2>
<ol>
<li>Confirm which BAJUS announcement the shop is using and its date.</li>
<li>Watch the piece being weighed and get the weight in grams and in vori and ana.</li>
<li>Ask for an electronic or XRF purity test and the karat on the receipt.</li>
<li>Agree the making charge as an amount before the piece is packed.</li>
<li>Keep the receipt with the karat, weight, rate, making charge and total.</li>
</ol>
<p>Our guide on <a href="/guides/how-to-buy-gold-in-bangladesh/">how to buy gold in Bangladesh</a> covers these steps in more detail, and the <a href="/guides/gold-rate-in-dhaka-today/">gold price in Dhaka</a> page lists the recent run of BAJUS changes.</p>''',
      faqs=[("Is the gold price in Chittagong the same as in Dhaka?", "Yes. BAJUS rates take effect nationwide, so Chattogram and Dhaka shops start from the same rate per vori. Making charges and buy back deductions differ by shop."),
            ("What was the 22K gold price in Chattogram on 4 December 2026?", "Tk 204,703 per vori, or about Tk 17,550 per gram, VAT included, under the BAJUS rates that took effect that day."),
            ("Where are the gold shops in Chattogram?", "Prothom Alo names Biponi Bitan, Mimi Supermarket, Dewan Bazar and Hazari Lane (Hazari Goli) among the city's jewellery markets."),
            ("How much do Chattogram jewellers deduct when buying back gold?", "It varies by shop. Prothom Alo reported in September 2025 that jewellers deduct around 17% of the weight when setting resale value. Ask for the figure in writing.")],
      tools=[("/gold-price/bdt/", "Gold price in Bangladesh"), ("/tools/gold-unit-converter/", "Unit Converter"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator")],
      keyfigs=[("22K, 4 Dec 2026", "Tk 204,703 per vori"), ("1 ana", "0.729 g"), ("VAT on gold", "Tk 2,500 per vori, included")],
      date="2026-12-07")
