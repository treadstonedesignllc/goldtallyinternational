_w, _k = 25, 22
_val = melt(_w, _k, "INR")
_drows = [[f"{d}%", money(_val * d / 100, "INR"), money(_val * (100 - d) / 100, "INR")] for d in (0, 3, 5, 10)]
_prows = [[f"{_kk}K ({_mk})", money(g(_kk, "INR"), "INR"), money(melt(10, _kk, "INR"), "INR")] for _kk, _mk in ((24, 999), (22, 916), (18, 750), (14, 585))]

guide("selling-gold-in-india", "Selling Gold in India: Price, Deductions and Rules", "Sell gold in India",
      "How selling gold in India works: how buyers price old jewellery, sale versus exchange, BIS rules on unhallmarked gold, the Rs 2 lakh cash limit and tax.",
      "sell", 8, EX + f'''
<p><strong>When you sell gold in India, the buyer tests its purity, weighs it, and pays the day's rate for that purity minus a deduction it sets itself; the making charge you paid when you bought the piece is not returned.</strong> You can sell to a jeweller, exchange the gold against a new piece, or sell to a gold buying company. BIS says consumers may sell old jewellery to jewellers whether it is hallmarked or not, and if the sale comes to Rs 2 lakh or more, the Income Tax Department's rules mean you should be paid by bank transfer or account payee cheque, not in cash.</p>

<h2>How a buyer prices your gold</h2>
<ol>
<li><strong>Purity.</strong> The buyer checks the karat with an XRF machine, a touchstone or an acid test. A BIS hallmark with a six character HUID states the purity, and a buyer may still test the piece.</li>
<li><strong>Net weight.</strong> Stones, enamel, lac and hooks are not gold, so the buyer weighs the gold alone or deducts an estimate for them.</li>
<li><strong>Rate.</strong> The buyer applies its buying rate for that purity on the day. Published benchmark rates, such as those of the India Bullion and Jewellers Association, are a reference point; each buyer sets its own buying rate.</li>
<li><strong>Deduction.</strong> The buyer subtracts a margin, sometimes described as melting loss or a refining charge. It differs between buyers and between selling for cash and exchanging.</li>
</ol>
<p>The making charge is a cost of the work on the piece, so it is lost at resale. Our guide to <a href="/guides/gold-making-charges-explained/">gold making charges</a> shows how that charge was added when you bought.</p>

<h2>What old gold is worth by purity</h2>
<p>The table shows the gold value at the example spot price, before any deduction. For today's figures, see the <a href="/gold-price/inr/">gold price in India</a> or enter your own weight in the <a href="/tools/gold-value-calculator/">gold value calculator</a>.</p>
{tbl(["Purity", "Gold value per gram (example)", "10 grams (example)"], _prows, "Example gold value of old gold in India by purity")}

<h2>Worked example: selling a 25 gram 22K necklace</h2>
<p>A {_w} gram 22K (916) necklace with no stones holds {_w * 0.9167:.2f} grams of pure gold. At the example price its gold value is {money(_val, "INR")}. The table shows what you would receive at four deduction rates. The rates are there to show the arithmetic; they are not quotes from any buyer.</p>
{tbl(["Buyer's deduction", "Amount deducted (example)", "You receive (example)"], _drows, "Example sale of a 25 gram 22K necklace in India")}
<p>Ask every buyer two separate figures: the purity it measured and the rate it applies per gram. Then you can compare offers on the same basis. Our guide on <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">getting the best price for gold jewellery</a> covers how to compare buyers.</p>

<h2>Selling for cash or exchanging for new jewellery</h2>
{tbl(["", "Sell for money", "Exchange for a new piece"], [
    ["What you get", "A payment for the gold value minus the deduction", "A credit for your old gold against the new piece"],
    ["Deduction", "Set by the buyer", "Set by the jeweller, and it may differ from its cash offer"],
    ["Charges on the new piece", "None", "Making charge and GST on the new piece are paid in full"],
    ["Payment rule", "Rs 2 lakh or more: bank transfer or account payee cheque", "Only the balance you pay or receive changes hands"]], "Selling old gold compared with exchanging it in India")}
<p>If a jeweller deducts less on an exchange, the making charge and tax on the new piece still apply. Compare the full bill. <a href="/guides/how-to-buy-gold-in-india/">How to buy gold in India</a> explains GST and the bill for the new piece.</p>

<h2>Can you sell old unhallmarked gold?</h2>
<p>Yes. The Bureau of Indian Standards answers this in its hallmarking FAQs: "Consumer can sell old un-hallmarked/hallmarked jewellery lying with them to the jewellers." So the hallmarking rules do not stop you selling old pieces.</p>
<p>BIS also says old jewellery cannot be hallmarked, and only BIS registered jewellers can send jewellery to an assaying and hallmarking (A&amp;H) centre for hallmarking. A consumer can have the purity of hallmarked jewellery checked at any BIS recognised A&amp;H centre. If a hallmarked piece is found below its marked purity, BIS cites section 49 of the BIS Rules, 2018: compensation is two times the difference worked out from the shortage of purity, plus the testing charges.</p>
<p>For hallmarked pieces, check the HUID before you sell. BIS says a customer can verify it in the BIS Care app with the "Verify HUID" feature, which also shows the jeweller's registration number. Our guide <a href="/guides/check-bis-hallmark-huid/">how to check a BIS hallmark and HUID</a> walks through the marks, and <a href="/guides/what-is-916-gold/">what 916 gold means</a> explains the 22K stamp.</p>

<h2>The Rs 2 lakh cash rule</h2>
<p>Section 269ST, as the Income Tax Department sets it out, says no person shall receive two lakh rupees or more from one person in a day, in one transaction, or in transactions for one event or occasion, other than by account payee cheque, account payee bank draft or electronic clearing through a bank account. The department lists the penalty for breaking it as 100% of the amount received, under section 271DA. The rule falls on the person receiving the money, so when you are the seller, a payment of Rs 2 lakh or more should reach you by bank transfer or cheque.</p>
<p>These sections are numbered under the Income-tax Act, 1961. The Income-tax Act, 2025 replaced that Act from 1 April 2026, as our <a href="/guides/how-to-pay-tax-on-selling-gold-in-india/">guide to tax on selling gold in India</a> explains, so confirm the current provision and section number with the department or a tax adviser.</p>

<h2>Documents to take</h2>
<ul>
<li><strong>The original bill</strong>, if you have it. It records the purity and weight you paid for and shows when you bought the piece, which matters for capital gains tax.</li>
<li><strong>Identity documents</strong> the buyer asks for. Requirements differ between buyers, so ask in advance.</li>
<li><strong>Bank account details</strong> for payments of Rs 2 lakh or more.</li>
</ul>
<p>Keep the buyer's receipt showing the weight, purity, rate and amount paid. You need it if the gain is taxable.</p>

<h2>Tax when you sell gold in India</h2>
<p>A profit on selling gold jewellery, coins or bars is a capital gain. How it is taxed depends on how long you held the gold. The rates, holding periods and the treatment of sovereign gold bonds are in our <a href="/guides/how-to-pay-tax-on-selling-gold-in-india/">guide to tax on selling gold in India</a>. Tax rules change, so confirm the current rate with the Income Tax Department or an adviser before you file.</p>''',
      faqs=[("Can I sell old gold without a bill in India?", "Policies differ between buyers, so ask before you go. Without a bill the buyer relies on its own test of purity and weight. The bill also records your purchase date and price, which you need for capital gains tax."),
            ("Can I sell unhallmarked gold in India?", "Yes. BIS states that consumers can sell old unhallmarked or hallmarked jewellery to jewellers. Old jewellery cannot be hallmarked later, so the buyer will test it."),
            ("How much cash can a jeweller pay me for old gold?", "Under section 269ST, as the Income Tax Department sets it out, you may not receive Rs 2 lakh or more in cash from one person in a day, in one transaction or for one event. Above that, take a bank transfer or an account payee cheque."),
            ("Is selling or exchanging old gold better?", "It depends on the full numbers. On an exchange the new piece carries its own making charge and GST. Compare what you receive on a sale with the net cost of the exchange."),
            ("Do I get back the making charges when I sell gold?", "No. Buyers pay for the gold content only, at their rate for its purity minus their deduction, so the making charge paid at purchase is not recovered.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/inr/", "Gold price in India today"), ("/gold-price/22k/", "22K gold price today")],
      keyfigs=[("Cash limit", "Under Rs 2 lakh"), ("Unhallmarked gold", "Can be sold"), ("Making charge", "Not recovered")],
      date="2026-12-30",
      sources=[("Bureau of Indian Standards: Hallmarking FAQs, mandatory hallmarking", "https://www.bis.gov.in/hallmarking-overview/hallmarking-faqs/mandatory/?lang=en"),
               ("Bureau of Indian Standards: Hallmarking FAQs, common consumer", "https://www.bis.gov.in/hallmarking-overview/hallmarking-faqs/common-consumer-faq/?lang=en"),
               ("Income Tax Department: Section 269ST", "https://www.incometaxindia.gov.in/w/section-269st"),
               ("Income Tax Department: Mode of receipts and payments", "https://www.incometaxindia.gov.in/w/mode-of-receipts-and-payments")])
