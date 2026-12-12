_srows = [[money(_m), f"{_m / g(24):.3f} g", f"{_m * 12 / g(24):.2f} g", f"{_m * 12 / g(22):.2f} g"] for _m in (25, 50, 100, 250, 500)]

guide("how-to-start-a-gold-savings-plan", "How to Start a Gold Savings Plan: Monthly Amounts and Costs", "Gold savings plan",
      "How to start a gold savings plan: what US$25 to US$500 a month buys in grams, five ways to hold the gold compared, the costs that matter and how to track it.",
      "zakat", 8, EX + f'''
<p><strong>A gold savings plan means putting a fixed amount into gold at regular intervals, for example every month, rather than buying all at once.</strong> You can do it by buying small bars or coins, through a regulated gold fund or ETF, or through an accumulation plan with a bank, mint or jeweller. The key choices are the amount, the product, and the costs, which matter more on small, frequent purchases.</p>

<h2>How regular buying works</h2>
<p>When you invest the same amount each month, you buy more grams when the price is lower and fewer when it is higher. The World Gold Council describes regular gold savings plans as periodic purchases, for example weekly or monthly, with low minimum amounts, and says the cost average effect leaves the investor less exposed to short term price fluctuations. It does not remove the risk that the gold price falls over your saving period.</p>

<h2>What a monthly amount buys</h2>
<p>At the example price, and before any costs, this is how much gold different monthly amounts would buy. For today's rates, see the <a href="/gold-price/24k/">24K gold price</a> and the <a href="/gold-price/22k/">22K gold price</a> per gram.</p>
{tbl(["Monthly amount", "24K per month", "24K per year", "22K per year"], _srows, "Gold bought by monthly saving at the example price")}
<p>Enter your own amount, currency and period in the <a href="/tools/gold-savings-planner/">gold savings planner</a>. It uses today's price and shows the total grams and value.</p>

<h2>Step 1: set the amount and the goal</h2>
<p>Decide what you can set aside each month without touching money for bills and emergencies. A goal helps: a weight of gold for a wedding, a sum for zakat planning, or a share of your savings. Gold pays no interest, so the plan's result depends only on the gold price and your costs. If the goal is a share of your savings, <a href="/guides/how-to-diversify-with-gold/">how much gold in a portfolio</a> summarises what published research says about that share.</p>

<h2>Step 2: choose how you will hold it</h2>
{tbl(["Route", "Good for", "Watch out for"], [
    ["Small bars or coins", "Holding the metal yourself", "High premiums on very small items; storage"],
    ["Gold ETF or gold fund", "Small regular amounts through a broker or fund", "Yearly fees; broker charges"],
    ["Bank or mint accumulation plan", "Buying fractions stored for you", "Storage fees; allocated or not"],
    ["Jeweller savings scheme", "Saving towards a jewellery purchase", "Making charges; terms if you leave early"],
    ["Digital gold app", "Very small amounts", "Regulation; spreads; who holds the gold"]], "Ways to run a gold savings plan")}
<p>Accumulation plans run by banks are long established. In China, ICBC launched a gold accumulation plan with the World Gold Council in December 2010, with a minimum of RMB 200 a month or 1 gram a day, and customers could convert their holding to cash or exchange it for physical gold at designated branches. Terms vary by provider, so read the current plan rules.</p>
<p>Our guides on <a href="/guides/how-to-invest-in-gold/">how to invest in gold</a> and <a href="/guides/gold-etfs-explained/">gold ETFs</a> compare these routes in detail.</p>

<h2>Step 3: keep the costs down</h2>
<ul>
<li><strong>Buy physical gold less often, in larger pieces.</strong> Saving cash monthly and buying a 10 g bar every few months usually costs less per gram than buying a 1 g bar each month. <a href="/guides/how-to-invest-in-gold-with-little-money/">Investing in gold with little money</a> compares the cost per gram of small bars, fractional coins and fund units.</li>
<li><strong>Check fees on funds and apps.</strong> A yearly fee and a spread on every purchase both reduce what you end up with. For bars and coins, compare the <a href="/guides/gold-premium-over-spot/">premium over spot</a> per gram.</li>
<li><strong>Read jeweller scheme terms.</strong> Some schemes let you buy jewellery at the end of the plan, but making charges and tax still apply. See <a href="/guides/gold-making-charges-explained/">making charges explained</a>.</li>
<li><strong>Use regulated products.</strong> In India, for example, SEBI has warned that digital gold sold on apps sits outside its oversight. Read <a href="/guides/how-to-buy-gold-online-safely/">buying gold online safely</a>.</li>
</ul>

<h2>Step 4: automate it</h2>
<p>Many funds, brokers and plans allow a standing monthly payment. Automating the plan removes the temptation to time the market and keeps the habit going.</p>

<h2>Step 5: track and review</h2>
<p>Record each purchase with the date, grams, price paid and fees. Review once or twice a year: total grams, total cost and current value. The <a href="/my-gold/">My Gold Vault</a> tool can hold your list and show the value at today's price, and the <a href="/gold-price/">live gold price</a> page shows the current rate in your currency.</p>

<h2>Zakat and tax</h2>
<p>Gold savings may count towards zakat once they reach the nisab. Our <a href="/tools/zakat-on-gold-calculator/">zakat calculator</a> shows how. Tax on gains from gold differs by country and product, so check your local rules.</p>
<p>If you are considering a jeweller's monthly scheme, our guide to <a href="/guides/how-to-buy-gold-in-instalments/">jewellery gold schemes</a> explains how they work, the 365 day guidance in India and what happens if you stop paying.</p>''',
      faqs=[("Can I save in gold monthly?", "Yes. You can buy small bars or coins, invest monthly in a regulated gold fund or ETF, or join an accumulation plan with a bank, mint or jeweller."),
            ("How much gold can I buy with a small monthly amount?", "Divide the amount by the price per gram, then allow for costs. The gold savings planner does this with today's price."),
            ("Is it cheaper to buy gold monthly or all at once?", "Costs depend on the route. With physical gold, fewer larger purchases usually cost less per gram. Regular buying spreads purchases across different prices."),
            ("What is a gold accumulation plan?", "A plan run by a bank, mint or dealer that buys gold for you with a fixed amount each day, week or month and stores it on your behalf. At the end you can usually sell the gold for cash or take it as coins or bars, depending on the plan's rules."),
            ("Do gold savings plans pay interest?", "No. Gold pays no interest, so the result depends on the gold price and costs.")],
      tools=[("/tools/gold-savings-planner/", "Gold Savings Planner"), ("/my-gold/", "My Gold Vault"), ("/gold-price/", "Live gold price today")],
      keyfigs=[("Method", "Fixed amount, regular"), ("Interest paid", "None"), ("Biggest lever", "Costs per gram")],
      howto=[("Set the amount and the goal", "Choose a monthly sum you can spare and a target."), ("Choose how you will hold it", "Small bars, a gold fund, an accumulation plan or a scheme."), ("Keep the costs down", "Buy physical gold in larger pieces less often and check fees."), ("Automate it", "Set up a standing monthly payment."), ("Track and review", "Record purchases and review twice a year.")],
      date="2026-12-06", updated="2026-12-12", cat="howto",
      sources=[("World Gold Council: How to invest in gold (gold savings plans)", "https://www.gold.org/goldhub/how-to-invest"),
               ("World Gold Council: World Gold Council and ICBC launch first gold accumulation plan in China (16 December 2010)", "https://www.gold.org/news-and-events/press-releases/world-gold-council-and-icbc-launch-first-gold-accumulation-plan")])
