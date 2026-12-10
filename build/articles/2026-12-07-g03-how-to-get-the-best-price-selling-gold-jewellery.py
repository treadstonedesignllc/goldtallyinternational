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

guide("how-to-get-the-best-price-selling-gold-jewellery", "Best place to sell gold jewellery: how to get a fair price", "Selling gold jewellery",
      "Where to sell gold jewellery for the best price: calculate melt value, compare jewellers, dealers, pawnbrokers and postal buyers, and judge every offer.",
      "sell", 8, EX + f'''
<p><strong>The best place to sell gold jewellery is the buyer who offers the highest share of its melt value in writing, after you have sorted your pieces by karat and weighed them.</strong> For plain or broken jewellery, that is often a bullion dealer, refiner or established gold buyer. For designer, antique or signed pieces, a jeweller who resells second hand items or an auction house may pay more than the gold is worth. Get at least three quotes before you decide.</p>

<h2>Start with the melt value</h2>
<p>Melt value is the weight of pure gold in a piece times today's price of pure gold. It is the ceiling for a scrap offer, because the buyer must refine the gold and cover its costs. Every quote can be compared as a percentage of melt value. The table shows example melt values and what offers at 90% and 75% of melt would be. These percentages only show the arithmetic. How buyers and refiners arrive at their offers is covered in <a href="/guides/scrap-gold-explained/">scrap gold price explained</a>.</p>
{tbl(["Item", "Pure gold", "Melt value (example)", "At 90% of melt (example)", "At 75% of melt (example)"], _sj_rows, "Example melt values for 20 g of jewellery by karat")}
<p>The difference between those two columns is what comparing buyers is worth. Use the <a href="/tools/gold-value-calculator/">gold value calculator</a> to find today's melt value for your own pieces, and see our guide on <a href="/guides/how-to-calculate-gold-value-at-home/">calculating gold value at home</a> for the method.</p>

<h2>Prepare your jewellery before you ask for quotes</h2>
<ol>
<li><strong>Sort by karat.</strong> Read the hallmark on each piece (for example 916, 750, 585 or 375) and keep each karat in its own bag. If pieces are weighed together, a buyer may price the whole lot at the lowest karat. Our <a href="/guides/gold-hallmarks-explained/">hallmarks guide</a> explains the numbers.</li>
<li><strong>Weigh each group in grams.</strong> A kitchen scale that reads to 0.1 g is enough for an estimate. Note the weight so you can check the buyer's scale.</li>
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
<li><strong>Ask about fees</strong> for testing, refining, shipping or payment, and whether the quote already includes them.</li>
<li><strong>Get it in writing,</strong> with the date, the weight, the karat and the price.</li>
<li><strong>Refuse pressure to decide on the spot.</strong> A fair buyer will hold a written quote while you compare.</li>
</ul>

<h2>Selling by post</h2>
<p>Postal buyers can be convenient. Before sending anything, read how they test, how long you have to accept or refuse the offer, and whether they return items free of charge if you refuse. Photograph and weigh every piece, use insured shipping for the full value, and keep proof of posting.</p>

<h2>Records, identity and tax</h2>
<p>Many buyers must check identification by law. Keep the buyer's receipt with any original purchase bills. In some countries, a profit on selling gold jewellery can be taxable, so check the rules where you live if the amount is large. For the general checklist, read <a href="/guides/how-to-sell-gold-safely/">how to sell gold safely</a>.</p>''',
      faqs=[("Who pays the most for gold jewellery?", "It varies by buyer and by item. For plain or broken jewellery, the buyer offering the highest percentage of melt value in writing pays the most. For designer or antique pieces, a resale jeweller or auction house may pay more than melt value."),
            ("Do jewellers pay full price for old gold?", "Rarely. A buyer pays below melt value to cover refining and margin. Ask for the price per gram for each karat and compare it with the melt value."),
            ("Is it better to exchange old gold or sell it for cash?", "Ask for both figures. An exchange credit can be higher than a cash offer, but compare the full cost of the new piece, including making charges and tax, before deciding."),
            ("Should I remove stones before selling gold?", "Ask the buyer first. Stones add weight that the buyer will deduct, and valuable stones may be worth selling separately to a gem dealer."),
            ("Will I get the making charges or stone value back when I sell?", "Usually not. Buyers of old gold generally pay for the gold content only, so the making charge you paid is not recovered, and stones are assessed separately or not at all. Some jewellers also leave the original making charge and tax out of exchange valuations. Ask how the buyer treats stones before you agree a price.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/gold-price/22k/", "22K gold price today")],
      keyfigs=[("22K purity", "91.67%"), ("18K purity", "75%"), ("1 pennyweight", "1.555 g")],
      sources=[("Khaleej Times, Selling old gold in UAE before Diwali? Avoid these five mistakes, 19 October 2026", "https://www.khaleejtimes.com/business/selling-old-gold-in-uae-before-diwali-avoid-these-five-mistakes"),
               ("Gulf News, Buying gold in the UAE: how making charges affect your profits when selling, 1 October 2026", "https://gulfnews.com/business/retail/buying-gold-in-the-uae-how-making-charges-affect-your-profits-when-selling-1.500694154")],
      date="2026-12-07", updated="2026-12-09", cat="howto")
