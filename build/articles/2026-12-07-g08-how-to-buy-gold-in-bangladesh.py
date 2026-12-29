_bd_vori = 11.664
# Rate table reads the newest verified BAJUS change from src/static/data/bajus-history.json (A11 refresh, 11 Dec 2026).
import json as _bd_json, datetime as _bd_dt
_bd_all = _bd_json.load(open(_os.path.join(_os.path.dirname(__file__), "..", "src", "static", "data", "bajus-history.json"), encoding="utf-8"))["rows"]
_bd_last = _bd_all[-1]
# A33 (29 Dec): the lede states the rate in force, its effective time and the move from the previous change, from the last two rows.
_bd_pd = _bd_dt.date.fromisoformat(_bd_all[-2]["effective"])
_bd_diff = _bd_last["k22"] - _bd_all[-2]["k22"]
_bd_move = (f"down Tk {-_bd_diff:,}" if _bd_diff < 0 else f"up Tk {_bd_diff:,}" if _bd_diff > 0 else "unchanged") + f" per vori from the change of {_bd_pd.day} {_bd_pd.strftime('%B')}"
_bd_d = _bd_dt.date.fromisoformat(_bd_last["effective"])
_bd_date = f"{_bd_d.day} {_bd_d.strftime('%B %Y')}"
_bd_src = " and ".join(x["publisher"] for x in _bd_last["sources"])
_bd_bajus = [("22K", _bd_last["k22"]), ("21K", _bd_last["k21"]), ("18K", _bd_last["k18"]), ("Traditional", _bd_last["trad"])]
_bd_rows = [[k, f"Tk {p:,}", f"Tk {p / _bd_vori:,.0f}", f"Tk {p / 16:,.0f}"] for k, p in _bd_bajus]
_bd_w = [("1 ana", _bd_vori / 16), ("4 ana (quarter vori)", _bd_vori / 4), ("8 ana (half vori)", _bd_vori / 2), ("1 vori", _bd_vori), ("2 vori", _bd_vori * 2), ("5 vori", _bd_vori * 5)]
_bd_wrows = [[n, f"{w:.3f} g", money(melt(w, 22, "BDT"), "BDT", 0)] for n, w in _bd_w]

_bd_steps = [
    ("Check the BAJUS rate for the day", "BAJUS announces prices per vori for 22K, 21K, 18K and traditional gold, and changes them often. Check the latest announcement before you shop."),
    ("Decide the karat", "22K is the most common for jewellery; 21K and 18K cost less per vori because they contain less gold; traditional gold is priced lowest."),
    ("Ask for the weight in vori, ana and grams", "Ask the shop to weigh the piece in front of you and write the weight in grams as well as vori and ana."),
    ("Agree the making charge", "Making charges vary by design and are added on top of the gold price. Get the amount in writing before the piece is made or packed."),
    ("Confirm the price includes VAT", "Since June 2026 BAJUS prices for gold include VAT, and jewellers may not add VAT on gold separately."),
    ("Get a full receipt", "It should show the karat, the weight, the gold rate used, the making charge and the total. Keep it for resale or exchange."),
]

# A41 (22 Dec): 97 impressions at 9.1, 0 clicks; "gold vat in bangladesh" 10 at 9.5 (latest.json 21 Dec 22:37Z). Title names the
# rate per vori and VAT the searcher wants; the description opens with the dated BAJUS 22K rate from bajus-history.json.
_bd_dd = f"{_bd_d.day} {_bd_d.strftime('%b')} {_bd_d.year}"
guide("how-to-buy-gold-in-bangladesh", "How to Buy Gold in Bangladesh: 22K Rate per Vori and VAT", "Buying gold in Bangladesh",
      f"BAJUS 22K gold: Tk {_bd_last['k22']:,} a vori from {_bd_dd}, with the fixed VAT of Tk 2,500 a vori included. Steps, making charges and the receipt to ask for.",
      "tola", 8, live("BDT", "Bangladesh") + EX + f'''
<p><strong>To buy gold in Bangladesh, check the latest Bangladesh Jewellers Association (BAJUS) rate for your karat, ask the shop to weigh the piece in vori and grams, agree the making charge in writing, and get a receipt that shows the karat, weight, rate and total.</strong> Since June 2026, BAJUS rates for gold include VAT, which is now a fixed Tk 2,500 per vori instead of a percentage. Making charges still come on top.</p>
<p>The BAJUS rate in force since {(_bd_last["time"] + " on ") if _bd_last.get("time") else ""}{_bd_date} is <strong>Tk {_bd_last["k22"]:,} per vori for 22K</strong> (about Tk {_bd_last["k22"] / _bd_vori:,.0f} per gram), {_bd_move}, Tk {_bd_last["k21"]:,} for 21K, Tk {_bd_last["k18"]:,} for 18K and Tk {_bd_last["trad"]:,} for traditional gold, VAT included. A BAJUS rate stays in force until the association announces its next change.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _bd_steps)}</ol>

<h2>How BAJUS sets gold prices</h2>
<p>BAJUS publishes the selling price of gold per vori (also written bhori) for four grades: 22K, 21K, 18K and traditional gold. Jewellers across the country use these rates. Prices move often: by 21 July 2026, The Business Standard reported that BAJUS had revised gold prices 92 times that year. The table shows the newest change in our verified record, effective {_bd_date} as reported by {_bd_src}, including VAT, with the price per gram and per ana worked out from them. These rates apply in every shop until BAJUS announces its next change, which can come on any day. Every change since 20 June 2026 is listed in our <a href="/guides/bajus-gold-price-history/">BAJUS gold price history</a>.</p>
{tbl(["Grade", "Per vori, " + _bd_date, "Per gram (calculated)", "Per ana (calculated)"], _bd_rows, "BAJUS gold prices effective " + _bd_date + ", VAT included")}
<p>For the current figure in taka, see the <a href="/gold-price/bdt/">gold price in Bangladesh</a> page. City pages cover the <a href="/guides/gold-rate-in-dhaka-today/">gold price in Dhaka</a> the <a href="/guides/gold-rate-in-chattogram-today/">gold price in Chattogram</a> and the <a href="/guides/gold-rate-in-sylhet-today/">gold price in Sylhet</a>, including how shops there apply the BAJUS selling deductions. If you buy gold abroad and bring it home, check the <a href="/guides/bringing-gold-to-bangladesh/">gold allowance at Bangladesh airports</a> before you travel.</p>

<h2>Where to buy gold in Bangladesh</h2>
<p><strong>Gold in Bangladesh is sold by jewellers, and every shop starts from the same BAJUS rate for each karat, so the shop you choose changes the making charge, the testing and the buy back terms, not the gold rate.</strong> Well known jewellery markets in three cities:</p>
<ul>
<li><strong>Dhaka:</strong> Baitul Mukarram, at the national mosque complex in central Dhaka, and Tantibazar in Old Dhaka, the historic centre of gold making. See the <a href="/guides/gold-rate-in-dhaka-today/">gold price in Dhaka</a>.</li>
<li><strong>Chattogram:</strong> Biponi Bitan, Mimi Supermarket, Dewan Bazar and Hazari Lane (Hazari Goli), the markets Prothom Alo names. See the <a href="/guides/gold-rate-in-chattogram-today/">gold price in Chattogram</a>.</li>
<li><strong>Sylhet:</strong> the jewellers in and around Zindabazar. See the <a href="/guides/gold-rate-in-sylhet-today/">gold price in Sylhet</a>.</li>
</ul>
<p>Before you choose a shop, compare what differs between shops and check what should be the same:</p>
{tbl(["Item", "Same in every shop?", "What to ask"], [
    ["Gold rate per vori for the karat", "Yes, the BAJUS rate in force", "Which BAJUS announcement and date the shop is using"],
    ["VAT on gold", "Yes, Tk 2,500 per vori, already in the rate", "Confirm it is not added again on the bill"],
    ["Making charge", "No, it depends on the shop and the design", "The charge as a total in taka, in writing"],
    ["Purity check", "No", "Whether the shop can test the piece and show you the reading"],
    ["Buy back or exchange deduction", "No; Prothom Alo reported about 17% of the weight in September 2025, and more at some shops", "The deduction for cash and for exchange, before you buy"],
], "What is the same and what differs between gold shops in Bangladesh")}

<h2>How much VAT is on gold in Bangladesh?</h2>
<p><strong>VAT on gold in Bangladesh is a fixed Tk 2,500 per vori (about Tk {2500 / _bd_vori:,.0f} per gram), set by the Finance Act, 2026 in place of the old 5%, and it is already included in the BAJUS price.</strong> At the 22K rate effective {_bd_date} (Tk {_bd_last["k22"]:,} per vori), that is about {2500 / _bd_last["k22"] * 100:.1f}% of the price. Jewellers may not add VAT on gold to your bill a second time; making charges are separate.</p>
<p>Until June 2026, buyers paid 5% VAT on top of the BAJUS price. The budget for 2026 to 2027 replaced this with a fixed VAT per vori. From 18 June 2026, BAJUS began announcing gold prices with VAT already included, and UNB reported that jewellers may not collect VAT separately from customers on gold. Making charges still vary by design. The revised Finance Bill, passed by parliament at the end of June 2026, set these fixed amounts:</p>
{tbl(["Tax", "Rate in the Finance Act, 2026", "What it means for a buyer or seller"], [
    ["VAT on gold and gold jewellery", "Tk 2,500 per vori (bhori), replacing 5%", "Already inside the BAJUS price; not added again on the bill"],
    ["VAT on silver and silver jewellery", "Tk 100 per vori, replacing 5%", "Ask whether the silver price you are quoted includes it"],
    ["VAT on platinum", "Tk 2,500 per vori", "Same fixed amount as gold"],
    ["Withholding tax on purchases", "0.5% on purchases of gold, silver, their jewellery, precious stones and platinum", "Ask the jeweller whether it applies to your bill"],
    ["Capital gains tax", "Gold and jewellery not held as business stock are now capital assets; The Daily Star reported a 5% rate in the final bill, down from a proposed 15%", "A gain when you sell may be taxable; keep the purchase receipt as proof of cost"],
], "Taxes on gold in Bangladesh under the Finance Act, 2026")}
<p>Sources: The Daily Star (30 June 2026) and PwC Bangladesh's summary of the Finance Act, 2026 for the fixed VAT, withholding and capital asset rules; UNB (18 June 2026) for the first VAT inclusive BAJUS price. Tax rules can change with each budget, so confirm the current treatment with the National Board of Revenue or a tax adviser.</p>

<h2>Vori, ana and grams</h2>
<p>One vori is 11.664 g and is divided into 16 ana. The table converts common weights and shows the value of 22K gold at our example price. It shows the method only; Bangladeshi retail prices follow the BAJUS rate, not this example.</p>
{tbl(["Weight", "Grams", "22K gold value (example)"], _bd_wrows, "Vori and ana in grams with example 22K values")}
<p>For smaller weights, our <a href="/guides/vori-to-gram/">vori to gram guide</a> also converts ana and rati. The <a href="/tools/gold-unit-converter/">unit converter</a> converts vori, tola, grams and ounces. To keep a record of what you own by weight and karat, use <a href="/my-gold/">My Gold Vault</a>.</p>

<h2>Making charges</h2>
<p>BAJUS announcements state that making charges apply depending on design, so they differ from shop to shop and piece to piece. Ask for the making charge as a total amount, and compare it across shops as a share of the gold price. Our guide to <a href="/guides/gold-making-charges-explained/">making charges explained</a> shows how to compare quotes, and the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> builds a full price from weight, rate and making charge.</p>

<h2>Traditional gold</h2>
<p>Traditional (sanaton) gold is the lowest priced grade in the BAJUS list, below 18K, which reflects a lower gold content. Ask the shop what purity it assigns to a traditional piece and write it on the receipt, because it affects what you will be offered when you sell or exchange.</p>

<h2>Checking purity</h2>
<p>Ask whether the shop can test the piece with an electronic or XRF tester and show you the reading. A stamp on the piece is useful, but a written karat on the receipt gives you something to rely on later. Our guide on <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> explains what each test can and cannot show.</p>

<h2>Selling or exchanging later</h2>
<p>Shops usually deduct an amount when they buy back or exchange gold, and the deduction can differ between cash and exchange. Keep your receipt and ask for both figures. Our guide to <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">getting the best price for gold jewellery</a> shows how to compare offers against melt value.</p>''',
      faqs=[("How much VAT is on gold in Bangladesh?", f"A fixed Tk 2,500 per vori of gold (about Tk {2500 / _bd_vori:,.0f} per gram) under the Finance Act, 2026, replacing the old 5% VAT. It is already included in the BAJUS price, so jewellers may not add it again. Silver carries a fixed Tk 100 per vori."),
            ("Where can I buy gold in Bangladesh?", "From jewellers. Every shop sells at the same BAJUS rate for each karat, with VAT included, so compare shops on the making charge, purity testing and the buy back deduction. The main markets are Baitul Mukarram and Tantibazar in Dhaka, Hazari Lane and Biponi Bitan in Chattogram, and Zindabazar in Sylhet."),
            ("Who sets the gold price in Bangladesh?", "The Bangladesh Jewellers Association (BAJUS) announces gold prices per vori for 22K, 21K, 18K and traditional gold, and revises them often."),
            ("Is VAT included in the BAJUS gold price?", "Yes. Since 18 June 2026, BAJUS prices for gold include VAT, which is a fixed Tk 2,500 per vori. Jewellers may not add VAT on gold separately. Making charges are extra."),
            ("How many grams is 1 vori of gold?", "One vori (bhori) is 11.664 g, and it is divided into 16 ana."),
            ("Do I pay tax when I sell gold in Bangladesh?", "Possibly. The Finance Act, 2026 added gold and jewellery not held as business stock to the definition of a capital asset, and The Daily Star reported that the final bill set capital gains tax on them at 5%. Keep your purchase receipt to show what you paid, and confirm with the National Board of Revenue or a tax adviser."),
            ("What is traditional gold in Bangladesh?", "Traditional gold is a lower purity grade that BAJUS prices below 18K. Ask the shop what purity it assigns and write it on your receipt.")],
      tools=[("/gold-price/bdt/", "Gold price in Bangladesh"), ("/my-gold/", "My Gold Vault"), ("/tools/gold-unit-converter/", "Unit Converter")],
      keyfigs=[("1 vori", "11.664 g"), ("VAT on gold", "Tk 2,500 per vori"), ("1 ana", "0.729 g")],
      howto=_bd_steps, date="2026-12-07", updated="2026-12-29", cat="howto",
      corrections=[("2026-12-14", "The VAT section said silver kept a percentage VAT. The Finance Act, 2026 set a fixed VAT of Tk 100 per vori on silver; the section now says so and adds the withholding and capital gains rules.")],
      sources=[("The Daily Star: Govt fixes flat VAT on gold, diamonds, silver (30 June 2026)", "https://www.thedailystar.net/business/news/govt-fixes-flat-vat-gold-diamonds-silver-4212521"),
               ("PwC Bangladesh: Finance Act, 2026, key amendments (fixed VAT per bhori, 0.5% withholding tax, capital asset definition)", "https://www.pwc.com/bd/en/assets/pdfs/budget/finance-act-2026-key-amendments.pdf"),
               ("Prothom Alo: Gold price nearing Tk 300,000 per bhori (30 January 2026; Chattogram jewellery markets)", "https://en.prothomalo.com/business/local/i1glxekwmb"),
               ("Prothom Alo: Gold price is nearly Tk 200,000 per bhori, will you buy or sell? (11 September 2025; buy back deductions)", "https://en.prothomalo.com/business/local/rhldeesezo"),
               ("UNB: Gold ornament prices fall as BAJUS adopts new VAT inclusive pricing system (18 June 2026)", "https://unb.com.bd/category/Business/gold-ornament-prices-fall-as-bajus-adopts-new-vat-inclusive-pricing-system/188524")])
