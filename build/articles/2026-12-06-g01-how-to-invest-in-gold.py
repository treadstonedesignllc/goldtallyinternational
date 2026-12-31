guide("how-to-invest-in-gold", "How to Invest in Gold: 6 Ways Compared, Costs and Risks", "How to invest in gold",
      "How to invest in gold: bars and coins, vaulted gold, ETFs, funds, mining shares and futures, compared by what you own, what each costs and the risks.",
      "tola", 10, f'''
<p><strong>There are six common ways to invest in gold: physical bars and coins, vaulted gold held for you, physically backed gold ETFs, gold funds, shares in mining companies, and futures.</strong> They differ in what you actually own, what they cost to buy, hold and sell, and how closely they follow the gold price. This guide sets out those differences so you can judge which ones exist in your country and suit your circumstances. It explains how each works; it does not recommend any of them.</p>

<h2>The six routes at a glance</h2>
{tbl(["Route", "What you own", "Main costs", "Follows the gold price?"], [
    ["Bars and coins", "Physical gold in your hands", "Premium over spot, storage, insurance, selling spread", "Yes, directly"],
    ["Vaulted gold", "Specific gold stored for you", "Premium, annual storage fee", "Yes, directly"],
    ["Gold ETF or ETC", "Shares in a fund that holds gold", "Annual fund fee, broker charges", "Closely, less fees"],
    ["Gold mutual fund", "Units in a fund (often of an ETF)", "Annual fees, often higher than ETFs", "Closely, less fees"],
    ["Mining shares", "Part of a company", "Broker charges", "Partly; company results matter too"],
    ["Futures", "A contract, usually with leverage", "Margin, rollover, broker charges", "Yes, but gains and losses are magnified"]], "Ways to invest in gold")}

<h2>How much gold goes into each route?</h2>
<p>In the third quarter of 2026, investors bought 268 tonnes of bars and coins and added 211 tonnes to gold ETFs, according to the World Gold Council's Gold Demand Trends report published on 3 November 2026. Global gold ETF holdings reached a record 4,256 tonnes at the end of that quarter.</p>
{tbl(["Demand in Q3 2026", "Tonnes", "Change on Q3 2025"], [
    ["Bars and coins", "268", "Down 19%"],
    ["Gold ETF inflows", "211", "Down 6%"],
    ["Total investment (excluding over the counter)", "479", "Down 14%"],
    ["Central bank net purchases", "321", "Up 42%"],
    ["Jewellery", "313", "Down 17%"],
    ["Total gold demand", "1,369", "Down 1%"],
    ["Gold ETF holdings at quarter end", "4,256", "Record high"]], "World Gold Council gold demand, third quarter of 2026")}
<p>The council puts the average gold price in the quarter at US$4,262 an ounce, and the value of bar and coin buying at about US$37 billion, unchanged on a year earlier. These figures describe what investors did as a group; they say nothing about where the price goes next.</p>

<h2>1. Physical bars and coins</h2>
<p>The World Gold Council describes buying investment bars and coins from a bank or reputable dealer as one of the simplest ways to own gold. You pay a premium over the spot price, and you take care of delivery, storage and insurance yourself. When you sell, the dealer pays less than it charges: the US Commodity Futures Trading Commission (CFTC) notes that dealers set their own spreads and that these can often be 10 percent or more. Our guide to the <a href="/guides/gold-premium-over-spot/">gold premium over spot</a> shows how to work out and compare what you pay. Our guides on <a href="/guides/how-to-buy-physical-gold/">buying physical gold</a>, <a href="/guides/how-to-buy-gold-bars/">gold bars</a> and <a href="/guides/how-to-buy-gold-coins/">gold coins</a> go step by step.</p>
<p>Jewellery is also gold you own, but its making charges are not paid back when you sell, so it is a costly way to hold gold purely as an investment. See <a href="/guides/gold-making-charges-explained/">making charges explained</a>.</p>

<h2>2. Vaulted gold</h2>
<p>Vaulted gold is investment gold stored in a professional vault on your behalf. With an <strong>allocated</strong> account, specific bars or coins are recorded in your name and remain yours. With an <strong>unallocated</strong> account you have a claim on the provider, not on particular bars, which adds the risk of that provider failing. Read the terms to see which one you are buying, who the vault operator is, and how often holdings are audited.</p>

<h2>3. Gold ETFs and ETCs</h2>
<p>A physically backed gold exchange traded fund holds gold bars in a vault and issues shares that trade on a stock exchange. You buy and sell them through a broker during market hours and never handle the metal. The fund charges an annual fee, shown as an expense ratio. Not every product with "gold" in its name holds physical gold, so check the fund's documents. Our guide to <a href="/guides/gold-etfs-explained/">gold ETFs</a> covers what to look for. US investors who want gold in a retirement account can read <a href="/guides/how-to-hold-gold-in-an-ira/">gold IRA rules</a> for what the IRS allows.</p>

<h2>4. Gold mutual funds</h2>
<p>Gold mutual funds and fund of funds usually invest in gold ETFs, so they add a second layer of fees but allow small regular investments without a stock broking account in some countries. Check the total expense ratio and what the fund actually holds.</p>

<h2>5. Gold mining shares</h2>
<p>Shares in mining companies tend to move with the gold price but also with each company's costs, debt, management and production. They can rise or fall much more than gold itself, and a company can fail. They are an investment in businesses, not in gold. Our guide to <a href="/guides/how-to-understand-gold-mining-stocks/">gold mining stocks vs gold</a> shows how a miner earns the gap between the gold price and its costs.</p>

<h2>6. Futures and other derivatives</h2>
<p>Futures let traders control a large amount of gold with a small deposit, called margin. That leverage magnifies gains and losses, and losses can exceed the deposit. Contracts expire and must be rolled over. A futures contract gives the right to buy or sell gold at a later date; as the CFTC points out, it does not give ownership of the gold itself. They are designed for professional and experienced traders. <a href="/guides/how-to-understand-gold-futures/">How gold futures work</a> explains margin, daily settlement, expiry and delivery with a worked example.</p>
<p>On CME Group's COMEX exchange, the main gold contracts come in three sizes, according to CME's own comparison sheet:</p>
{tbl(["Contract", "Gold per contract", "Smallest price move", "How it settles"], [
    ["Gold (GC)", "100 troy ounces", "$0.10 an ounce, $10.00 a contract", "Physical delivery"],
    ["Micro Gold (MGC)", "10 troy ounces", "$0.10 an ounce, $1.00 a contract", "Physical delivery through a 10% share of a 100 ounce bar"],
    ["1 Ounce Gold (1OZ)", "1 troy ounce", "$0.25 an ounce, $0.25 a contract", "Cash settled against the GC contract"]], "COMEX gold futures contract sizes")}
<p>At an <strong>example</strong> price of {money(SPOT)} an ounce, one GC contract covers gold worth {money(SPOT * 100, dp=0)}, so a $10 move in the gold price changes its value by $1,000. The deposit a broker asks for is a fraction of that, which is why losses can outrun it.</p>
{EX}

<h2>Products to treat with care</h2>
<ul>
<li><strong>Unregulated "digital gold":</strong> apps that sell fractions of gold are not always regulated as investments. On 8 November 2025 India's market regulator SEBI issued a caution to the public about dealing in "digital gold" sold on online platforms, which is not a SEBI regulated product. Read our guide on <a href="/guides/how-to-buy-gold-online-safely/">buying gold online safely</a>.</li>
<li><strong>Promises of guaranteed returns:</strong> gold has no fixed return. Any scheme that guarantees one needs close checking.</li>
<li><strong>Collector coins sold as investments:</strong> rare and proof coins carry high premiums that may not be recovered when you sell.</li>
</ul>

<h2>Questions to answer before you invest</h2>
<ol>
<li>Do you want to hold the metal yourself, or only follow its price?</li>
<li>What will it cost to buy, hold each year and sell?</li>
<li>Who regulates the product in your country, and who holds the gold?</li>
<li>How quickly could you sell, and at what price?</li>
<li>How is it taxed where you live? Rules differ, for example on VAT and capital gains.</li>
<li>Does it meet your religious requirements? For Islamic rules on bars, accounts and ETFs, see <a href="/guides/is-gold-investment-halal/">is gold investment halal</a>.</li>
</ol>
<p>To see what a gram of pure gold costs today, check the <a href="/gold-price/24k/">24K gold price</a>. To see what an amount of gold is worth, use the <a href="/tools/gold-value-calculator/">gold value calculator</a> or the <a href="/gold-price/">live gold price</a>. If you are planning regular purchases, the <a href="/tools/gold-savings-planner/">gold savings planner</a> shows how much gold a monthly amount buys at today's price, <a href="/guides/how-to-start-a-gold-savings-plan/">how to start a gold savings plan</a> explains the kinds of plan on offer, and our guide to <a href="/guides/how-to-invest-in-gold-with-little-money/">investing in gold with little money</a> compares the costs of small bars, fractional coins and fund units. For decisions about your own money, speak to a licensed financial adviser in your country.</p>
<p>For what published research and central bank holdings show about the share of gold in a portfolio, read <a href="/guides/how-to-diversify-with-gold/">how much gold in a portfolio</a>.</p>
<p>Weighing gold against the other main precious metal? Our guide to <a href="/guides/how-to-buy-silver-vs-gold/">gold or silver investment</a> compares demand, price swings, tax and storage. For what the long run record shows about gold and rising prices, read <a href="/guides/how-to-think-about-gold-and-inflation/">is gold a hedge against inflation?</a> Every route above has its own guide in <a href="/guides/topics/investing-in-gold/">all our investing guides</a>.</p>''',
      faqs=[("What is the best way to invest in gold?", "There is no single best way. Bars and coins give you the metal itself but cost more to buy, store and sell; physically backed ETFs follow the price with an annual fee and no storage; mining shares and futures add company or leverage risk. The right choice depends on your costs, rules and needs, which a licensed adviser can assess."),
            ("What is the safest way to invest in gold?", "Each route has different risks. Physical gold avoids reliance on a provider but must be stored and insured. Regulated, physically backed ETFs avoid storage but depend on the fund structure. Compare what you own, costs and regulation."),
            ("Is buying gold jewellery a good investment?", "Jewellery contains gold, but making charges and tax are not recovered when you sell, so it costs more than bars or coins as a way to hold gold."),
                        ("Can I invest small amounts in gold?", "Yes. Small bars of 1 g to 10 g, gold ETFs, gold funds and regulated savings products allow small amounts. Costs as a share of the amount are often higher for very small purchases."),
            ("Do gold investments pay interest?", "No. Physical gold and gold ETFs pay no interest or dividends. Any return comes from a change in the gold price.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/gold-savings-planner/", "Gold Savings Planner"), ("/gold-price/", "Live gold price today")],
      keyfigs=[("Routes compared", "6"), ("Interest paid by gold", "None"), ("Key check", "Who holds the gold")],
      date="2026-12-06", updated="2026-12-25", cat="howto",
      sources=[("World Gold Council: How to invest in gold", "https://www.gold.org/goldhub/how-to-invest"),
               ("CFTC: Customer Advisory, Understand Risks and Markets before Reacting to Internet Hype", "https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/CustomerAdvisory_SocialMedia_Metals.html"),
               ("World Gold Council: Central bank buying and ETF inflows support gold demand in Q3 (press release, 3 November 2026)", "https://www.gold.org/news-and-events/press-releases/central-bank-buying-and-etf-inflows-support-gold-demand-q3/"),
               ("World Gold Council: Gold Demand Trends Q3 2026, Investment", "https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-q3-2026/investment"),
               ("CME Group: 1 Ounce Gold futures comparison (GC, MGC and 1OZ)", "https://cmegroup.com/markets/metals/files/1-oz-futures-comparison.pdf"),
               ("SEBI: Caution to public regarding dealing in 'Digital Gold' (PR No. 70/2025, 8 November 2025)", "https://www.sebi.gov.in/media-and-notifications/press-releases/nov-2025/caution-to-public-regarding-dealing-in-digital-gold-_97676.html")])
