_ct_vori = 11.664
# Rates come from src/static/data/bajus-history.json (newest verified BAJUS change, with its report URL), A11 refresh 11 Dec 2026.
import json as _ct_json, datetime as _ct_dt
_ct_all = _ct_json.load(open(_os.path.join(_os.path.dirname(__file__), "..", "src", "static", "data", "bajus-history.json"), encoding="utf-8"))["rows"]
_ct_last = _ct_all[-1]
_ct_prev = _ct_all[-2]
_ct_pd = _ct_dt.date.fromisoformat(_ct_prev["effective"])
_ct_diff = _ct_last["k22"] - _ct_prev["k22"]
_ct_move = (f"down Tk {-_ct_diff:,}" if _ct_diff < 0 else f"up Tk {_ct_diff:,}" if _ct_diff > 0 else "unchanged") + f" per vori from the change of {_ct_pd.day} {_ct_pd.strftime('%B')}"
_ct_at = (f"{_ct_last['time']} on " if _ct_last.get("time") else "") + "%s"
_ct_d = _ct_dt.date.fromisoformat(_ct_last["effective"])
_ct_date = f"{_ct_d.day} {_ct_d.strftime('%B %Y')}"
_ct_short = f"{_ct_d.day} {_ct_d.strftime('%b %Y')}"
_ct_src = " and ".join(x["publisher"] for x in _ct_last["sources"])
_ct_rates = [("22K", _ct_last["k22"]), ("21K", _ct_last["k21"]), ("18K", _ct_last["k18"]), ("Traditional", _ct_last["trad"])]
_ct_rows = [[k, f"Tk {p:,}", f"Tk {p / _ct_vori:,.0f}", f"Tk {p / _ct_vori * 10:,.0f}"] for k, p in _ct_rates]
_ct_w = [("2 ana", 2), ("4 ana", 4), ("8 ana", 8), ("1 vori", 16), ("3 vori", 48), ("5 vori", 80)]
_ct_wrows = [[n, f"{a * _ct_vori / 16:.3f} g", f"Tk {_ct_last['k22'] * a / 16:,.0f}", f"Tk {_ct_last['k18'] * a / 16:,.0f}"] for n, a in _ct_w]

guide("gold-rate-in-chattogram-today", "Gold price in Chittagong today: rates per vori and gram", "Gold price in Chattogram",
      "Gold price in Chittagong (Chattogram) today: BAJUS rates per vori and gram, what common weights cost, the city's gold markets, VAT and selling tips.",
      "tola", 8, live("BDT", "Chattogram") + featured("gold-rate-in-chattogram-today") + f'''
<p><strong>The gold price in Chittagong (Chattogram) is the national rate announced by the Bangladesh Jewellers Association (BAJUS), the same rate used in Dhaka. The rate in force since {_ct_at % _ct_date} is Tk {_ct_last['k22']:,} per vori for 22K gold (about Tk {_ct_last['k22'] / _ct_vori:,.0f} per gram), {_ct_move}, and Tk {_ct_last['k21']:,} per vori for 21K, with VAT included.</strong> Making charges are added by each shop and are where Chattogram jewellers differ. A BAJUS rate stays in force until the association announces the next change, and it changes often, so check the date of the newest announcement on the day you buy.</p>

<h2>BAJUS gold rates used in Chattogram</h2>
<p>BAJUS rates take effect nationwide, so a shop in Hazari Goli and a shop in Dhaka start from the same figure. The rates below took effect on {_ct_date}, as reported by {_ct_src}. Every change since November 2026 is listed in our <a href="/guides/bajus-gold-price-history/">BAJUS gold price history</a>. Per gram and per 10 g figures are calculated from the per vori rate, with 1 vori = 11.664 g.</p>
{tbl(["Grade", "Per vori, " + _ct_short, "Per gram (calculated)", "Per 10 g (calculated)"], _ct_rows, "BAJUS gold rates effective " + _ct_date + ", VAT included")}
<p>These rates apply until BAJUS announces its next change. The card above shows a different kind of figure: the world price converted into taka for 24K and 22K gold, which does not include VAT or the BAJUS rate setting. BAJUS announces rates for 22K, 21K, 18K and traditional gold, and these are the rates Chattogram shops sell at. A 24K price per gram for Chittagong on a website is that site's own conversion, not a BAJUS rate. For the national picture, see the <a href="/gold-price/bdt/">gold price in Bangladesh</a> page.</p>

<h2>What common weights cost</h2>
<p>Jewellery in Chattogram is sold in vori and ana, and 16 ana make one vori. The table shows the gold value of common weights at the {_ct_date} rates for 22K and 18K, before making charges. It shows the method; use the newest BAJUS rate for a real quote.</p>
{tbl(["Weight", "Grams", "22K gold value, " + _ct_short, "18K gold value, " + _ct_short], _ct_wrows, "Gold value of common weights at the " + _ct_date + " BAJUS rates")}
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
<p>A jeweller buying your gold starts from the BAJUS rate for its karat, then makes a deduction. Prothom Alo reported in September 2025 that jewellers deduct around 17% of the weight when working out resale value, and that some deduct 22% to 24%. Deductions differ by shop, and an exchange for new jewellery is often treated differently from a cash sale. Bring the original receipt, ask for the deduction in writing, and compare at least two shops. Our guide to <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">getting the best price for gold jewellery</a> explains how to check an offer against the gold value.</p>

<h2>Checks before you pay</h2>
<ol>
<li>Confirm which BAJUS announcement the shop is using and its date.</li>
<li>Watch the piece being weighed and get the weight in grams and in vori and ana.</li>
<li>Ask for an electronic or XRF purity test and the karat on the receipt.</li>
<li>Agree the making charge as an amount before the piece is packed.</li>
<li>Keep the receipt with the karat, weight, rate, making charge and total.</li>
</ol>
<p>Our guide on <a href="/guides/how-to-buy-gold-in-bangladesh/">how to buy gold in Bangladesh</a> covers these steps in more detail, and the <a href="/guides/gold-rate-in-dhaka-today/">gold price in Dhaka</a> page lists the recent run of BAJUS changes. In the northeast, the <a href="/guides/gold-rate-in-sylhet-today/">gold price in Sylhet</a> page sets out the BAJUS making charge minimum and selling deductions.</p>''',
      faqs=[("Is the gold price in Chittagong the same as in Dhaka?", "Yes. BAJUS rates take effect nationwide, so Chattogram and Dhaka shops start from the same rate per vori. Making charges and buy back deductions differ by shop."),
            ("What is the 22K gold price in Chattogram?", f"In the latest BAJUS change in our record, effective {_ct_date}, 22K gold was Tk {_ct_last['k22']:,} per vori, or about Tk {_ct_last['k22'] / _ct_vori:,.0f} per gram, VAT included. Check the newest BAJUS announcement on the day you buy."),
            ("What are the 21K and 18K gold prices in Chattogram?", f"In the latest BAJUS change in our record, effective {_ct_date}, 21K gold was Tk {_ct_last['k21']:,} per vori (about Tk {_ct_last['k21'] / _ct_vori:,.0f} per gram) and 18K was Tk {_ct_last['k18']:,} per vori (about Tk {_ct_last['k18'] / _ct_vori:,.0f} per gram), VAT included. Traditional gold was Tk {_ct_last['trad']:,} per vori."),
            ("Why do websites show a different gold price for Chittagong?", "BAJUS announces rates for 22K, 21K, 18K and traditional gold, VAT included, and Chattogram shops sell at those rates. A 24K price per gram on a website is that site's own conversion of a world or local price, not a BAJUS rate, so it will not match a shop's board. For a shop price, use the newest BAJUS rate for the karat you are buying."),
            ("Where are the gold shops in Chattogram?", "Prothom Alo names Biponi Bitan, Mimi Supermarket, Dewan Bazar and Hazari Lane (Hazari Goli) among the city's jewellery markets."),
            ("How much do Chattogram jewellers deduct when buying back gold?", "It varies by shop. Prothom Alo reported in September 2025 that jewellers deduct around 17% of the weight when setting resale value, and that some deduct 22% to 24%. Ask for the figure in writing and compare two shops.")],
      tools=[("/gold-price/bdt/", "Gold price in Bangladesh"), ("/tools/gold-unit-converter/", "Unit Converter"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator")],
      keyfigs=[("22K, " + _ct_short, f"Tk {_ct_last['k22']:,} per vori"), ("1 ana", "0.729 g"), ("VAT on gold", "Tk 2,500 per vori, included")],
      date="2026-12-07", updated="2026-12-28",
      sources=[(f"{x['publisher']}: {x['title']} (BAJUS rate effective {_ct_date})", x["url"]) for x in _ct_last["sources"]] + [
               ("Prothom Alo: Gold price nearing Tk 300,000 per bhori (30 January 2026; Chattogram markets, wedding orders, VAT and making charges)", "https://en.prothomalo.com/business/local/i1glxekwmb"),
               ("Prothom Alo: Gold price is nearly Tk 200,000 per bhori, will you buy or sell? (11 September 2025; buy-back deductions)", "https://en.prothomalo.com/business/local/rhldeesezo"),
               ("Prothom Alo: Gold prices continue to rise, sales slump (12 September 2025; 17% resale deduction)", "https://en.prothomalo.com/business/local/fve33nacy4"),
               ("The Daily Star: Govt fixes flat VAT on gold, diamonds, silver (30 June 2026)", "https://www.thedailystar.net/business/news/govt-fixes-flat-vat-gold-diamonds-silver-4212521"),
               ("UNB: Gold ornament prices fall as BAJUS adopts new VAT inclusive pricing system (18 June 2026)", "https://unb.com.bd/category/Business/gold-ornament-prices-fall-as-bajus-adopts-new-vat-inclusive-pricing-system/188524")],
      corrections=[("2026-12-11", "The page gave the 4 December 2026 morning rate (22K Tk 204,703 per vori) as the current BAJUS rate. BAJUS cut it to Tk 202,604 at 14:30 the same day and raised it to Tk 209,427 on 5 December. The rate tables and answers now use the newest change in our verified BAJUS record.")])
