_sj_items = [("20 g of 22K", 20, 22), ("20 g of 18K", 20, 18), ("20 g of 14K", 20, 14), ("20 g of 9K", 20, 9)]
_sj_pur = {22: 0.9167, 18: 0.75, 14: 0.585, 9: 0.375}
_sj_rows = [[n, f"{w * _sj_pur[k]:.2f} g", money(melt(w, k)), money(melt(w, k) * 0.90), money(melt(w, k) * 0.75)] for n, w, k in _sj_items]

_sj_buyers = [
    ["Jeweller, exchange for new jewellery", "Credit against a new piece", "The credit can look generous while the new piece carries making charges and tax"],
    ["Jeweller, cash purchase", "Cash or transfer", "Often lower than the exchange credit; ask for both figures"],
    ["Bullion dealer or refiner", "Cash or transfer", "Prices by gold content; may not pay for design or stones"],
    ["Pawnbroker", "Cash, or a loan against the item", "A loan is not a sale; read the terms before you sign"],
    ["Postal gold buyer", "Bank transfer after testing", "Check insured shipping and the return policy if you refuse the offer"],
    ["Private sale or auction", "Price agreed with a buyer", "Can beat melt value for designer, antique or signed pieces; fees apply at auction"],
]


def _sj_dated():
    """Dated answer line (A41, queue row 42) from the reference spot price; plain fallback without it."""
    from registry import REF, money_ref, ref_karat_g
    if not REF:
        return ('For today\'s melt value per gram of each karat, see the live <a href="/gold-price/">gold price today</a> in your currency.')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    return (f'At the last reported spot price ({when}), the gold in 1 gram of 22K jewellery is worth {money_ref(ref_karat_g(22), "USD")}, '
            f'in 1 gram of 18K {money_ref(ref_karat_g(18), "USD")} and in 1 gram of 14K {money_ref(ref_karat_g(14), "USD")}. '
            f'An example offer at 90% of melt value would be {money_ref(ref_karat_g(22) * 0.9, "USD")} a gram for 22K. '
            'Check the live <a href="/gold-price/">gold price today</a> in your currency, or the <a href="/gold-price/18k/">18K</a> '
            'and <a href="/gold-price/14k/">14K</a> price pages, on the day you sell.')

guide("how-to-get-the-best-price-selling-gold-jewellery", "Selling Gold Jewellery: Where to Get the Best Price", "Selling gold jewellery",
      "Where to sell gold jewellery for the best price: the melt value per gram today by karat, what jewellers, dealers and postal buyers pay, and how to check offers.",
      "sell", 8, EX + f'''
<p><strong>The best place to sell gold jewellery is the buyer who offers the highest share of its melt value in writing, after you have sorted your pieces by karat and weighed them.</strong> For plain or broken jewellery, that is often a bullion dealer, refiner or established gold buyer. For designer, antique or signed pieces, a jeweller who resells second hand items or an auction house may pay more than the gold is worth. Get at least three quotes before you decide.</p>
<p>{_sj_dated()}</p>

<h2>Start with the melt value</h2>
<p>Melt value is the weight of pure gold in a piece times today's price of pure gold. It is the ceiling for a scrap offer, because the buyer must refine the gold and cover its costs. Every quote can be compared as a percentage of melt value. The table shows example melt values and what offers at 90% and 75% of melt would be. These percentages only show the arithmetic. How buyers and refiners arrive at their offers is covered in <a href="/guides/scrap-gold-explained/">scrap gold price explained</a>.</p>
{tbl(["Item", "Pure gold", "Melt value (example)", "At 90% of melt (example)", "At 75% of melt (example)"], _sj_rows, "Example melt values for 20 g of jewellery by karat")}
<p>The difference between those two columns is what comparing buyers is worth. Use the <a href="/tools/gold-value-calculator/">gold value calculator</a> to find today's melt value for your own pieces, and see our guide on <a href="/guides/how-to-calculate-gold-value-at-home/">calculating gold value at home</a> for the method.</p>

<h2>Prepare your jewellery before you ask for quotes</h2>
<ol>
<li><strong>Sort by karat.</strong> Read the hallmark on each piece (for example 916, 750, 585 or 375) and keep each karat in its own bag. If pieces are weighed together, a buyer may price the whole lot at the lowest karat. Our <a href="/guides/gold-hallmarks-explained/">hallmarks guide</a> explains the numbers.</li>
<li><strong>Weigh each group in grams.</strong> A kitchen scale that reads to 0.1 g is enough for an estimate. Note the weight so you can check the buyer's scale. Our guide to <a href="/guides/how-much-is-a-14k-gold-chain-worth/">what a 14K gold chain is worth</a> shows the sum worked through for a chain.</li>
<li><strong>Separate items with value beyond the gold.</strong> Signed designer pieces, antique jewellery and pieces with valuable stones may sell for more as jewellery than as scrap.</li>
<li><strong>Remove what is not gold.</strong> Stones, pearls, steel clasps and springs add weight a buyer will deduct. Ask whether the buyer removes them or estimates their weight.</li>
</ol>

<h2>Where to sell gold jewellery: the options compared</h2>
{tbl(["Buyer", "How you are paid", "What to watch"], _sj_buyers, "Places to sell gold jewellery")}

<h2>Exchange or cash?</h2>
<p>In South Asia, the Gulf and many other markets, jewellers offer to take old gold in part exchange for new pieces. Ask for two numbers: the credit for exchange and the price for cash. Then work out the full cost of the new piece, including making charges and tax, because a high exchange credit can be balanced by a high making charge. Our guide to <a href="/guides/gold-making-charges-explained/">making charges</a> shows how to compare quotes, and the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> builds the full price of a new piece.</p>

<h2>How to judge an offer</h2>
<ul>
<li><strong>Ask for the price per gram for each karat,</strong> not a single figure for the lot.</li>
<li><strong>Watch the unit.</strong> Some buyers quote per pennyweight (1.555 g) or per tola (11.6638 g). Convert to grams with the <a href="/tools/gold-unit-converter/">unit converter</a> before comparing.</li>
<li><strong>Ask which rate the offer is based on.</strong> In some markets two rates are in use on the same day. In Faisalabad, Pakistan, the national association rate was Rs 387,536 a tola for 24K on 21 December 2026 while the Karachi bazaar board closed at Rs 400,500, so a buyer using the lower rate pays about 3% less for the same gold; see the <a href="/guides/gold-rate-in-faisalabad-today/">gold rate in Faisalabad</a>.</li>
<li><strong>Ask about fees</strong> for testing, refining, shipping or payment, and whether the quote already includes them.</li>
<li><strong>Get it in writing,</strong> with the date, the weight, the karat and the price.</li>
<li><strong>Refuse pressure to decide on the spot.</strong> A fair buyer will hold a written quote while you compare.</li>
</ul>

<h2>Selling by post</h2>
<p>Postal buyers can be convenient. Before sending anything, read how they test, how long you have to accept or refuse the offer, and whether they return items free of charge if you refuse. Photograph and weigh every piece, use insured shipping for the full value, and keep proof of posting.</p>

<h2>Records, identity and tax</h2>
<p>Many buyers must check identification by law. Keep the buyer's receipt with any original purchase bills. A profit on selling gold jewellery can be taxable, and the rules differ by country. In the United Kingdom, for example, GOV.UK lists jewellery among personal possessions that may be liable to <a href="https://www.gov.uk/capital-gains-tax-personal-possessions/what-you-pay-it-on" rel="noopener">Capital Gains Tax</a> when one is sold for £6,000 or more, and parts of a set sold to the same person are counted together. Check the current rules where you live if the amount is large. If you are selling in the United States, our guide on <a href="/guides/how-to-sell-gold-in-the-usa/">how to sell gold in the USA</a> covers dealers, pawn shops and reporting. For the general checklist, read <a href="/guides/how-to-sell-gold-safely/">how to sell gold safely</a>.</p>''',
      faqs=[("Who pays the most for gold jewellery?", "It varies by buyer and by item. For plain or broken jewellery, the buyer offering the highest percentage of melt value in writing pays the most. For designer or antique pieces, a resale jeweller or auction house may pay more than melt value."),
            ("Do jewellers pay full price for old gold?", "Rarely. A buyer pays below melt value to cover refining and margin. Ask for the price per gram for each karat and compare it with the melt value."),
            ("Is it better to exchange old gold or sell it for cash?", "Ask for both figures. An exchange credit can be higher than a cash offer, but compare the full cost of the new piece, including making charges and tax, before deciding."),
            ("Do I pay tax when I sell gold jewellery?", "It depends on where you live and how much you gain. In the United Kingdom, GOV.UK says Capital Gains Tax may apply to a profit on jewellery sold for £6,000 or more, and parts of a set sold to the same person count together. Check the current rules with your tax authority."),
            ("Will I get the making charges or stone value back when I sell?", "Usually not. Buyers of old gold generally pay for the gold content only, so the making charge you paid is not recovered, and stones are assessed separately or not at all. Some jewellers also leave the original making charge and tax out of exchange valuations. Ask how the buyer treats stones before you agree a price.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/gold-price/22k/", "22K gold price today")],
      keyfigs=[("22K purity", "91.67%"), ("18K purity", "75%"), ("1 pennyweight", "1.555 g")],
      sources=[("UrduPoint: Gold rate in Faisalabad (association rate and Karachi board, 21 December 2026)", "https://www.urdupoint.com/business/faisalabad-gold-rates.html"),
               ("Khaleej Times, Selling old gold in UAE before Diwali? Avoid these five mistakes, 19 October 2026", "https://www.khaleejtimes.com/business/selling-old-gold-in-uae-before-diwali-avoid-these-five-mistakes"),
               ("Gulf News, Buying gold in the UAE: how making charges affect your profits when selling, 1 October 2026", "https://gulfnews.com/business/retail/buying-gold-in-the-uae-how-making-charges-affect-your-profits-when-selling-1.500694154"),
               ("GOV.UK: Capital Gains Tax on personal possessions, what you pay it on", "https://www.gov.uk/capital-gains-tax-personal-possessions/what-you-pay-it-on"),
               ("GOV.UK: Capital Gains Tax on personal possessions, sets", "https://www.gov.uk/capital-gains-tax-personal-possessions/sets")],
      date="2026-12-07", updated="2026-12-12", cat="howto")
