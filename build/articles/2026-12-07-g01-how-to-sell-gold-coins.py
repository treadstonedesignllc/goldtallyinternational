_sc_coins = [("Britannia, 1 oz", 31.207), ("Maple Leaf, 1 oz", 31.103), ("Krugerrand, 1 oz", 31.103), ("American Eagle, 1 oz", 31.103),
             ("Sovereign", 7.322), ("Half sovereign", 3.661), ("1/10 oz bullion coin", 3.110)]
_sc_rows = [[n, f"{w:.3f} g", money(melt(w, 24)), money(melt(w, 24) * 0.98), money(melt(w, 24) * 0.95)] for n, w in _sc_coins]

_sc_channels = [
    ["Bullion dealer", "The gold in widely known bullion coins", "Its published buy price for each coin, usually linked to the spot price", "Often the same day in a shop; by post, after the coins arrive and are checked", "ID for larger or cash sales; ask about postage, insurance and any handling fee"],
    ["Mint buyback", "The metal in the coins on its accepted list", "A share of a published market price, set on the day the mint tests the coins", "Working days after the coins arrive and are tested", "An account with the mint; you usually pay for insured postage"],
    ["Coin dealer or auction house", "Gold plus rarity, date, condition and certificates", "The dealer's offer, or the hammer price at auction", "Dealer: often at once; auction: after the sale date and the settlement period", "Auctions charge the seller a commission; ask for the rate and any photo or listing fees in writing"],
    ["Jeweller or pawnbroker", "Often only the gold, sometimes priced as scrap", "The shop's own offer, often per gram of the karat it tests", "Usually at once, in cash or by transfer", "ID is usually required; a pawn loan is a loan, not a sale, and has its own charges"],
    ["Private buyer through an online marketplace", "Whatever price you and the buyer agree", "You set the asking price; buyers compare it with dealer prices", "When the buyer pays; check the platform's rules on payment and bullion", "Platform and payment fees, insured shipping, and the risk of fake buyers and disputed payments"],
]

_sc_steps = [
    ("Identify each coin", "Write down the name, year, weight and condition of every coin, and whether it is a bullion coin, a proof coin or an older collectable coin."),
    ("Work out the gold value", "Multiply the pure gold content by today's price per gram of 24K gold. This is the number every offer is measured against."),
    ("Ask several buyers for a written quote", "Ask bullion dealers, the issuing mint if it buys back, and coin dealers for collectable pieces. Ask for the price per coin and any fees."),
    ("Compare offers as a share of gold value", "Divide each offer by the gold value. A higher percentage is a better offer for bullion coins."),
    ("Check how and when you are paid", "Prefer bank transfer, confirm when payment is sent, and read the terms for posted coins before you ship."),
    ("Keep the paperwork", "Keep the buyer's invoice with your original purchase invoice. You may need both for tax."),
]


def _sc_dated():
    """Dated gold value of common coins (A41, queue row 62) from the reference spot price and the dated exchange-rate
    snapshot; plain fallback without them. Melt value of the pure gold only, before any dealer margin."""
    from registry import REF, REF_FX, ref_has, money_ref, OZT_G
    if not REF:
        return ('<p>For today\'s gold value of a coin, multiply its pure gold weight by the live <a href="/gold-price/24k/">24K gold price</a> '
                'per gram, or use the <a href="/tools/gold-value-calculator/">gold value calculator</a>.</p>')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    g = REF["oz"] / OZT_G
    coins = [("1 oz coin (Britannia, Maple Leaf, Krugerrand, Eagle)", 31.1035), ("Sovereign", 7.3224), ("1/10 oz coin", 3.1104)]
    curs = [c for c in ("USD", "GBP", "EUR", "AUD", "CAD") if ref_has(c)]
    rows = [[n] + [money_ref(g * w, c, 0) for c in curs] for n, w in coins]
    fx = f" and exchange rates of {REF_FX['updated'].strftime('%d %B %Y').lstrip('0')}" if REF_FX and len(curs) > 1 else ""
    return (f'<p>At the last reported spot price of {money_ref(REF["oz"], "USD", 0)} an ounce ({when}), the gold in a 1 oz coin was worth '
            f'{money_ref(g * 31.1035, "USD", 0)} and the gold in a sovereign {money_ref(g * 7.3224, "USD", 0)}. Gold value at that spot price' + fx
            + ', before any dealer margin:</p>'
            + tbl(["Coin"] + [f"Gold value ({c})" for c in curs], rows, "Gold value of common coins at the dated spot price")
            + '<p>Bullion dealers usually offer a little below these figures. For the live figure, see the <a href="/gold-price/24k/">24K gold price today</a>.</p>')


def _sc_faq_sov():
    from registry import REF, money_ref, OZT_G
    base = ("A gold sovereign contains 7.3224 g of pure gold (7.988 g of 22K gold), so its gold value is 7.3224 times the price of a gram of pure gold. "
            "Common dates sell to dealers close to that value; rare dates and proofs can be worth more to a coin dealer.")
    if not REF:
        return base
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    return base + f" At the spot price of {when} the gold in a sovereign was worth about {money_ref(REF['oz'] / OZT_G * 7.3224, 'USD', 0)}."


guide("how-to-sell-gold-coins", "How to Sell Gold Coins: Best Places and How Much You Get", "Selling gold coins",
      "How to sell gold coins: today's gold value of a 1 oz coin and a sovereign, where dealers, mints and auctions pay most, and the tax records to keep.",
      "sell", 8, EX + f'''
<p><strong>To sell gold coins, work out the value of the gold they contain, then ask at least three buyers, such as bullion dealers, coin dealers and the issuing mint where it buys back, for a written price per coin.</strong> For bullion coins, the best offer is the one closest to the gold value. Collectable and proof coins are different: ask a specialist coin dealer first, because a bullion buyer may pay only for the gold.</p>
{_sc_dated()}

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _sc_steps)}</ol>

<h2>How much gold is in your coins?</h2>
<p>A 1 ounce bullion coin contains at least one troy ounce (31.103 g) of pure gold, whether it is 24K like the Britannia or 22K like the Krugerrand. The Royal Mint states 31.210 g at 999.9 fineness for the 1 oz Britannia, which is 31.207 g of pure gold. The 22K coins simply weigh more. The table shows the gold value of common coins at the example price, and what offers at 98% and 95% of that value would be. These percentages are examples to show the arithmetic, not typical prices.</p>
{tbl(["Coin", "Pure gold", "Gold value (example)", "Offer at 98% (example)", "Offer at 95% (example)"], _sc_rows, "Gold content of common coins and example offers")}
<p>For today's value of an Eagle, Buffalo, Maple Leaf, Britannia, sovereign, Krugerrand or Kangaroo, see the <a href="/tools/gold-coin-melt-value/">gold coin melt value table</a>. For any other coin, enter the pure gold weight in the <a href="/tools/gold-value-calculator/">gold value calculator</a>, or read the price per gram on the <a href="/gold-price/24k/">24K gold price</a> page. Our <a href="/guides/how-to-buy-gold-coins/">bullion coins guide</a> lists the weight and fineness of each major coin.</p>

<h2>Where can you sell gold coins?</h2>
<p>You can sell gold coins to a bullion dealer, a mint that runs a buyback service, a coin dealer or auction house, a jeweller or pawnbroker, or a private buyer through an online marketplace. Each pays for something different: bullion buyers pay for the gold, coin dealers and auctions can also pay for rarity and condition, and a private buyer pays whatever you agree. The table compares them.</p>
{tbl(["Where you sell", "What it pays for", "How the price is set", "How fast you are paid", "ID and fees to ask about"], _sc_channels, "Where to sell gold coins compared")}
<p>The percentages a buyer pays vary by buyer, coin and day, so the table gives none except the one mint figure we could check. Ask each buyer for its price as a figure per coin, then divide it by the gold value above to compare offers on the same basis.</p>
<p>One published example of mint terms: on its sell page, read on 20 December 2026, the Royal Mint in the United Kingdom said it buys back gold coins and bars of 22 carat and above from any mint, pays 96% of the LBMA gold price for gold, sets the final price at the LBMA price on the working day after it tests the items, and pays within two working days of each item being checked. Its buyback terms say you need an approved account with it, you post items at your own risk by a tracked and insured service, and once posted the sale cannot be cancelled. Other mints set their own terms and accepted lists, so read the terms of the mint you are dealing with before you post anything. In South Africa, the Reserve Bank buys Krugerrands and other legal tender gold coins from the public for their gold content; its days, hours and pauses are in our guide on <a href="/guides/how-to-buy-gold-in-south-africa/">how to buy gold in South Africa</a>.</p>

<h2>Warning signs when selling gold coins</h2>
<ul>
<li>The buyer will not put the price per coin, and every fee, in writing before you hand over or post the coins. The US Commodity Futures Trading Commission says fees that are not available in writing are a red flag.</li>
<li>The price is given only by phone, or changes once the coins arrive without a stated reason such as a failed test or a weight difference.</li>
<li>Your coins are not weighed or tested where you can see it, or the buyer will not tell you the weight and purity it used.</li>
<li>You are pressed to accept on the spot, or told an offer ends within minutes.</li>
<li>The buyer approached you by cold call, at your home or at a temporary stall. The CFTC warns buyers of metals about cold calls, home visits and pop-up dealers, and the same caution applies when you sell.</li>
<li>Payment by a method you cannot check before the coins leave your hands, such as a cheque that may not clear or a transfer you cannot see in your account.</li>
</ul>

<h2>Bullion coins, proof coins and collectable coins</h2>
<p>Bullion coins are made in large numbers and trade close to their gold value. Proof coins and limited editions sell new at well above their gold value. That extra amount, the premium, is what the buyer pays above the gold content, and a dealer buying the coin back may pay for little more than the gold. Many buyers pay little more than gold value for a modern proof coin, so do not assume you will get back what you paid.</p>
<p>Keep proof coins in their original capsules, boxes and certificates. A missing certificate or a damaged box can lower the price a specialist dealer offers.</p>

<h2>What lowers the price you are offered?</h2>
<ul>
<li>Scratches, dents, cleaning marks or jewellery mounts. Do not clean coins before selling (<a href="/guides/how-to-clean-gold-coins-and-bars/">why cleaning can cut a coin's value</a>), and see our guide on <a href="/guides/how-to-tell-if-gold-is-real/">checking whether gold is real</a> for the tests buyers use instead.</li>
<li>Coins the buyer does not recognise, which may need testing before they pay.</li>
<li>Selling very small quantities, where fixed fees take a larger share.</li>
<li>Fractional coins, which often have a wider gap between the buy and sell price per gram.</li>
</ul>

<h2>Identity checks and reporting</h2>
<p>Expect to show identification. Many countries require dealers in precious metals to check identity under anti money laundering rules, especially for large or cash transactions. In the United States, a business that receives more than $10,000 in cash in one transaction or related transactions must report it on IRS Form 8300. When you sell coins to a dealer, the dealer may have to report the sale on Form 1099-B. Under the IRS instructions as corrected for 2025 and 2026, a sale of gold is reportable only if the Commodity Futures Trading Commission has approved trading that form of gold by regulated futures contract and the quantity meets that contract's minimum, and sales by one customer within 24 hours are added together. The IRS removed the example from this section and does not publish a list of reportable coins, so ask your buyer what they report. For the current IRS rules on Forms 8300 and 1099-B, see <a href="/guides/how-to-know-when-gold-dealers-report-to-the-irs/">when gold dealers report to the IRS</a>.</p>

<h2>Tax on selling gold coins</h2>
<p>Tax depends on where you live. In the United Kingdom, HMRC's Capital Gains Manual (CG78305) says sovereigns minted in 1837 and later and Britannia gold coins are sterling currency and exempt from capital gains tax, while non-sterling coins such as <a href="/guides/how-to-buy-krugerrands/">Krugerrands</a> are chargeable assets. Gains on most other gold coins and bars can be taxable in the UK and in many other countries. Keep your purchase invoice, the sale invoice and a note of dates, because they set your gain or loss. Confirm the current rules with your tax authority or a tax adviser. Our guides to <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-uk/">capital gains tax on gold in the UK</a> and <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-us/">tax on selling gold in the US</a> set out the rates and how to report a sale. For where to sell in the UK, the identity checks and how to compare buyers, see <a href="/guides/how-to-sell-gold-in-the-uk/">how to sell gold in the UK</a>.</p>

<h2>Selling coins by post</h2>
<p>Many dealers buy by post. Before you ship, get the price locked in writing, check that the dealer's insured shipping covers the full value, photograph each coin and keep proof of posting. Ask what happens if the coins arrive and the dealer disputes the condition. For the wider checks that apply to any sale, read <a href="/guides/how-to-sell-gold-safely/">how to sell gold safely</a>, and see <a href="/guides/gold-premium-over-spot/">gold premium over spot</a> for how the gap between buy and sell prices works.</p>''',
      faqs=[("How much is a gold sovereign worth?", _sc_faq_sov()),
            ("Where is the best place to sell gold coins?", "For bullion coins, bullion dealers and mints that buy back usually pay closest to the gold value. For rare or proof coins, ask a specialist coin dealer or auction house. Compare at least three written quotes."),
            ("Do dealers pay spot price for gold coins?", "Dealers usually pay slightly below the spot value of the gold in a coin, because they need a margin to resell it. Compare each offer as a percentage of the gold value."),
            ("Are proof gold coins worth more when selling?", "Sometimes, but often not. Proof coins sell new at a large premium, and many buyers pay little more than the gold value for modern proofs. Rare older proofs can be different."),
            ("Do I pay tax when I sell gold coins?", "It depends on your country. UK residents pay no capital gains tax on Britannias and sovereigns. Gains on other coins may be taxable. Check with your tax authority.")],
      tools=[("/tools/gold-coin-melt-value/", "Gold Coin Melt Value"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/24k/", "24K gold price today"), ("/tools/gold-unit-converter/", "Unit Converter")],
      keyfigs=[("1 oz coin gold", "31.103 g"), ("Sovereign gold", "7.322 g"), ("US cash report", "Over $10,000")],
      howto=_sc_steps, date="2026-12-07", updated="2026-12-27", cat="howto",
      sources=[("IRS: Form 8300 and reporting cash payments of over $10,000", "https://www.irs.gov/businesses/small-businesses-self-employed/form-8300-and-reporting-cash-payments-of-over-10000"),
               ("IRS: Instructions for Form 1099-B (2026), Sales of precious metals", "https://www.irs.gov/pub/irs-prior/i1099b--2026.pdf"),
               ("The Royal Mint: Sell your precious metals (buyback prices and payment times)", "https://royalmint.com/invest/sell-your-precious-metals"),
               ("The Royal Mint: Buy back of bullion terms and conditions", "https://www.royalmint.com/terms/buy-back-of-bullion/"),
               ("CFTC: Customer Advisory, 10 Things to Ask Before Buying Physical Gold, Silver, or Other Metals", "https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/Metals10Things.html"),
               ("The Royal Mint: Britannia 2018 one ounce gold bullion coin (31.210 g, 999.9)", "https://www.royalmint.com/collect/archive/britannia-2018-one-ounce-gold-bullion-coin/"),
               ("HMRC Capital Gains Manual: CG78305 Foreign currency (sovereigns and Britannias)", "https://www.gov.uk/hmrc-internal-manuals/capital-gains-manual/cg78305")],
      corrections=[("2026-12-27", "The coins table, the text and the key figures gave the pure gold in 1 oz coins as 31.104 g. One troy ounce is 31.1034768 g (NIST Handbook 44), so the Maple Leaf, Krugerrand and American Eagle now read 31.103 g. The Britannia row now reads 31.207 g, from the Royal Mint figure of 31.210 g at 999.9 fineness."), ("2026-12-17", "The page said US dealers report sales of 1 oz Krugerrands, Maple Leafs and Mexican Onzas in lots of 25 or more on Form 1099-B. The IRS removed its example from the 2025 and 2026 instructions and lists no coins. The page now gives the corrected IRS rule: a sale is reportable only if the CFTC has approved a regulated futures contract for that form of gold and the quantity meets its minimum, with sales within 24 hours combined."),
                   ("2026-12-17", "The page said the US Federal Trade Commission explains that a seller can recover only part of a coin's premium at resale. We could not find that statement in the FTC guidance we opened, so the sentence no longer names the FTC.")])
