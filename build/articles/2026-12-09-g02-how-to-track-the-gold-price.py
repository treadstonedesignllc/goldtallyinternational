_tr_steps = [
    ("Decide which price you need", "Spot shows the global market. Benchmarks such as the LBMA Gold Price are fixed twice a day. Local rates show what shops in your city charge."),
    ("Pick the unit and currency", "Follow the price in the unit you buy in, such as grams, tola, bhori or troy ounces, and in your own currency."),
    ("Choose one or two sources", "Use a live spot page for the market and the body that publishes your local rate, and keep to the same sources so your figures compare like with like."),
    ("Check the time stamp", "Every price has a time and a source. A rate from this morning can differ from one taken this afternoon."),
    ("Set an alert for your target", "An email alert saves checking the price many times a day."),
    ("Keep a simple log", "Record the date, price, unit and source when you check, so you can see the trend in your own numbers."),
]

guide("how-to-track-the-gold-price", "How to track the gold price: spot, benchmarks, local rates", "Tracking the gold price",
      "How to track the gold price: live spot, the LBMA Gold Price, COMEX futures, the Shanghai benchmark and local rates, with times, units and where to see each.",
      "tola", 8, f'''
<p><strong>To track the gold price, follow a live spot price in your currency and unit, and check it against the rate your local market publishes.</strong> Spot moves almost around the clock on weekdays. Benchmarks such as the LBMA Gold Price are set at fixed times, and local bodies in India, Bangladesh and the Gulf publish daily shop rates that include duty or tax. Knowing which of these you are looking at is most of the job.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _tr_steps)}</ol>

<h2>The main gold prices and when they are set</h2>
{tbl(["Price", "Who runs it", "Unit and currency", "When"], [
    ["Spot price", "Over the counter market, quoted by dealers and data providers", "US dollars per troy ounce", "Almost continuously, Sunday evening to Friday evening"],
    ["LBMA Gold Price", "ICE Benchmark Administration (IBA)", "US dollars per troy ounce, plus 16 other currencies", "Auctions at 10:30 and 15:00 UK time"],
    ["COMEX gold futures (GC)", "CME Group", "US dollars per troy ounce; 100 oz contract", "Sunday to Friday, 5:00 p.m. to 4:00 p.m. US Central Time, with a daily 60 minute break"],
    ["Shanghai Gold Benchmark Price", "Shanghai Gold Exchange", "Yuan per gram, 1 kg bars of 999.9", "Fixings at 10:15 and 15:00 Beijing time"],
    ["IBJA rates (India)", "India Bullion and Jewellers Association", "Rupees, 999 and 995 fineness and jewellery grades", "Polled twice a day, around 11:40 and 16:40"],
    ["BAJUS rates (Bangladesh)", "Bangladesh Jewellers Association", "Taka per bhori (11.664 g), 22K, 21K, 18K, traditional", "Changed by notice when the local market moves"],
], "Main gold prices, who sets them and when")}
<p>Sources: <a href="https://www.lbma.org.uk/prices-and-data/lbma-gold-price/lbma-gold-price" rel="noopener" target="_blank">LBMA</a>, the <a href="https://www.cmegroup.com/content/dam/cmegroup/market-regulation/files/gold-futures-and-options-fact-card.pdf" rel="noopener" target="_blank">CME gold futures fact card</a>, the Shanghai Gold Exchange benchmark rules, the IBJA spot polling document and BAJUS notices as reported by the Financial Express. Times can change, so confirm them with each body.</p>

<h2>Spot price: the live market</h2>
<p>The spot price is the price for gold delivered now in the wholesale market, quoted per troy ounce in US dollars. It is what most live charts show. It is not what a shop charges: retail prices add a premium, making charges and any tax. Our guide to the <a href="/guides/gold-spot-price-explained/">spot price</a> explains how it is formed, and the <a href="/gold-price/">live gold price</a> page shows spot converted to 36 currencies, per gram, ounce and tola.</p>

<h2>The LBMA Gold Price: the daily benchmark</h2>
<p>According to the LBMA, the LBMA Gold Price is set in two electronic auctions each London business day, at 10:30 and 15:00 UK time. A chairperson sets a price for each round, and participants enter how many ounces they want to buy or sell. According to IBA's methodology, rounds last 30 seconds, and the auction ends when buying and selling differ by no more than the tolerance, normally 10,000 ounces. ICE Benchmark Administration runs the auction and administers the price.</p>
<p>The LBMA publishes a notice of holiday changes each December. For 2025 and 2026 it said no LBMA prices would be published on 25 and 26 December 2025 or 1 January 2026, and there would be no gold PM auction on 24 or 31 December 2025. On those days a chart can show a flat line or an older benchmark, so check the date of the last auction.</p>
<p>Live results go to subscribers of services such as Reuters and Bloomberg. The prices in the 16 other currencies are indicative prices for settlement only, according to the LBMA. The LBMA's own website shows the price with a delay to midnight on the auction day. Contracts, central banks and funds often use this price for valuations, which is why it matters even to people who never trade.</p>

<h2>COMEX futures and the Shanghai benchmark</h2>
<p>CME Group's <a href="/guides/how-to-understand-gold-futures/">COMEX gold futures</a> contract, code GC, covers 100 troy ounces and is quoted in US dollars and cents per ounce. Because it trades nearly 23 hours a day, some websites show the nearest futures contract when they show a live gold chart, so a quoted figure can differ slightly from spot.</p>
<p>The Shanghai Gold Exchange sets the Shanghai Gold Benchmark Price in yuan per gram on its contract for 1 kg bars of at least 999.9 fineness. Its rules describe a central fixing at 10:15 and 15:00 Beijing time, run in rounds until buying and selling balance. It is the main reference price for gold traded in China.</p>

<h2>Local rates: what shops near you charge</h2>
<p>In many countries a trade body publishes the rate jewellers use each day. Unlike spot, these usually include import duty or tax and are in local units.</p>
<ul>
<li><strong>India.</strong> IBJA polls prices from the physical market twice a day. According to its published method, rates include import duty and exclude GST. The <a href="/gold-price/inr/">gold price in Indian rupees</a> page shows the spot equivalent.</li>
<li><strong>Bangladesh.</strong> BAJUS sets prices per bhori for 22K, 21K, 18K and traditional gold, and since June 2026 its prices include VAT. Our <a href="/gold-price/bdt/">gold price in Bangladesh</a> page gives the BAJUS rate per vori and per gram, and <a href="/guides/gold-price-2026/">Gold in 2026</a> lists every BAJUS 22K change of the year.</li>
<li><strong>Dubai.</strong> Local news reports daily rates per gram in dirhams for 24K, 22K, 21K and 18K. See <a href="/guides/how-to-buy-gold-in-dubai/">how to buy gold in Dubai</a>.</li>
</ul>
<p>The gap between the local rate and spot converted to your currency is mostly duty, tax and local supply and demand. The <a href="/tools/dubai-vs-home-gold-price/">Dubai vs Home</a> tool shows that gap for your country.</p>

<h2>Converting a price into your unit</h2>
<p>Prices are quoted per troy ounce, gram, tola or bhori. With our <strong>example</strong> spot price of {money(SPOT)} per troy ounce:</p>
{tbl(["Unit", "Grams", "Example 24K value"], [
    ["1 troy ounce", f"{OZT:.4f} g", money(SPOT)],
    ["1 gram", "1 g", money(g())],
    ["10 grams", "10 g", money(g() * 10)],
    ["1 tola", f"{TOLA} g", money(g() * TOLA)],
    ["1 kilogram", "1,000 g", money(g() * 1000, dp=0)],
], "Example 24K gold value in common units")}
<p>The <a href="/tools/gold-unit-converter/">unit converter</a> does this for any amount, and <a href="/guides/troy-ounce-vs-ounce/">troy ounce vs ounce</a> explains why gold uses the heavier ounce.</p>

<h2>Charts, history and alerts</h2>
<p>For long term history, the World Gold Council's Goldhub publishes average gold prices back to 1978 in major currencies. It notes that since 18 March 2025 only limited LBMA Gold Price history is available there, because IBA asked for it to be removed. Our <a href="/guides/gold-price-history-explained/">gold price history</a> gives the key dated prices from 1971 to 2025, each with its source. For day to day watching, a price alert is simpler than refreshing a chart: <a href="/guides/how-to-set-a-gold-price-alert/">how to set a gold price alert</a> explains how ours works. Our analysis desk also publishes the <a href="/gold-market-signal/">Gold Market Signal</a> and regular <a href="/gold-market-report/">market reports</a>, which describe what has happened in the market without forecasting it.</p>
<p>Tracking the price tells you where it has been; <a href="/guides/what-moves-the-gold-price/">what moves the gold price</a> explains the forces behind the changes you see. It does not tell you where it will go, and nothing on this page is a prediction or a suggestion to buy or sell.</p>''',
      faqs=[("What is the best way to track the gold price?", "Follow a live spot price in your currency and unit, and compare it with the rate your local trade body or market publishes, which usually includes duty or tax."),
            ("What time is the LBMA Gold Price set?", "According to the LBMA, twice each London business day, in auctions at 10:30 and 15:00 UK time. It is published in US dollars and 16 other currencies."),
            ("Why is my local gold rate higher than the spot price?", "Local rates usually include import duty, taxes and dealer costs, and are set in local units. Spot is the wholesale price before any of these."),
            ("Does gold trade at weekends?", "The main markets close at weekends. COMEX futures trade from Sunday evening to Friday afternoon US time, so a weekend chart shows Friday's last price."),
            ("Why do websites show slightly different gold prices?", "Some show spot, some show the front month COMEX futures price, and some update at different times. Check the source and time stamp of each.")],
      tools=[("/gold-price/", "Live gold price"), ("/alerts/", "Gold price alerts"), ("/tools/gold-unit-converter/", "Unit Converter")],
      keyfigs=[("LBMA auctions", "10:30 and 15:00 UK"), ("COMEX contract", "100 troy oz"), ("1 troy ounce", "31.1035 g")],
      howto=_tr_steps, date="2026-12-09", updated="2026-12-30", cat="howto",
      sources=[('LBMA: LBMA Gold Price', 'https://www.lbma.org.uk/prices-and-data/lbma-gold-price/lbma-gold-price'),
               ('CME Group: gold futures and options fact card (PDF)', 'https://www.cmegroup.com/content/dam/cmegroup/market-regulation/files/gold-futures-and-options-fact-card.pdf'),
               ('ICE Benchmark Administration: LBMA Gold Price and LBMA Silver Price calculation methodology (PDF)', 'https://www.ice.com/publicdocs/LBMA_Gold_Price_and_LBMA_Silver_Price_Calculation_Methodology.pdf'),
               ('LBMA: Market and LBMA price auction closing times 2025 (15 December 2025)', 'https://www.lbma.org.uk/articles/market-and-lbma-price-auction-closing-times-2025')])
