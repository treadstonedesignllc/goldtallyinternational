_ad_rates = [
    ["24K (999)", "AED 449.75", "AED 446.25", "AED 440.75"],
    ["22K (916)", "AED 416.25", "AED 413.25", "AED 408.25"],
    ["21K (875)", "AED 399.25", "AED 396.25", "AED 391.50"],
    ["18K (750)", "AED 342.25", "AED 339.75", "AED 335.50"],
    ["14K (585)", "AED 267.00", "AED 265.00", "AED 261.75"],
]
_ad_bill = []
for _w in (5, 10, 20, 40):
    _gv = 408.25 * _w
    _mk = 40 * _w
    _vat = (_gv + _mk) * 0.05
    _ad_bill.append([f"{_w} g", f"AED {_gv:,.2f}", f"AED {_mk:,.2f}", f"AED {_vat:,.2f}", f"AED {_gv + _mk + _vat:,.2f}"])

guide("gold-rate-in-abu-dhabi-today", "Gold rate in Abu Dhabi today: 24K, 22K and 21K per gram", "Gold rate in Abu Dhabi",
      "Gold rate in Abu Dhabi today: dated 24K, 22K, 21K and 18K rates per gram in dirhams, the Madinat Zayed Gold Centre, making charges, 5% VAT and refunds.",
      "dubai", 8, live("AED", "Abu Dhabi") + featured("gold-rate-in-abu-dhabi-today") + f'''
<p><strong>On 20 December 2026 the gold rate in Abu Dhabi was AED 440.75 per gram for 24K, AED 408.25 for 22K, AED 391.50 for 21K and AED 335.50 for 18K: the Dubai Jewellery Group rates reported by Gulf News, and the Abu Dhabi rate trackers Goodreturns and Paisabazaar listed the same 24K, 22K and 18K rates. Abu Dhabi uses the same daily per gram rates as the rest of the UAE, which track the world gold price and the dirham's peg to the US dollar.</strong> A jewellery bill then adds a making charge and 5% VAT on the whole amount, so the price of a finished piece is above the board rate.</p>

<h2>Where the Abu Dhabi rate comes from</h2>
<p>UAE jewellers price gold by the gram from a daily rate for each karat. The rates most shops display are published by the Dubai Jewellery Group, the trade body for the emirate's gold and jewellery sector, which publishes rates for 24K, 22K, 21K and 18K, and since late November 2025 for 14K as well. Khaleej Times reported that Dubai Jewellery Group rates follow the global price, and a Dubai jeweller told the paper that daily rates are standard across legitimate retailers. Visit Abu Dhabi, the emirate's official tourism site, says gold is priced according to the international daily gold rate and is sold in 18, 21, 22 and 24 karats.</p>
<p>The rates change during the day as the world price moves. The card above shows a live conversion of the international price into dirhams. Our <a href="/gold-price/aed/">gold rate in the UAE</a> page shows every karat and weight.</p>

<h2>Recent gold rates in Abu Dhabi</h2>
<p>The table is a dated record of published rates per gram, before making charges and VAT. It is not today's rate.</p>
{tbl(["Karat", "13 Dec 2026", "17 Dec 2026", "20 Dec 2026"], _ad_rates, "Dubai Jewellery Group gold rates per gram used in Abu Dhabi and across the UAE")}
<p class="sm">Source: Dubai Jewellery Group rates as published by Gulf News in its historical gold rates table (checked 21 December 2026). Goodreturns and Paisabazaar listed the same 20 December rates for Abu Dhabi. Over these dates the 22K rate moved between AED 405.75 and AED 416.25 per gram.</p>

<h2>Where to buy gold in Abu Dhabi</h2>
<ul>
<li><strong>Madinat Zayed Gold Centre.</strong> Visit Abu Dhabi describes the Madinat Zayed Gold Centre, next to the Madinat Zayed Shopping Centre in the city centre, as selling gold, diamond and pearl jewellery. Property site Bayut says the centre, managed by LuLu Group, houses more than 70 gold jewellery shops, among them Al Ansari Jewellery and Al Esteghlal Jewellery, and lists the Gold Centre's hours as 9 am to 10:30 pm from Monday to Thursday and 9 am to midnight from Friday to Sunday. Hours change, so check before you go.</li>
<li><strong>World Trade Center Souk.</strong> The souk at the World Trade Center in Al Danah, on Liwa Street, includes jewellery shops alongside other retail.</li>
<li><strong>Shopping malls.</strong> Visit Abu Dhabi notes that international brands such as Cartier, Chopard and Tiffany and Co. sell in the city's malls, along with regional brands including Damas, Pure Gold and Rivoli.</li>
</ul>
<p>Visit Abu Dhabi also notes that gold ingots are sold in a range of sizes. For bars and coins, read <a href="/guides/how-to-buy-gold-bars/">how to buy gold bars</a> and the guide to the <a href="/guides/gold-premium-over-spot/">premium over spot</a>, since bullion is priced differently from jewellery.</p>

<h2>How an Abu Dhabi jewellery bill is built</h2>
<p>The bill has three parts: the gold value (weight times the karat rate), the making charge, and VAT. Visit Abu Dhabi says the charge for craftsmanship varies with the intricacy of the piece. The UAE has charged VAT at 5% since 1 January 2018, and Khaleej Times reports that it is calculated on the taxable price including making charges. The table uses the 20 December 2026 22K rate of AED 408.25 and an <strong>example</strong> making charge of AED 40 per gram.</p>
{tbl(["Weight", "22K gold at AED 408.25/g", "Making at AED 40/g (example)", "VAT 5%", "Total"], _ad_bill, "Example 22K jewellery bills in Abu Dhabi")}
<p>Making charges vary widely by shop and design, and the jewellers interviewed by Khaleej Times advised shoppers to negotiate the making charge rather than the gold rate. They also noted that "zero making charge" offers usually cover only selected items. Try your own figures in the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>, and see <a href="/guides/gold-making-charges-explained/">gold making charges explained</a> to compare quotes made in different ways.</p>

<h2>What to check before you pay</h2>
<ul>
<li><strong>The rate.</strong> Compare the shop's rate for your karat with the day's published rate.</li>
<li><strong>The hallmark.</strong> Look for the purity mark, such as 916 for 22K and 750 for 18K. Our <a href="/guides/gold-hallmarks-explained/">hallmarks guide</a> lists each number.</li>
<li><strong>The invoice.</strong> It should show the karat or purity, the weight, the making charge and VAT, with the shop's tax registration number.</li>
<li><strong>Stones.</strong> Ask whether the weight includes stones. Gold should be priced on gold weight only.</li>
<li><strong>Buy back terms.</strong> Ask what the shop deducts if you sell or exchange the piece later.</li>
</ul>

<h2>VAT refunds for visitors</h2>
<p>Visitors can reclaim VAT on eligible purchases through the UAE Tourist Refund Scheme, run by the Federal Tax Authority with its operator Planet, at participating shops. Ask for a tax free transaction when you pay, keep the invoice, and validate the purchase when you leave the UAE with the goods. A processing fee is deducted, so you receive most but not all of the VAT: the Federal Tax Authority's service page lists a deduction of 13% of the VAT plus AED 3.60 for each tax free transaction. Investment gold of 99% purity or more is treated differently from jewellery for VAT. Check the current rules with the Federal Tax Authority before you travel, and check your home country's customs allowance too. Our guide to <a href="/guides/dubai-gold-customs-allowance/">taking gold out of the UAE</a> covers the AED 60,000 declaration rule and common home allowances, the <a href="/tools/dubai-vs-home-gold-price/">Dubai vs home calculator</a> compares the full cost, and <a href="/guides/how-to-buy-gold-in-dubai/">how to buy gold in Dubai</a> covers the same rules in the neighbouring emirate.</p>
<p>Other UAE city pages: <a href="/guides/gold-rate-in-sharjah-today/">Sharjah</a>.</p>''',
      faqs=[("Is the gold rate in Abu Dhabi the same as in Dubai?", "Shops across the UAE use the same daily per gram rates, which most display from the Dubai Jewellery Group. On 20 December 2026 Goodreturns and Paisabazaar listed the same Abu Dhabi rates as the Dubai Jewellery Group table published by Gulf News. Making charges differ by shop."),
            ("What was the 22K gold rate in Abu Dhabi on 20 December 2026?", "AED 408.25 per gram, before making charges and 5% VAT, according to the Dubai Jewellery Group rates published by Gulf News. Goodreturns listed the same rate for Abu Dhabi."),
            ("Where is the gold souk in Abu Dhabi?", "The Madinat Zayed Gold Centre is next to the Madinat Zayed Shopping Centre in central Abu Dhabi. The World Trade Center Souk in Al Danah also has jewellery shops."),
            ("Is VAT charged on making charges in Abu Dhabi?", "Yes. VAT of 5% applies to the full price of gold jewellery, including the making charge."),
            ("Can tourists get VAT back on gold bought in Abu Dhabi?", "Yes, at shops in the Tourist Refund Scheme. You validate the purchase when you leave the UAE, and a processing fee is deducted.")],
      tools=[("/gold-price/aed/", "Gold rate in the UAE"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/dubai-vs-home-gold-price/", "Dubai vs Home")],
      sources=[("Gulf News: Historical gold rates (Dubai Jewellery Group)", "https://gulfnews.com/gold-forex/historical-gold-rates"),
               ("Goodreturns: Gold rate in Abu Dhabi", "https://www.goodreturns.in/gold-rates/abu-dhabi.html"),
               ("Visit Abu Dhabi: Gold and gold jewellery", "https://visitabudhabi.ae/en/plan-your-trip/what-to-buy-and-souvenirs/gold-and-gold-jewellery"),
               ("Federal Tax Authority: VAT refund for tourists", "https://tax.gov.ae/en/services/tourist.vat.refunds.aspx"),
               ("UAE Government portal: VAT refund for tourists", "https://u.ae/en/information-and-services/finance-and-investment/taxation/vat/tax-refund-for-tourists"),
               ("Bayut: Guide to Madinat Zayed Shopping Centre and Gold Centre", "https://www.bayut.com/mybayut/madinat-zayed-shopping-centre")],
      keyfigs=[("22K, 20 Dec 2026", "AED 408.25 per gram"), ("UAE VAT", "5%"), ("Karats sold", "18K, 21K, 22K, 24K")],
      date="2026-12-09", updated="2026-12-22")
