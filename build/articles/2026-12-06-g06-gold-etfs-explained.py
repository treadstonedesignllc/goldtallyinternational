_inv = 10000.0
_erows = [[f"{r:.2f}%", money(_inv * r / 100), money(_inv * r / 100 * 5), money(_inv * r / 100 * 10)] for r in (0.10, 0.25, 0.40, 0.60, 1.00)]

guide("gold-etfs-explained", "What Is a Gold ETF? How It Works, Fees and How to Buy", "Gold ETFs",
      "A gold ETF is a fund on a stock exchange that holds vaulted gold. How it works, what fees cost over 10 years, how to buy one in 5 steps, and the risks.",
      "bill", 9, f'''
<p><strong>A gold ETF is a fund listed on a stock exchange that holds gold, so its share price follows the gold price.</strong> You buy and sell shares through a broker like any other share, and the fund stores the gold in a vault. You avoid storage and insurance, but you pay a yearly fund fee and you never hold the metal. Before choosing one, check that it is physically backed, how much it charges, and who looks after the gold.</p>
<p>At the end of November 2026, gold ETFs worldwide held 4,254 tonnes of gold with assets of US$502 billion, according to the World Gold Council.</p>

<h2>How a physically backed gold ETF works</h2>
<ol>
<li>The fund raises money from investors and buys gold bars, usually large wholesale bars.</li>
<li>A custodian, often a major bank, stores the bars in a vault, commonly in London, New York or Zurich.</li>
<li>Each share represents a small, set amount of gold, which falls slowly over time as the yearly fee is paid out of the gold.</li>
<li>Shares trade on the exchange during market hours, so the price moves with the gold price through the day.</li>
</ol>
<p>The World Gold Council tracks the holdings and flows of physically backed gold ETFs and similar products worldwide, such as exchange traded commodities (ETCs), and counts their purchases as a source of gold demand. In November 2026 these funds had net outflows of US$1.6 billion and their holdings fell by 21 tonnes, after four months of inflows; from January to November 2026 they took in US$40 billion, a rise of 225 tonnes.</p>

<h2>Not every gold fund holds gold</h2>
<ul>
<li><strong>Physically backed ETFs and ETCs</strong> hold bars.</li>
<li><strong>Synthetic or futures based products</strong> follow the gold price through contracts, not metal; our guide on <a href="/guides/how-to-understand-gold-futures/">how gold futures work</a> explains margin, expiry and rollover.</li>
<li><strong>Gold mining ETFs</strong> hold shares in mining companies, which can behave very differently from gold.</li>
</ul>
<p>The fund's factsheet and prospectus state what it holds. Many physically backed funds publish a daily list of the bars in the vault. If you need a fund that follows Islamic rules, our guide <a href="/guides/is-gold-investment-halal/">is gold investment halal</a> explains what AAOIFI Shari'ah Standard 57 requires of gold ETFs.</p>

<h2>What it costs</h2>
<p>The main cost is the expense ratio, a yearly percentage of what you hold. Brokers may also charge a commission and there is a small difference between the buying and selling price. For a real example, State Street lists a gross expense ratio of 0.40% a year for SPDR Gold Shares (GLD), a US-listed fund with about US$123 billion in assets on 11 December 2026, whose gold is held by HSBC Bank plc and JPMorgan Chase Bank. Funds listed on other exchanges set their own fees: the NewGold ETF on the Nairobi Securities Exchange charges 0.30% a year, as set out in <a href="/guides/how-to-buy-gold-in-kenya/">how to buy gold in Kenya</a>. The table shows how yearly fees add up on a holding of {money(_inv)}, if the value stayed the same.</p>
{tbl(["Expense ratio", "1 year", "5 years", "10 years"], _erows, "How fund fees add up")}
<p>Compare that with physical gold, where you pay a premium when you buy, a spread when you sell, and storage and insurance in between. Our guide to the <a href="/guides/gold-premium-over-spot/">premium over spot</a> covers the physical side.</p>

<h2>ETF or physical gold?</h2>
{tbl(["", "Gold ETF", "Physical bars and coins"], [
    ["What you own", "Fund shares", "The metal"],
    ["Buying cost", "Commission and spread", "Premium over spot"],
    ["Holding cost", "Yearly expense ratio", "Storage and insurance"],
    ["Selling", "Instant during market hours", "Through a dealer, needs the item"],
    ["Small amounts", "One share or less with some brokers", "Small bars cost more per gram"],
    ["Main risks", "Fund structure, broker, custodian", "Theft, loss, fakes"]], "Gold ETFs compared with physical gold")}
<p>See <a href="/guides/how-to-buy-physical-gold/">how to buy physical gold</a> for the other side of the comparison and <a href="/guides/how-to-invest-in-gold/">how to invest in gold</a> for all the main routes. If you plan to put in small sums, <a href="/guides/how-to-invest-in-gold-with-little-money/">investing in gold with little money</a> compares the costs at that scale, and <a href="/guides/how-to-diversify-with-gold/">how much gold in a portfolio</a> summarises what published research says about the share of gold in a portfolio.</p>

<h2>How to buy a gold ETF</h2>
<ol>
<li>Open an account with a regulated broker or investment platform in your country.</li>
<li>Find the gold funds available to you and read each factsheet: what it holds, the expense ratio, the custodian and the vault location.</li>
<li>Check the fund's size and trading volume. Larger, frequently traded funds usually have a narrower spread between buying and selling prices.</li>
<li>Place an order for the number of shares or the amount you want. A limit order sets the highest price you will pay.</li>
<li>Keep records of each purchase for tax.</li>
</ol>

<h2>Gold ETFs in India</h2>
<p>In India, gold ETFs are regulated by SEBI and trade on the stock exchanges, and gold mutual funds let you invest small regular amounts. On 8 November 2025, SEBI cautioned that "digital gold" products sold on online platforms are neither notified as securities nor regulated as commodity derivatives, so they operate outside its oversight. It named gold ETFs offered by mutual funds, electronic gold receipts traded on stock exchanges and exchange traded commodity derivatives as the gold products it does regulate, the Press Trust of India reported. Read <a href="/guides/how-to-buy-gold-online-safely/">buying gold online safely</a> for more. If you hold Reserve Bank of India sovereign gold bonds, our guide to <a href="/guides/how-to-redeem-sovereign-gold-bonds/">SGB redemption</a> explains maturity, early redemption and tax.</p>

<h2>Tax</h2>
<p>Gold ETFs are taxed differently from physical gold in many countries, and the rules change. Some countries tax gains on gold funds at higher rates than on shares. Check current rules with your tax authority or adviser. In the United States, gold and some gold funds can also be held inside an individual retirement account under IRS rules; see <a href="/guides/how-to-hold-gold-in-an-ira/">gold IRA rules</a>.</p>
<p>To see what a given amount of gold is worth today, use the <a href="/tools/gold-value-calculator/">gold value calculator</a> or the <a href="/gold-price/">live gold price</a>.</p>''',
      faqs=[("Does a gold ETF own real gold?", "A physically backed gold ETF holds gold bars in a vault. Some gold products use futures instead, so check the fund's documents."),
            ("Can I exchange gold ETF shares for physical gold?", "Usually not for ordinary investors. Most funds only deliver gold to large authorised participants. Check the fund's rules."),
            ("What fees do gold ETFs charge?", "A yearly expense ratio taken from the fund's gold, plus any broker commission and the spread when you trade."),
            ("How much gold do gold ETFs hold?", "At the end of November 2026, gold ETFs worldwide held 4,254 tonnes of gold, with assets of US$502 billion, according to the World Gold Council."),
            ("Is a gold ETF safer than holding gold?", "It removes the risk of theft or fakes at home but adds reliance on the fund, the custodian and your broker. The risks are different, not absent.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/gold-savings-planner/", "Gold Savings Planner"), ("/gold-price/", "Live gold price today")],
      keyfigs=[("Main fee", "Expense ratio"), ("Trading", "Market hours"), ("Check first", "Physically backed?")],
      date="2026-12-06", updated="2026-12-12", cat="howto",
      sources=[("World Gold Council: Gold ETFs, holdings and flows", "https://www.gold.org/goldhub/data/gold-etfs-holdings-and-flows"),
               ("World Gold Council: Gold ETF Flows, November 2026 (8 December 2026)", "https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2026/12"),
               ("State Street Global Advisors: SPDR Gold Shares (GLD) fund page", "https://www.ssga.com/us/en/intermediary/etfs/state-street-spdr-gold-shares-gld"),
               ("All India Radio News: SEBI warns investors against unregulated digital gold schemes (8 November 2025)", "https://www.newsonair.gov.in/sebi-warns-investors-against-unregulated-digital-gold-schemes"),
               ("Business Standard (PTI): Sebi warns against investing in digital gold (8 November 2025)", "https://www.business-standard.com/markets/news/sebi-warns-against-investing-in-digital-gold-says-it-may-contain-risks-125110801211_1.html")])
