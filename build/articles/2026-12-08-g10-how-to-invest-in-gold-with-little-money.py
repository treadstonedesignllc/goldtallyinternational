_sm_steps = [
    ("Set your amount", "Decide how much you can put aside without touching money for bills and emergencies. Gold pays no interest, so the result depends only on the price and your costs."),
    ("Compare the cost per gram", "For any small bar or coin, divide the full price, including delivery, by the grams of pure gold it contains."),
    ("Look at fractional coins", "Coins such as the 1/10 oz American Gold Eagle or Britannia contain 3.11 g of gold and are made by national mints."),
    ("Check gold ETF costs", "If you use a broker, compare the fund's yearly expense ratio and the broker's dealing charge."),
    ("Check who regulates any app or plan", "Find out which authority supervises the provider, who holds the gold, and whether you can take delivery or sell back."),
    ("Record each purchase", "Keep the date, grams, price and fees so you can see your real cost per gram."),
]

_cur = [(1, 0.15), (2.5, 0.10), (5, 0.07), (10, 0.05), (OZT, 0.03)]
_rows = [[("1 oz (31.10 g)" if _w == OZT else f"{_w:g} g"), f"{_p * 100:.0f}%", money(_w * g(24) * (1 + _p)), money(g(24) * (1 + _p))] for _w, _p in _cur]
_coin = money(0.1 * OZT * g(24))

guide("how-to-invest-in-gold-with-little-money", "How to invest in gold with little money: costs compared", "Investing in gold with a small amount",
      "How to invest in gold with a small amount: small bars, 1/10 oz coins, gold ETFs and digital gold compared on cost per gram, fees, regulation and risks.",
      "bill", 9, live("USD", "US dollar") + EX + f'''
<p><strong>You can invest in gold with a small amount through small bars of 1 g to 5 g, fractional coins such as 1/10 oz, a single unit of a gold exchange traded fund (ETF), or a regulated savings or digital gold plan.</strong> The smaller the piece of physical gold, the higher the premium you pay per gram, while ETFs cost a yearly fee instead. Compare each route on its full cost per gram, who regulates it, and how easily you can sell.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _sm_steps)}</ol>

<h2>Small gold bars: why 1 g costs more per gram</h2>
<p>Refiners make 1 g, 2.5 g and 5 g bars, often sealed in a card with an assay certificate. Making, packing and shipping costs do not shrink in line with the weight, so they make up a much larger share of a 1 g bar's price. Dealers also add their margin. The result is a higher premium over the gold value on smaller bars.</p>
<p>The table shows the effect using <strong>example premiums</strong>, chosen to illustrate the pattern. They are not quotes from any dealer, and real premiums vary by brand, dealer and market.</p>
{tbl(["Bar size", "Example premium", "Example price", "Cost per gram"], _rows, "Example cost per gram of small gold bars at our example price")}
<p>At our example price, gold is worth {money(g(24))} per gram before any premium. In this illustration, a buyer of a 1 g bar pays about {money(g(24) * 0.12)} more per gram than a buyer of a 1 oz bar. A dealer's buy back price may not include that premium, so ask for it before you buy. Our guide to the <a href="/guides/gold-premium-over-spot/">premium over spot</a> shows how to work it out from a real quote, and <a href="/guides/how-to-buy-gold-bars/">how to buy gold bars</a> covers certificates and packaging.</p>

<h2>Fractional gold coins</h2>
<p>National mints make bullion coins in fractions of an ounce. The two below each contain 0.1 troy oz, or 3.11 g, of pure gold, worth {_coin} at our example price before the premium.</p>
{tbl(["Coin", "Gold content", "Fineness", "Gross weight", "Diameter", "Face value"], [
    ["American Gold Eagle 1/10 oz (US Mint)", "0.1000 troy oz", "91.67% (22K)", "3.393 g", "16.50 mm", "$5"],
    ["Britannia 1/10 oz (Royal Mint)", "0.10 troy oz", "999.9", "Not listed by the mint", "16.50 mm", "£10"],
], "1/10 oz gold coin specifications")}
<p>Specifications are from the US Mint and the Royal Mint. The Gold Eagle is 22K, so it weighs more than 0.1 oz in total because of the silver and copper alloy, but the gold content is the same. Fractional coins carry higher premiums per gram than 1 oz coins for the same reason as small bars. See <a href="/guides/how-to-buy-gold-coins/">how to buy gold coins</a> for the full range of sizes, and <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> for the troy ounce in grams.</p>

<h2>Gold ETFs: one unit at a time</h2>
<p>A gold ETF is a fund listed on a stock exchange that holds gold bars in a vault. You buy units through a broker, so the smallest purchase is usually one unit, and some brokers allow fractions of a unit. You pay a yearly expense ratio, taken from the fund, plus any broker charge.</p>
{tbl(["Fund", "Expense ratio", "Value of one unit (NAV, 4 Dec 2026)", "Yearly fee on $500"], [
    ["SPDR Gold Shares (GLD)", "0.40%", "$341.30", "$2.00"],
    ["iShares Gold Trust (IAU)", "0.25%", "$69.9952", "$1.25"],
], "Expense ratios of two large gold ETFs, from the issuers' fund pages")}
<p>The expense ratios and net asset values are from State Street's page for GLD and BlackRock's page for IAU. Unit values change every trading day and fees can change, so check the fund page before you buy. An ETF gives you exposure to the gold price, not a bar you can hold. Read <a href="/guides/gold-etfs-explained/">gold ETFs explained</a> for how creation, custody and tracking work.</p>

<h2>Savings plans and digital gold</h2>
<p>Banks, mints, refiners and apps offer accounts where you buy fractions of a gram that are stored for you. Before you use one, find out:</p>
<ul>
<li><strong>Who regulates it.</strong> Some plans fall under a securities or banking regulator, others under no financial regulator at all.</li>
<li><strong>Who holds the gold.</strong> Ask whether it is allocated to you in a named vault or is only a claim on the provider.</li>
<li><strong>The spread and fees.</strong> The gap between buy and sell prices, plus any storage charge, is your cost.</li>
<li><strong>How you exit.</strong> Check whether you can sell at any time, at what price, and whether you can take delivery.</li>
</ul>
<p>Regulators have warned about this gap. On 8 November 2025, the <a href="https://www.sebi.gov.in/media-and-notifications/press-releases/nov-2025/caution-to-public-regarding-dealing-in-digital-gold-_97676.html">Securities and Exchange Board of India (SEBI)</a> cautioned that digital gold and e-gold products sold on online platforms are neither notified as securities nor regulated as commodity derivatives, sit outside its oversight, and may expose investors to counterparty and operational risks. It pointed to regulated alternatives: gold ETFs, electronic gold receipts and exchange traded commodity derivatives. Investors who already hold RBI sovereign gold bonds can read <a href="/guides/how-to-redeem-sovereign-gold-bonds/">how SGB redemption works</a>. Rules differ by country, so check your own regulator's register. Our <a href="/guides/how-to-buy-gold-online-safely/">guide to buying gold online safely</a> lists further checks.</p>
<p>If you want to put in a fixed sum every month, <a href="/guides/how-to-start-a-gold-savings-plan/">how to start a gold savings plan</a> covers setting the amount, automating it and tracking it. If a jeweller offers you a monthly plan, <a href="/guides/how-to-buy-gold-in-instalments/">jewellery gold schemes explained</a> sets out how they work and what happens if you stop paying. The <a href="/tools/gold-savings-planner/">gold savings planner</a> shows how many grams a monthly sum buys at today's price.</p>

<h2>Costs compared</h2>
{tbl(["Route", "Smallest typical amount", "Main costs", "Who oversees it"], [
    ["1 g to 5 g bar", "One bar", "High premium per gram, delivery, storage", "Consumer and trading law; refiner standards"],
    ["1/10 oz coin", "One coin (3.11 g of gold)", "Premium higher than 1 oz coins", "Issued by a national mint; sold by dealers"],
    ["Gold ETF", "One unit, or a fraction at some brokers", "Yearly expense ratio, broker charge", "Securities regulator where listed"],
    ["Bank or mint savings plan", "Set by the provider", "Spread, storage fee", "Depends on the provider and country"],
    ["Digital gold app", "Often a very small sum", "Spread, storage fee, counterparty risk", "May be unregulated; check"],
], "Ways to invest a small amount in gold")}
<p>Use the <a href="/tools/gold-value-calculator/">gold value calculator</a> to check the gold content of any bar or coin, and the <a href="/gold-price/usd/">gold price in US dollars</a> page for today's rate per gram and ounce. Our wider guide on <a href="/guides/how-to-invest-in-gold/">how to invest in gold</a> compares the routes for larger sums.</p>
<p>The gold price can fall as well as rise, and gold pays no income. This guide describes options and does not recommend any product or provider. For a personal decision, speak to a licensed financial adviser.</p>''',
      faqs=[("Can I invest in gold with a small amount of money?", "Yes. Small bars from 1 g, fractional coins such as 1/10 oz, single units of a gold ETF, and gold savings plans all accept small sums. Costs per gram differ widely between them."),
            ("Why is a 1 gram gold bar more expensive per gram?", "Making, packing and selling a bar costs roughly the same whatever its weight, so those costs are a larger share of a small bar's price. That shows up as a higher premium over the gold value."),
            ("How much gold is in a 1/10 oz gold coin?", "A 1/10 oz bullion coin such as the American Gold Eagle or the Britannia contains 0.1 troy oz of pure gold, which is 3.11 grams."),
            ("What is the cheapest way to own a little gold?", "It depends on the amount and how long you hold it. Gold ETFs charge a yearly fee, such as 0.25% for IAU and 0.40% for GLD according to their issuers, while small bars and coins carry a one off premium that is higher on smaller pieces."),
            ("Is digital gold regulated?", "It depends on the country and provider. In India, SEBI said in November 2025 that digital gold sold on online platforms is outside its oversight. Check your own regulator before using any app.")],
      tools=[("/tools/gold-savings-planner/", "Gold Savings Planner"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/usd/", "Gold price in US dollars")],
      keyfigs=[("1/10 oz coin", "3.11 g of gold"), ("GLD expense ratio", "0.40%"), ("IAU expense ratio", "0.25%")],
      sources=[("The Royal Mint, Britannia 2024 1/10 oz gold bullion coin specifications", "https://royalmint.com/invest/bullion/bullion-coins/gold-coins/britannia-2024-tenth-oz-gold-bullion-coin"),
               ("SEBI, Caution to public regarding dealing in Digital Gold, PR No. 70/2025, 8 November 2025", "https://www.sebi.gov.in/media-and-notifications/press-releases/nov-2025/caution-to-public-regarding-dealing-in-digital-gold-_97676.html")],
      howto=_sm_steps, date="2026-12-08", updated="2026-12-15", cat="howto")
