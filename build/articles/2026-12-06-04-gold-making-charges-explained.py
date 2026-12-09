_mw = 20
_mgv = _mw * g(22)
_q = [
    ("12% of gold value", _mgv * 0.12),
    ("$9 per gram", _mw * 9.0),
    ("Flat $200 per piece", 200.0),
    ("8% wastage + $4 per gram", _mgv * 0.08 + _mw * 4.0),
]
_mrows = [[n, money(v), f"{v / _mgv * 100:.1f}%", money(v / _mw)] for n, v in _q]

guide("gold-making-charges-explained", "Gold making charges explained: how to compare quotes", "Making charges",
      "What gold making charges are, the four ways jewellers quote them, how wastage works, how tax is added, and how to turn any quote into a number you can compare.",
      "bill", 8, EX + f'''
<p><strong>The making charge is what a jeweller charges for turning gold into a piece of jewellery.</strong> It covers design, labour, finishing and the jeweller's margin, and it is added on top of the value of the gold. Because shops quote it in different ways, the easiest way to compare is to convert every quote into a percentage of the gold value, or into an amount per gram.</p>

<h2>What you pay for in a piece of jewellery</h2>
<p>A jewellery bill has up to four parts:</p>
<ol>
<li><strong>Gold value:</strong> weight in grams multiplied by the day's rate for the karat.</li>
<li><strong>Making charge:</strong> the cost of making the piece.</li>
<li><strong>Stones:</strong> priced separately, if the piece has any.</li>
<li><strong>Tax:</strong> VAT or GST, depending on the country.</li>
</ol>
<p>The gold value is close to the same in every shop on a given day. The making charge is where prices differ most. Our guide on <a href="/guides/how-jewellery-prices-are-calculated/">how jewellery prices are calculated</a> walks through a full bill.</p>

<h2>The four ways making charges are quoted</h2>
<ul>
<li><strong>Percentage of gold value.</strong> Common in India and Bangladesh. The charge rises and falls with the gold price.</li>
<li><strong>Amount per gram.</strong> Common in the Gulf for plain gold. Easy to compare across weights.</li>
<li><strong>Flat amount per piece.</strong> Used for designer, branded or gem set pieces.</li>
<li><strong>Wastage plus labour.</strong> Some South Asian jewellers add a "wastage" percentage, said to cover gold lost while making the piece, plus a labour charge. Wastage is charged at the gold rate, so it works like extra gold weight on the bill.</li>
</ul>

<h2>Turning quotes into one number</h2>
<p>Take a 20 g 22K necklace. At the example price its gold value is {money(_mgv)}. Here is how four common quotes compare once converted:</p>
{tbl(["Quote", "Making charge", "As % of gold value", "Per gram"], _mrows, "Comparing making charge quotes on a 20 g 22K piece")}
<p>The quote that sounds smallest is not always the cheapest. Converting each one takes a minute, and the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> does it for you: enter the weight, karat and the making charge in any of these forms.</p>

<h2>What makes the charge higher or lower</h2>
<ul>
<li><strong>Design:</strong> machine made chains cost less to make than handmade, filigree or detailed pieces. Bridal sets are often the most detailed work a family buys; <a href="/guides/how-to-buy-gold-for-a-wedding/">how to buy gold for a wedding</a> shows how to price a full set.</li>
<li><strong>Weight:</strong> per gram charges often fall for heavier plain pieces such as bangles and coins.</li>
<li><strong>Brand:</strong> branded and designer pieces usually carry higher charges than local shops.</li>
<li><strong>Karat:</strong> 18K and 14K pieces are often more detailed and may carry a higher charge per gram of gold.</li>
<li><strong>Coins and bars:</strong> these carry a small premium rather than a making charge, which is why they cost much less over the gold value than jewellery.</li>
</ul>

<h2>How tax is added</h2>
<p>Tax rules differ by country, so check the invoice and confirm the current rate locally.</p>
<ul>
<li><strong>UAE:</strong> 5% VAT applies to the full price of jewellery, including the making charge. Visitors can claim most of it back at departure. See <a href="/guides/how-to-buy-gold-in-dubai/">how to buy gold in Dubai</a>.</li>
<li><strong>India:</strong> GST on the retail sale of jewellery is 3%. Guidance from India's GST Council says the 3% applies to the whole transaction value, whether or not the making charge is shown separately. The 5% rate often quoted applies to job work, where you give gold to a jeweller and pay only for making it.</li>
<li><strong>Elsewhere:</strong> many countries apply their standard VAT or sales tax to jewellery, while investment gold bars and coins may be exempt.</li>
</ul>

<h2>Making charges when you sell</h2>
<p>When you sell or exchange jewellery, you are paid for the gold, not for the making charge. A buyer values the piece on its gold content and deducts a margin. This is why jewellery with a high making charge loses more value at resale than coins or bars, and why it is worth keeping the making charge low on pieces you think of as savings. <a href="/guides/how-to-buy-gold-jewellery-as-an-investment/">Is gold jewellery a good investment?</a> works through what a piece returns after these costs. Read <a href="/guides/how-to-sell-gold-safely/">how to sell gold safely</a> before you sell.</p>

<h2>Questions to ask before you buy</h2>
<ul>
<li>What is today's rate per gram for this karat, and is it the rate on the bill?</li>
<li>Is the making charge a percentage, per gram or a flat amount? Can you show it on the invoice?</li>
<li>Is there a wastage charge, and how is it calculated?</li>
<li>Does the weight include stones or beads?</li>
<li>What will you deduct if I exchange or sell this piece back to you?</li>
</ul>''',
      faqs=[("What is a normal making charge for gold jewellery?", "It depends on the design, weight and shop. Plain machine made pieces carry low charges and handmade or branded pieces carry higher ones. Compare quotes as a percentage of the gold value."),
            ("Is the making charge refunded when I sell gold?", "No. Buyers pay for the gold content only, so the making charge is not recovered when you sell."),
            ("What is wastage in gold jewellery?", "Some jewellers add a wastage percentage, charged at the gold rate, to cover gold said to be lost in making the piece. It works like extra weight on the bill."),
            ("Is GST on making charges 5% in India?", "For a retail sale of jewellery, GST is 3% of the whole transaction value, including the making charge. The 5% rate applies to job work, where you supply the gold and pay only for making.")],
      tools=[("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/22k/", "22K gold price today")],
      keyfigs=[("UAE VAT", "5% of full price"), ("India GST", "3% of full price"), ("Making charge", "Not paid back on sale")],
      date="2026-12-06")
