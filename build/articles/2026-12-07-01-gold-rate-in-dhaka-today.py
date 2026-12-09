_dk_vori = 11.664
_dk_now = [("22K", 204703, 202604), ("21K", 195489, 193506), ("18K", 167903, 166212), ("Traditional", 136877, 135477)]
_dk_rows = [[k, f"Tk {p:,}", f"Tk {p - q:+,}", f"Tk {p / _dk_vori:,.0f}", f"Tk {p / 16:,.0f}"] for k, p, q in _dk_now]
_dk_hist = [["2 December 2026, morning", "Tk 199,454", "Cut"], ["2 December 2026, evening", "Tk 202,604", "Raised"], ["4 December 2026", "Tk 204,703", "Raised"]]
_dk_22 = 204703
_dk_bill = []
for _n, _v in (("4 ana (quarter vori)", 0.25), ("8 ana (half vori)", 0.5), ("1 vori", 1), ("2 vori", 2)):
    _gold = _dk_22 * _v
    _mk = _gold * 0.06
    _dk_bill.append([_n, f"{_v * _dk_vori:.3f} g", f"Tk {_gold:,.0f}", f"Tk {_mk:,.0f}", f"Tk {_gold + _mk:,.0f}"])

guide("gold-rate-in-dhaka-today", "Gold price in Dhaka today: BAJUS rates per vori and gram", "Gold price in Dhaka",
      "Gold price in Dhaka today: the latest BAJUS rates per vori and gram for 22K, 21K, 18K and traditional gold, VAT, making charges and where Dhaka buys gold.",
      "tola", 8, live("BDT", "Dhaka") + featured("gold-rate-in-dhaka-today") + f'''
<p><strong>The gold price in Dhaka is the rate set by the Bangladesh Jewellers Association (BAJUS), which applies across the country. On 4 December 2026 BAJUS set 22K gold at Tk 204,703 per vori (bhori), which is about Tk 17,550 per gram, with VAT included and making charges extra.</strong> BAJUS changes its rates often, sometimes twice in one day, so check the latest announcement before you buy. For a live figure based on the world price in taka, use the card above or our <a href="/gold-price/bdt/">gold price in Bangladesh today</a> page.</p>

<h2>Latest BAJUS gold rates</h2>
<p>bdnews24.com reported that the revised rates below took effect nationwide on the morning of Friday 4 December 2026. BAJUS said the change followed a rise in the price of local pure gold, which traders call tejabi gold. The per gram and per ana figures are worked out from the per vori rate, using 1 vori = 11.664 g = 16 ana.</p>
{tbl(["Grade", "Per vori, 4 Dec 2026", "Change (calculated)", "Per gram (calculated)", "Per ana (calculated)"], _dk_rows, "BAJUS gold rates effective 4 December 2026, VAT included")}
<p>These are a dated record. Dhaka shops follow the newest BAJUS announcement, which may differ from the figures here. Silver was unchanged in the same announcement at Tk 3,208 per vori for the grade bdnews24 reported.</p>

<h2>How often the Dhaka rate changes</h2>
<p>BAJUS reviews its rates against the local pure gold price and the world market, and it moves quickly. United News of Bangladesh reported that by 19 September 2026 BAJUS had adjusted gold prices 116 times in the year: 58 rises, 57 cuts and one VAT adjustment. In early December 2026 the 22K rate changed three times in three days.</p>
{tbl(["Rate in force", "22K per vori", "Direction"], _dk_hist, "BAJUS 22K gold rate changes, 2 to 4 December 2026")}
<p>For context, bdnews24.com reported that 22K reached a record Tk 286,001 per vori on 29 January 2026 and fell below Tk 200,000 on 22 November 2026. Past rates say nothing about where the price will go next. Every BAJUS change since November 2026 is listed, with sources, in our <a href="/guides/bajus-gold-price-history/">BAJUS gold price history</a>.</p>

<h2>VAT is inside the rate</h2>
<p>Since 18 June 2026 BAJUS has announced gold prices with VAT already included. The 2026 budget replaced the old 5% VAT on gold with a fixed VAT of Tk 2,500 per vori, and UNB reported BAJUS's statement that jewellers cannot collect VAT separately from customers. If a Dhaka shop adds a VAT line on top of the gold price, ask why. Budgets can change this, so confirm the current rule with the National Board of Revenue. Our guide on <a href="/guides/how-to-buy-gold-in-bangladesh/">how to buy gold in Bangladesh</a> explains the change in more detail.</p>

<h2>Making charges in Dhaka</h2>
<p>BAJUS announcements say making charges (often called mojuri or wages) are added depending on the design. At the end of 2025, The Business Standard reported a minimum making charge of 6% set by the association. Ask each shop for its making charge as a total in taka, and check whether the 6% minimum still applies. The table below shows the method using the 4 December 2026 rate for 22K and an example making charge of 6%.</p>
{tbl(["Weight", "Grams", "Gold at Tk 204,703 per vori", "Making at 6% (example)", "Total"], _dk_bill, "Example 22K jewellery bills in Dhaka at the 4 December 2026 BAJUS rate")}
<p>A detailed or handmade piece will usually carry a higher making charge than a plain chain. Our guide to <a href="/guides/gold-making-charges-explained/">making charges</a> shows how to compare quotes, and the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> builds a bill from weight, rate and making charge.</p>

<h2>Where Dhaka buys gold</h2>
<ul>
<li><strong>Baitul Mukarram.</strong> The market at the national mosque complex in central Dhaka. Prothom Alo reported 120 jewellery establishments there in January 2026.</li>
<li><strong>Tantibazar, Old Dhaka.</strong> The historic centre of gold making in the city. The Business Standard reported in April 2026 that Tantibazar has more than 2,500 gold shops, most staffed by sellers rather than craftsmen. It also reported, citing BAJUS, that Dhaka once had about 15,000 gold artisans and now has 4,000 to 5,000.</li>
<li><strong>Elsewhere in the city.</strong> Wherever you buy in Dhaka, ask which BAJUS announcement the shop is using, because the rate can change during the day. Then compare making charges and buy back terms, which are where shops differ.</li>
</ul>

<h2>Checking weight and purity</h2>
<p>Ask the shop to weigh the piece in front of you and to write the weight in grams as well as vori and ana. Ask for the karat on the receipt, and ask whether the shop can test the piece with an electronic or XRF tester. A written karat matters most for traditional gold, which BAJUS prices below 18K. Our guide on <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> explains what each test shows, and the <a href="/tools/gold-unit-converter/">unit converter</a> turns vori and ana into grams.</p>

<h2>Selling or exchanging gold in Dhaka</h2>
<p>When you sell, Dhaka jewellers price your piece from the BAJUS rate and then make a deduction. Prothom Alo reported in September 2025 that jewellers deduct around 17% of the weight when working out resale value. Deductions vary by shop and between cash sales and exchanges, so ask for both figures and bring your original receipt. Our guide to <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">getting the best price for gold jewellery</a> shows how to compare offers. You can keep a record of what you own by weight and karat in <a href="/my-gold/">My Gold Vault</a>.</p>

<h2>What your Dhaka receipt should show</h2>
<ul>
<li>The shop's name, address and VAT registration.</li>
<li>The karat or grade of each piece.</li>
<li>The weight in grams and in vori and ana.</li>
<li>The BAJUS rate used and the date.</li>
<li>The making charge as an amount, and the total paid.</li>
</ul>
<p>For buyers in Bangladesh's second city, our page on the <a href="/guides/gold-rate-in-chattogram-today/">gold price in Chattogram</a> covers the local markets there.</p>''',
      faqs=[("What is the gold price in Dhaka today?", "Dhaka uses the national rate set by BAJUS. On 4 December 2026, 22K gold was Tk 204,703 per vori, about Tk 17,550 per gram, VAT included. Check the latest BAJUS announcement, as rates change often."),
            ("Is the gold price the same in Dhaka and the rest of Bangladesh?", "Yes. BAJUS rates take effect nationwide, so shops in Dhaka, Chattogram and other cities start from the same rate. Making charges and buy back deductions differ by shop."),
            ("Do Dhaka jewellers add VAT to the gold price?", "No. Since 18 June 2026 BAJUS rates include VAT, which is a fixed Tk 2,500 per vori on gold, and jewellers may not collect VAT separately. Making charges are extra."),
            ("How much is 1 vori of gold in grams?", "One vori (bhori) is 11.664 g, divided into 16 ana. One ana is about 0.729 g."),
            ("Where is the main gold market in Dhaka?", "Baitul Mukarram in central Dhaka has about 120 jewellery establishments, and Tantibazar in Old Dhaka is the historic centre of gold making.")],
      tools=[("/gold-price/bdt/", "Gold price in Bangladesh"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/my-gold/", "My Gold Vault")],
      keyfigs=[("22K, 4 Dec 2026", "Tk 204,703 per vori"), ("1 vori", "11.664 g"), ("VAT on gold", "Included in rate")],
      date="2026-12-07")
