_au_steps = [
    ("Decide what you want to hold", "Choose between investment bars, bullion coins such as the Kangaroo, jewellery, or a gold exchange traded product listed on the ASX."),
    ("Check the GST position", "Investment gold of at least 99.5% fineness is not subject to GST when you buy it. Jewellery, proof coins and collector coins carry GST."),
    ("Choose a seller", "Buy from the Perth Mint, an established bullion dealer, a jeweller, or through a broker for listed products. Check the business details and its buy back prices."),
    ("Compare the premium over spot", "Convert each quote into a percentage above the value of the gold it contains, using the day's price in Australian dollars."),
    ("Pay by a traceable method", "Bank transfer or card leaves a record. Dealers must identify customers and report cash transactions of A$10,000 or more to AUSTRAC."),
    ("Check the offer is genuine", "ASIC has warned about unlicensed schemes selling digital gold vaults with referral payments. Report suspicious offers to ASIC."),
    ("Keep your invoice", "You will need the purchase price and date to work out any capital gain when you sell."),
]

guide("how-to-buy-gold-in-australia", "How to Buy Gold in Australia: Where to Buy, GST and CGT", "Buying gold in Australia",
      "Where to buy gold in Australia (Perth Mint, bullion dealers, jewellers, ASX), when GST applies, CGT on gains, AUSTRAC ID and cash rules, and scams.",
      "mark", 9, live("AUD", "Australia") + EX + f'''
<p><strong>In Australia, gold bars and bullion coins of at least 99.5% fineness count as precious metal for GST, so you pay no GST when you buy them, while gold jewellery carries the standard 10% GST.</strong> You can buy from the Perth Mint, which is owned by the Government of Western Australia, from bullion dealers and jewellers, or through a broker for gold products listed on the ASX. Gains when you sell can be subject to capital gains tax, so keep every invoice.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _au_steps)}</ol>

<h2>GST on gold in Australia</h2>
<p>The GST Act treats "precious metal" differently from other goods. According to the ATO's ruling GSTR 2003/10, precious metal includes gold in an investment form of at least 99.5% fineness. The ruling explains how the two rules work:</p>
<ul>
<li><strong>First supply after refining:</strong> the first sale of precious metal after it is refined, by the refiner, can be GST free under section 38-385.</li>
<li><strong>Later supplies:</strong> every later sale of precious metal is input taxed under section 40-100. The seller charges no GST on the sale, so a dealer selling you a bar does not add GST.</li>
</ul>
<p>The ruling says gold is in an investment form if it is a bar, wafer or coin that could be traded on the international bullion market, carries a mark that identifies and guarantees its fineness, and usually trades at a price set by reference to the spot price. Bullion coins of the required fineness qualify. Proof coins and other collector coins do not, because their price depends on finish, rarity or condition as well as the gold, so GST applies to them in the normal way. Jewellery is not precious metal either, and is sold with GST at the standard rate of 10%.</p>
{tbl(["Item", "GST when you buy", "Why"], [
    ["Gold bar or wafer, 99.5% fine or more", "None (input taxed)", "Precious metal in an investment form"],
    ["Bullion coin, 99.5% fine or more", "None (input taxed)", "Precious metal in an investment form"],
    ["Proof or collector coin", "10% GST", "Priced on finish and rarity, not only gold content"],
    ["Gold jewellery", "10% GST", "Not precious metal under the GST Act"],
], "GST on common gold purchases in Australia, based on ATO ruling GSTR 2003/10")}
<p>GST rules can change and individual products can be borderline. Confirm the treatment of a specific item with the ATO or a tax adviser. Our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page lists standard purities such as 999.9 and 995. New Zealand draws its GST line at the same 99.5% fineness, as our guide on <a href="/guides/how-to-buy-gold-in-new-zealand/">how to buy gold in New Zealand</a> explains.</p>

<h2>The Perth Mint and the Kangaroo coin</h2>
<p>The Perth Mint is owned by the Government of Western Australia and run by Gold Corporation. According to the Perth Mint, the government guarantees Gold Corporation's liabilities under the Gold Corporation Act 1987. It sells bullion coins and bars directly, and many dealers stock its products. It also runs the Perth Mint Certificate Program, in which the mint stores metal for you and approved distributors handle purchases and sales; see <a href="/guides/how-to-sell-a-gold-certificate/">how to sell a gold certificate</a> for the fees and steps.</p>
<p>The Perth Mint gives these specifications for its 2026 1 oz gold Kangaroo bullion coin:</p>
{tbl(["Specification", "1 oz gold Kangaroo (2026)"], [
    ["Gold content", "1 troy ounce"],
    ["Fineness", "99.99%"],
    ["Minimum gross weight", "31.107 g"],
    ["Maximum diameter", "32.60 mm"],
    ["Face value", "A$100"],
    ["Legal tender", "Australia"],
], "Perth Mint 1 oz gold Kangaroo specifications")}
<p>The face value is far below the value of the gold, so the coin trades on its gold content. Check any coin you buy from a third party against these figures with our guide on <a href="/guides/how-to-spot-fake-gold-coins/">how to spot fake gold coins</a>. Our <a href="/guides/how-to-buy-gold-coins/">bullion coins guide</a> compares the Kangaroo with other coins, and <a href="/guides/how-to-buy-gold-bars/">how to buy gold bars</a> covers bar sizes and brands.</p>

<h2>Gold on the ASX</h2>
<p>Several exchange traded products that track the gold price are listed on the ASX. ASIC's Moneysmart site explains that most investors buy and sell ETF units through a stockbroker or investment platform, that brokerage and management fees reduce returns, and that trades settle two business days later. Physically backed products hold the asset; synthetic products use derivatives and carry the extra risk that the counterparty fails. Read each product disclosure statement to see whether the gold is held in a vault, where, and in whose name. <a href="/guides/gold-etfs-explained/">Gold ETFs explained</a> covers the costs in more detail.</p>

<h2>Capital gains tax on gold</h2>
<p>Gold is a CGT asset, so a gain when you sell can be taxable. The ATO's capital gains tax guide lists jewellery and coins or medallions kept mainly for personal use or enjoyment as collectables. Two rules apply to collectables:</p>
<ul>
<li>A gain or loss on a collectable you acquired for A$500 or less is disregarded.</li>
<li>A capital loss on a collectable can only reduce capital gains on collectables.</li>
</ul>
<p>The same guide explains that individuals who own a CGT asset for at least 12 months can usually apply the 50% CGT discount, with limits for foreign and temporary residents. Whether a particular bar or coin is treated as a collectable or as an investment asset depends on your facts, so check with the ATO or a registered tax agent, and keep the invoice showing the price and date.</p>

<h2>AUSTRAC rules on cash and identity</h2>
<p>Bullion dealers are covered by Australia's anti money laundering law. AUSTRAC guidance for the bullion sector, last updated on 25 March 2026, refers to a A$5,000 customer identification threshold and a A$10,000 transaction reporting threshold. A threshold transaction report must be sent to AUSTRAC for a transfer of physical cash of A$10,000 or more, or the foreign currency equivalent, within 10 business days. Splitting a payment to stay under these amounts can itself be reported as suspicious.</p>
<p>Under the 2024 reforms to the AML/CTF Act, AUSTRAC says dealers in precious metals, stones and products, including jewellers, must comply from 1 July 2026 when they buy or sell for A$10,000 or more paid in cash, virtual assets or a mix of the two. Expect to show identification for large purchases, and pay by bank transfer or card so there is a record.</p>

<h2>Where to buy gold in Australia</h2>
<ul>
<li><strong>The Perth Mint.</strong> Sells its own bullion coins and bars.</li>
<li><strong>Bullion dealers.</strong> Publish buy and sell prices for coins and bars. Check the ABN, the physical address, how long the business has traded, and its delivery and storage terms. Our guide on <a href="/guides/how-to-store-gold-safely/">how to store gold safely</a> compares a home safe, a bank box and a vault.</li>
<li><strong>Jewellers.</strong> Sell jewellery priced on gold content plus making costs and 10% GST. See <a href="/guides/how-jewellery-prices-are-calculated/">how jewellery prices are calculated</a>.</li>
<li><strong>Brokers.</strong> Give access to ASX listed gold products.</li>
</ul>

<h2>Comparing prices</h2>
<p>A 1 oz coin contains 31.1035 g of pure gold, worth {money(OZT * g(24, "AUD"), "AUD")} at our example price. If a dealer charges {money(OZT * g(24, "AUD") * 1.04, "AUD")}, the premium is 4%. A 100 g bar of 99.99% gold contains gold worth {money(100 * g(24, "AUD") * 0.9999, "AUD")} at the same example price. Compare sellers on the premium and on their buy back price, because the gap between them is your round trip cost. Our guide to the <a href="/guides/gold-premium-over-spot/">premium over spot</a> shows the method, the <a href="/tools/gold-value-calculator/">gold value calculator</a> works it out for any weight, and the <a href="/gold-price/aud/">gold price in Australian dollars</a> page gives today's rate per gram and ounce.</p>
<p>Australia's central bank holds gold too. In December 2026 the Reserve Bank of Australia said it had sold around 36 tonnes, a little under half of its 80 tonnes, to cut gold's share of its reserves. Our page on <a href="/guides/reserve-bank-of-australia-gold-sale/">the Reserve Bank of Australia's gold sale</a> sets out what it sold and why.</p>

<h2>Scams to watch for</h2>
<p>In September 2024 ASIC warned consumers about unlicensed entities promoting digital gold vaults that offer passive income or payments for recruiting new investors. ASIC said many of these entities are based overseas, so recourse may be limited, and that some returns may be paid from new investors' money. Treat any gold offer that promises a fixed return or pays for referrals with caution, report suspicious offers to ASIC, and read <a href="/guides/how-to-buy-gold-online-safely/">how to buy gold online safely</a> before paying an online seller. For personal investment decisions, speak to a licensed financial adviser.</p>''',
      faqs=[("Where can I buy gold in Australia?", "You can buy bullion coins and bars from the Perth Mint or from bullion dealers, jewellery from jewellers, and ASX listed gold products through a stockbroker or investment platform. Compare the premium over spot and the buy back price, and check the dealer's ABN and address before you pay."),
            ("Is there GST on gold bullion in Australia?", "No GST is charged on gold bars and bullion coins of at least 99.5% fineness in an investment form, because the ATO treats later sales of precious metal as input taxed. Jewellery, proof coins and collector coins carry 10% GST."),
            ("Do I pay capital gains tax on gold in Australia?", "A gain on selling gold can be subject to capital gains tax. Individuals who hold a CGT asset for at least 12 months can usually apply the 50% discount, and special rules apply to collectables such as jewellery and coins kept for personal enjoyment."),
            ("Who owns the Perth Mint?", "The Perth Mint is owned by the Government of Western Australia and run by Gold Corporation, whose liabilities are guaranteed by the state under the Gold Corporation Act 1987."),
            ("Do I need ID to buy gold in Australia?", "Bullion dealers must identify customers above set thresholds, and must report cash transactions of A$10,000 or more to AUSTRAC. AUSTRAC guidance for the bullion sector also refers to a A$5,000 customer identification threshold.")],
      tools=[("/gold-price/aud/", "Gold price in Australian dollars"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/gold-unit-converter/", "Gold Unit Converter")],
      keyfigs=[("GST free bullion fineness", "99.5% or more"), ("GST on jewellery", "10%"), ("AUSTRAC cash report", "A$10,000 or more")],
      sources=[("Australian Taxation Office: GSTR 2003/10, What is 'precious metal' for the purposes of GST?", "https://www.ato.gov.au/law/view/pdf/pbr/gstr2003-010.pdf"),
               ("AUSTRAC: Reporting transactions of $10,000 and over, threshold transaction reports (TTRs)", "https://www.austrac.gov.au/business/core-guidance/reporting/reporting-transactions-10000-and-over-threshold-transaction-reports-ttrs")],
      howto=_au_steps, date="2026-12-08", updated="2026-12-14", cat="howto")
