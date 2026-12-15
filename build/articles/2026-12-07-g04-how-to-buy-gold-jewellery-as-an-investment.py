_ji_g = melt(20, 22)
_ji_rows = []
for _ji_mc in (0.05, 0.10, 0.15, 0.20):
    _ji_paid = _ji_g * (1 + _ji_mc) * 1.03
    _ji_back = _ji_g * 0.95
    _ji_rows.append([f"{int(_ji_mc * 100)}%", money(_ji_g), money(_ji_paid), money(_ji_back), f"{_ji_back / _ji_paid * 100:.1f}%"])

guide("how-to-buy-gold-jewellery-as-an-investment", "Is gold jewellery a good investment? The real costs", "Jewellery as investment",
      "Is gold jewellery a good investment? See how making charges, tax and resale deductions change what you get back, and how it compares with bars and coins.",
      "bill", 8, EX + f'''
<p><strong>Gold jewellery holds the value of its gold, but as an investment it starts at a disadvantage: you pay making charges and often tax on top of the gold, and a buyer usually pays only for the gold, less a deduction, when you sell.</strong> Bullion bars and coins are priced much closer to the value of the gold they contain. Whether jewellery suits you depends on whether you will wear it, how long you may keep it and how much of the extra cost you accept. This guide shows the numbers so you can decide for yourself; it is not advice to buy or sell.</p>

<h2>What you pay for when you buy jewellery</h2>
<ul>
<li><strong>The gold.</strong> Weight times purity times the day's price. A 22K piece is 91.67% gold; an 18K piece is 75%.</li>
<li><strong>Making charges.</strong> The jeweller's charge for design and labour, quoted as a percentage of the gold value, a fixed amount per gram or a total per piece. See <a href="/guides/gold-making-charges-explained/">making charges explained</a>.</li>
<li><strong>Tax.</strong> In India, GST of 3% applies to the full transaction value of jewellery, including the making charge, according to the GST sectoral FAQ on gems and jewellery published on the GST Council website. Other countries charge VAT or sales tax at their own rates.</li>
<li><strong>Stones and settings.</strong> These are priced separately and are rarely bought back at the price you paid.</li>
</ul>

<h2>What you get back when you sell</h2>
<p>Most buyers of second hand jewellery pay for the gold content only, minus a deduction for refining and margin. Making charges and tax are not returned. Designer, antique or signed pieces can be the exception, because they may sell as jewellery rather than as scrap.</p>

<h2>The numbers: a 20 g 22K necklace</h2>
<p>The table assumes you buy a 20 g 22K necklace, pay a making charge, pay 3% tax on the total (the Indian GST rate), and later sell it at 95% of its melt value at the same gold price. The making charge rates and the 95% figure are examples to show the method.</p>
{tbl(["Making charge", "Gold value (example)", "Price paid incl. 3% tax", "Sale at 95% of melt", "Share of price recovered"], _ji_rows, "Example cost and resale of a 20 g 22K necklace")}
<p>At the same gold price, the necklace has to rise in value by the gap between the last two columns before you break even. Bars and bullion coins carry a much smaller gap, which our guide to the <a href="/guides/gold-premium-over-spot/">premium over spot</a> explains. To build the price of any piece, use the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>.</p>

<h2>How to reduce the cost if you choose jewellery</h2>
<ol>
<li><strong>Compare making charges in the same unit.</strong> Convert every quote to a total for the piece, then to a percentage of the gold value.</li>
<li><strong>Prefer simple, heavier designs.</strong> Machine made chains and plain bangles usually carry lower making charges than intricate handmade work.</li>
<li><strong>Choose a hallmarked karat.</strong> A recognised hallmark such as 916 or 750 tells any future buyer the purity, which makes the piece easier to sell. In India, hallmarking of gold jewellery is mandatory in the districts the government has notified: 380 districts after the sixth phase, which took effect on 2 March 2026, according to News On AIR and the Bureau of Indian Standards. The Press Information Bureau says each hallmarked gold article is assigned a unique six digit HUID. See our guide to <a href="/guides/check-bis-hallmark-huid/">checking a BIS hallmark</a>.</li>
<li><strong>Keep the bill.</strong> It should show the weight, karat, gold rate, making charge and tax for each item. Many jewellers use it when you sell or exchange.</li>
<li><strong>Ask about the buy back policy before you buy.</strong> Some jewellers publish the deduction they apply when they take back their own pieces.</li>
</ol>

<h2>Which karat holds the most gold?</h2>
<p>Higher karat means more gold per gram. 22K and 24K pieces put more of your money into gold. 18K and 14K are harder wearing but contain less gold for the weight. Our <a href="/guides/22k-vs-24k-gold/">22K vs 24K</a> and <a href="/guides/18k-vs-14k-gold/">18K vs 14K</a> guides compare them, and the <a href="/gold-price/22k/">22K gold price</a> page shows today's rate per gram.</p>

<h2>Jewellery compared with other ways to hold gold</h2>
{tbl(["", "Jewellery", "Bullion bars and coins", "Gold funds and ETFs"], [
    ["Cost over gold value", "Making charges, often tax", "Premium, usually smaller", "Annual fee, trading costs"],
    ["Usual resale basis", "Gold content less a deduction", "Close to spot, less dealer margin", "Market price of the fund"],
    ["Can be worn", "Yes", "No", "No"],
    ["Storage", "At home or in a locker", "Safe, bank box or vault", "Held by the fund"],
], "Jewellery compared with bullion and funds")}
<p>For the full range of options, read <a href="/guides/how-to-invest-in-gold/">how to invest in gold</a>. For a decision about your own money, speak to a licensed financial adviser.</p>''',
      faqs=[("Is gold jewellery a good investment?", "Jewellery holds the value of its gold, but making charges and tax are usually not returned when you sell, so it costs more to hold than bullion. Whether that suits you depends on your aims; a licensed adviser can help with a personal decision."),
            ("Do you lose money selling gold jewellery?", "At the same gold price, yes, because buyers pay for gold content less a deduction and do not refund making charges or tax. A rise in the gold price can offset that gap."),
            ("Which gold jewellery keeps its value best?", "Plain, high karat, hallmarked pieces with low making charges lose the least to costs, because more of the price is gold and any buyer can confirm the purity."),
            ("Is 22K or 18K jewellery better for resale?", "22K contains more gold per gram, so the same weight is worth more as gold. 18K is harder wearing. Resale value follows the gold content.")],
      tools=[("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/22k/", "22K gold price today")],
      keyfigs=[("22K gold content", "91.67%"), ("India GST on jewellery", "3%"), ("20 g 22K, example", money(_ji_g))],
      date="2026-12-07", updated="2026-12-15", cat="howto",
      sources=[("Press Information Bureau, 4 December 2025: update on mandatory HUID (gold hallmarking in 373 districts, six-digit HUID)", "https://pib.gov.in/PressReleasePage.aspx?PRID=2198764"),
               ("News On AIR, 12 March 2026: seven more districts in the sixth phase of mandatory gold hallmarking (380 districts)", "https://www.newsonair.gov.in/govt-adds-7-more-districts-in-6th-phase-of-mandatory-gold-hallmarking"),
               ("Bureau of Indian Standards: additional 7 districts under mandatory hallmarking, Amendment Order of 2 March 2026", "https://www.bis.gov.in/wp-content/uploads/2026/03/Hallmarking.pdf")],
      corrections=[("2026-12-15", "The page said hallmarking with HUID is mandatory for jewellery sold by registered jewellers in India. It is mandatory in the notified districts (380 after 2 March 2026); the HUID and the GST source are now named.")])
