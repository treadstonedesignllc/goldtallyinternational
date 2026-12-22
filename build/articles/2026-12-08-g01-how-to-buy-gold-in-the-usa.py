_us_steps = [
    ("Decide what you want to hold", "Choose between bullion coins such as American Eagles and Buffalos, gold bars, jewellery, or a gold exchange traded product bought through a broker."),
    ("Find a dealer", "The US Mint does not sell bullion coins to the public. Buy them from a coin and precious metals dealer, which gets them through the Mint's authorized purchasers."),
    ("Check the dealer", "Look for complaints with your state attorney general or securities regulator, confirm the business address and how long it has traded, and ignore cold calls."),
    ("Compare the premium over spot", "Turn each quote into a percentage above the value of the gold the item contains, and ask for the dealer's buy back price."),
    ("Check sales tax in your state", "Some states exempt coins and bullion and others tax them. Ask the dealer what tax it will charge and confirm the rule with your state tax agency."),
    ("Pay by a traceable method", "Use a bank transfer or check. A dealer that receives more than $10,000 in cash must report it to the IRS on Form 8300."),
    ("Keep the invoice", "You need it to work out your gain when you sell, because the IRS taxes gains on gold coins and bullion as collectibles."),
]

guide("how-to-buy-gold-in-the-usa", "How to buy gold in the US: dealers, tax and IRAs", "Buying gold in the US",
      "How to buy gold in the US: where to buy Eagles and Buffalos, state sales tax, the 28% collectibles rate, IRA rules, dealer reporting and scam warnings.",
      "bill", 9, live("USD", "United States") + EX + f'''
<p><strong>To buy gold in the US, most people buy bullion coins or bars from a coin and precious metals dealer, because the US Mint does not sell its bullion coins directly to the public.</strong> Compare dealers on the premium over the gold value and on their buy back price, check your state's sales tax rule, and keep the invoice. The IRS taxes long term gains on gold coins and bullion as collectibles, at a maximum rate of 28%.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _us_steps)}</ol>

<h2>Where to buy gold in the US</h2>
<ul>
<li><strong>Coin and bullion dealers.</strong> According to the US Mint, it distributes its bullion coins through a network of authorized purchasers, which buy them in bulk and sell them on to wholesalers, local coin dealers and investors. The Mint tells buyers to find a local or national dealer that suits them, and it does not endorse any dealer.</li>
<li><strong>Online dealers.</strong> Publish live prices for coins and bars and ship insured parcels. Check the business address, delivery terms and buy back policy first. See <a href="/guides/how-to-buy-gold-online-safely/">how to buy gold online safely</a>.</li>
<li><strong>Banks and brokers.</strong> Some sell coins or hold metal for customers, but not all do. Ask your own bank what it offers and what it charges.</li>
<li><strong>Gold exchange traded products.</strong> Shares that track the gold price, bought through a brokerage account. You own a share in a fund, not a coin. Read the prospectus for fees and tax treatment, and see <a href="/guides/gold-etfs-explained/">gold ETFs explained</a>.</li>
<li><strong>Jewellers.</strong> Price jewellery on its gold content plus design and labor costs, so it usually costs more per gram of gold than bullion.</li>
</ul>

<h2>American Eagle and Buffalo coins: the specifications</h2>
<p>The US Mint makes two gold bullion coins. The American Eagle is 22 karat gold, an alloy of 91.67% gold, 3% silver and copper, and comes in four sizes. The American Buffalo is 24 karat gold of .9999 fineness and comes in one size. Both are legal tender, but the face value is far below the value of the gold.</p>
{tbl(["Coin", "Face value", "Gold content", "Total weight", "Fineness"], [
    ["American Eagle 1 oz", "$50", "1 troy oz", "33.931 g", "22K (91.67%)"],
    ["American Eagle 1/2 oz", "$25", "0.5 troy oz", "16.966 g", "22K (91.67%)"],
    ["American Eagle 1/4 oz", "$10", "0.25 troy oz", "8.483 g", "22K (91.67%)"],
    ["American Eagle 1/10 oz", "$5", "0.1 troy oz", "3.393 g", "22K (91.67%)"],
    ["American Buffalo 1 oz", "$50", "1 troy oz", "31.108 g", "24K (.9999)"],
], "US Mint gold bullion coin specifications")}
<p>Figures are from the US Mint's coin pages. An Eagle weighs more than one ounce because of its silver and copper, but it contains the same one troy ounce of gold as a Buffalo. A troy ounce is 31.1035 g; see <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> and <a href="/guides/troy-ounce-vs-ounce/">troy ounce vs ounce</a>. For other coins, read our <a href="/guides/how-to-buy-gold-coins/">bullion coins guide</a>.</p>

<h2>Comparing prices</h2>
<p>A 1 oz Eagle or Buffalo contains 31.1035 g of pure gold, worth {money(OZT * g(24, "USD"), "USD")} at our example price. If a dealer asks {money(OZT * g(24, "USD") * 1.05, "USD")}, the premium is 5%. Fractional coins can carry a higher premium per ounce, so compare them per ounce of gold. Ask what the dealer would pay to buy the same coin back that day, because the gap between the two prices is your round trip cost. Our guide to the <a href="/guides/gold-premium-over-spot/">premium over spot</a> shows the method, the <a href="/tools/gold-value-calculator/">gold value calculator</a> does the arithmetic, and the <a href="/gold-price/usd/">gold price in US dollars</a> page gives today's rate.</p>

<h2>Sales tax on gold varies by state</h2>
<p>There is no federal sales tax, and each state sets its own rule on coins and bullion. Two examples:</p>
<ul>
<li><strong>Texas:</strong> under Texas Comptroller rule 34 TAC 3.336, sales of gold, silver and numismatic coins and of gold, silver and platinum bullion have been exempt from sales and use tax since 1 October 2013. The exemption does not cover jewellery.</li>
<li><strong>California:</strong> under CDTFA Regulation 1599, sales of bullion and numismatic coins are exempt only when they are sales in bulk, which from 1 July 2023 means a total market value of $2,000 or more in one transaction, as defined in the regulation. The threshold was $1,500 for sales from 1 January 2009 until 1 July 2023. Smaller sales can be taxable.</li>
</ul>
<p>Other states have their own rules and thresholds. Before you buy, check your state tax agency's website and ask the dealer which tax it will charge.</p>

<h2>Federal tax when you sell</h2>
<p>According to IRS Topic 409, net capital gains from selling collectibles, such as coins, are taxed at a maximum rate of 28%, and a gain is long term if you held the asset for more than one year. IRS Publication 550 lists metals such as gold, silver and platinum bullion, and coins, among collectibles. It adds that collectibles gain can include gain on selling an interest in a partnership, S corporation or trust that holds collectibles, so if you hold a gold fund, check its prospectus for how gains are taxed. Keep your invoices to prove your cost. The IRS updates its topics each year, so confirm the current rules or ask a tax professional.</p>

<h2>Gold in an IRA</h2>
<p>The IRS says the restrictions on collectibles also apply to IRAs. There is an exception for certain gold, silver and platinum coins described in 31 USC 5112, for coins issued under the laws of any state, and for certain bullion, but only if a bank or an approved non bank trustee keeps physical possession of it. The CFTC warns that some sellers push overpriced rare or collectible coins into self directed IRAs, where they are not allowed. Speak to a licensed adviser before you move retirement money into metal.</p>

<h2>What dealers report to the IRS</h2>
{tbl(["Form", "When it applies", "Source"], [
    ["Form 8300", "A business receives more than $10,000 in cash in one transaction or in related transactions", "IRS, About Form 8300"],
    ["Form 1099-B", "A broker buys precious metals from you in a form and quantity approved for a regulated futures contract; sales to one customer in 24 hours are added together", "IRS, Instructions for Form 1099-B"],
], "US dealer reporting on gold transactions")}
<p>Form 8300 must be filed by the 15th day after the cash is received, and the business must send you a statement by 31 January of the next year. For Form 1099-B, the IRS says sales in a form the CFTC has not approved for futures trading, or below the minimum contract quantity, are not reportable. A sale not reported on a 1099-B is still taxable. Our guide <a href="/guides/how-to-know-when-gold-dealers-report-to-the-irs/">do gold dealers report to the IRS</a> covers the 24 hour rule and your own reporting duty.</p>

<p>Gold bought on a trip abroad is not a cash transaction for these reports, but it is goods for US customs: it counts towards the $800 personal exemption, and above it pays a 3% flat rate and then 5.5% on most gold jewellery. <a href="/guides/bringing-gold-to-the-usa/">Bringing gold to the USA</a> explains the exemption, family pooling and why gold bars are not FinCEN 105 items.</p>

<h2>How to avoid gold scams</h2>
<p>The CFTC's customer advisory on buying physical metals lists the main warning signs. Do not respond to unsolicited calls or emails. Check a dealer for complaints with your state attorney general or securities regulator. Know the spot price and compare it with what you are paying. Get every fee, commission and the buy back price in writing before you pay. Be wary of coins sold as rare or semi numismatic, which the CFTC says are often overpriced. For more checks, read <a href="/guides/how-to-spot-fake-gold-bars/">how to spot fake gold bars</a>.</p>
<p>Our guide to <a href="/guides/how-to-hold-gold-in-an-ira/">gold IRA rules</a> covers which coins and bullion qualify and why a trustee must hold them. For holding periods, cost basis and how to report a sale, see <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-us/">how to pay tax on selling gold in the US</a>.</p>''',
      faqs=[("Can you buy gold directly from the US Mint?", "Not bullion coins. The US Mint sells its gold bullion coins through authorized purchasers, so the public buys American Eagles and Buffalos from coin and precious metals dealers."),
            ("Is there sales tax on gold in the US?", "It depends on the state. Texas exempts gold coins and bullion, while California exempts bullion and coins only in sales of $2,000 or more in one transaction. Check your state tax agency."),
            ("How is gold taxed when you sell it in the US?", "The IRS treats gold coins and bullion as collectibles. Net long term gains on collectibles are taxed at a maximum rate of 28%, according to IRS Topic 409."),
            ("Do gold dealers report purchases to the IRS?", "A dealer that receives more than $10,000 in cash must file Form 8300. A dealer that buys certain precious metals from you in futures contract quantities may report the sale on Form 1099-B."),
            ("Can I hold gold in an IRA?", "The IRS applies the collectibles restrictions to IRAs, with exceptions for certain gold, silver and platinum coins described in 31 USC 5112 and for certain bullion held by a bank or approved non bank trustee. The CFTC warns that collectible coins cannot be held in a self directed IRA.")],
      tools=[("/gold-price/usd/", "Gold price in US dollars"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/gold-unit-converter/", "Gold Unit Converter")],
      keyfigs=[("American Buffalo fineness", ".9999"), ("Max collectibles tax rate", "28%"), ("Form 8300 cash threshold", "over $10,000")],
      howto=_us_steps, date="2026-12-08", updated="2026-12-16", cat="howto",
      sources=[("IRS: Topic no. 409, Capital gains and losses (collectibles taxed at a maximum 28%; long term means held more than one year)", "https://www.irs.gov/taxtopics/tc409"),
               ("IRS: About Form 8300, Report of Cash Payments Over $10,000 Received in a Trade or Business", "https://www.irs.gov/form8300"),
               ("United States Mint: Bullion coins (sold through authorized purchasers, not directly to the public)", "https://www.usmint.gov/coin-programs/bullion-coins/"),
               ("Texas Administrative Code: 34 TAC 3.336, Currency, certain coins, and gold, silver, and platinum bullion (exempt from 1 October 2013; jewellery not exempt)", "https://www.law.cornell.edu/regulations/texas/34-Tex-Admin-Code-SS-3-336"),
               ("CDTFA: Regulation 1599, Coins, medals, medallions, bullion and stamps (sales in bulk of $2,000 or more from 1 July 2023)", "https://cdtfa.ca.gov/lawguides/vol1/sutr/1599.html")])
