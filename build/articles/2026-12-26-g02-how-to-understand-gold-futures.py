_fu_cme = "https://www.cmegroup.com/content/dam/cmegroup/market-regulation/files/gold-futures-and-options-fact-card.pdf"
_fu_1oz = "https://www.cmegroup.com/articles/faqs/faq-1-oz-gold-futures.html"
_fu_cftc = "https://www.cftc.gov/LearnAndProtect/EducationCenter/FuturesMarketBasics/index.htm"
_fu_obl = "https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/understandcontractobligations.html"
_fu_bse = "https://www.bseindia.com/downloads1/Gold_Futures_Contract_specification.pdf"

_fu_value = SPOT * 100
_fu_dep = 20000


def _fu_row(move):
    pl = move * 100
    return [f"${move:,.0f} an ounce", money(pl), f"{pl / _fu_dep * 100:.0f}%"]


_fu_steps = [
    ("Learn the contract", "Read the exchange's specification: how much gold one contract covers, the price step, the months listed, the last trading day and whether it ends in delivery or a cash payment."),
    ("Open an account with a regulated broker", "In the United States the firm must be registered with the National Futures Association; in India gold futures trade on SEBI regulated exchanges through registered brokers."),
    ("Deposit the initial margin", "The broker holds a deposit for each contract. It is a share of the contract's value, not the price of the gold."),
    ("Watch the daily settlement", "Gains and losses are added to or taken from the account at the end of each trading day. If the balance falls too far, the broker asks for more money."),
    ("Close, roll or take delivery", "Before the last trading day you either sell the contract back, move to a later month, or prepare to deliver or receive gold under the exchange's rules."),
]

guide("how-to-understand-gold-futures", "How Gold Futures Work: Contracts, Margin and Risks", "How gold futures work",
      "How gold futures work: contract sizes on COMEX and BSE, margin and daily settlement with a worked example, expiry, rolling, delivery, regulators and risks.",
      "tola", 8, EX + f'''
<p><strong>A gold futures contract is an agreement, traded on an exchange, to buy or sell a fixed amount of gold at a price agreed today for delivery in a later month.</strong> You do not pay the full value: you put down a deposit called margin, and gains and losses are settled every day, so a small move in the gold price makes a large change in your account. The main contract, COMEX gold (GC) in the United States, covers 100 troy ounces; the gold contract on BSE in India is quoted per 10 grams and traded in 1 kg lots.</p>
<p>This guide explains how the contracts work, what they cost and what can go wrong. It does not recommend trading them. For a personal decision, speak to a licensed adviser.</p>

<h2>What a futures contract is</h2>
<p>The US Commodity Futures Trading Commission (CFTC) defines a commodity futures contract as an agreement to buy or sell a commodity at a future date, with the price and the amount fixed when the agreement is made. The buyer is "long" and gains if the price rises; the seller is "short" and gains if it falls. Most contracts are designed to end in delivery of the metal, but the CFTC notes that most are closed before the delivery date, and some contracts settle in cash instead.</p>
<p>Futures prices sit close to the spot price but usually differ from it, because they are for gold delivered at a later date. Our guide to the <a href="/guides/gold-spot-price-explained/">gold spot price</a> explains how spot, the LBMA benchmark and futures relate.</p>

<h2>The main gold futures contracts</h2>
{tbl(["Contract", "Exchange", "Size", "How it ends"], [
    ["Gold (GC)", "COMEX, CME Group", "100 troy oz", "Physical delivery of gold of at least 995 fineness"],
    ["E-mini Gold (QO)", "COMEX, CME Group", "50 troy oz", "Cash (financial) settlement"],
    ["Micro Gold (MGC)", "COMEX, CME Group", "10 troy oz", "Physical, through a receipt for a 10% share of a 100 oz bar"],
    ["1-Ounce Gold (1OZ)", "CME Group", "1 troy oz", "Cash settled against the 100 oz GC contract"],
    ["Gold (GOLD)", "BSE, India", "1 kg lot, priced per 10 g", "Compulsory delivery of 1 kg bars of 995 purity in Ahmedabad or other named centres"]], "Gold futures contracts and their terms, from CME Group and BSE specifications")}
<p>Prices move in fixed steps: $0.10 an ounce on GC, which is $10 a contract, $0.25 an ounce on 1OZ, and Rs 1 per 10 g on BSE. GC trades on CME Globex from Sunday 5:00 p.m. to Friday 4:00 p.m. Chicago time, with a daily 60 minute break. CME lists the current month, the next two months, every February, April, August and October within 23 months, and every June and December within 72 months. Trading in a GC month ends on the third last business day of that month. At the example spot price, one GC contract covers gold worth {money(_fu_value)}.</p>

<h2>How margin and daily settlement work</h2>
<p>To hold a contract you deposit initial margin with a futures commission merchant, the firm that holds customer money. The exchange sets a minimum and brokers may ask for more; both change the figure when prices become more volatile. The CFTC requires these firms to revalue customer accounts at each day's closing market value, so a loss is taken from your deposit the same day. If the balance falls below the maintenance level, the broker asks you to add money or closes the position.</p>
<p>The table shows what one GC contract gains or loses for a given move in the gold price, against an example deposit of {money(_fu_dep, "USD", 0)}. The deposit is an example chosen to show the arithmetic, not a current margin rate.</p>
{tbl(["Gold price move", "Gain or loss on one GC contract", "Share of the example deposit"], [_fu_row(m) for m in (10, 50, 100, 200)], "Profit or loss on one 100 oz contract, example deposit")}
<p>A $200 move is about {200 / SPOT * 100:.1f}% of the example spot price, yet it equals the whole example deposit. That is leverage. The CFTC warns that losses may exceed the initial margin deposit and that the trader must cover them with more money.</p>

<h2>Expiry, rolling and delivery</h2>
<p>Every contract has a last trading day. Before it you have three choices:</p>
<ul>
<li><strong>Close the position</strong> by making the opposite trade. This is how most futures end.</li>
<li><strong>Roll it</strong>: close the near month and open a later month. Each roll costs fees and the price gap between the two months, which over time can make a futures holding return less than the gold price itself.</li>
<li><strong>Deliver or take delivery.</strong> On COMEX, delivery can happen on any business day of the delivery month, and the gold sits in exchange approved depositories. On BSE, delivery is compulsory for open positions, in serially numbered 1 kg bars from LBMA approved suppliers or BSE empanelled refiners; bars below 995 purity are rejected and 999 bars are adjusted in proportion.</li>
</ul>
<p>Cash settled contracts such as 1OZ and E-mini Gold never deliver metal: the final gain or loss is paid in money.</p>

<h2>Futures compared with other ways to hold gold</h2>
{tbl(["", "Futures", "Physically backed ETF", "Bars and coins"], [
    ["What you hold", "A contract to buy or sell later", "Shares in a fund that holds gold", "The metal itself"],
    ["Money needed", "Margin, a share of the value", "Full value of the shares", "Full value plus premium"],
    ["Daily cash movement", "Yes, gains and losses settle daily", "No", "No"],
    ["Can you lose more than you put in?", "Yes", "No", "No"],
    ["Holding costs", "Fees and roll costs", "Yearly fund fee", "Storage and insurance"]], "Gold futures, gold ETFs and physical gold compared")}
<p>See <a href="/guides/gold-etfs-explained/">what a gold ETF is</a> and <a href="/guides/how-to-buy-physical-gold/">how to buy physical gold</a> for the other two, and <a href="/guides/how-to-invest-in-gold/">how to invest in gold</a> for all six common ways side by side. A bullion certificate, a paper record of metal held for you by a mint or bank, is another form again; <a href="/guides/how-to-sell-a-gold-certificate/">how to sell a gold certificate</a> covers how one is cashed in.</p>

<h2>Who regulates gold futures</h2>
<p>In the United States, the CFTC oversees futures markets, and firms that handle customers' futures business must register with the National Futures Association (NFA), a self-regulatory body approved by the CFTC. In India, gold futures trade on exchanges regulated by the Securities and Exchange Board of India (SEBI), whose circulars set margin rules; BSE's gold contract cites one of them. Before opening an account, check that the firm appears on the regulator's register in your country. Offers of "gold trading" through unregistered platforms, social media contacts or guaranteed returns are a common fraud pattern; see <a href="/guides/how-to-avoid-gold-scams/">how to avoid gold scams</a>.</p>

<h2>The risks in plain terms</h2>
<ul>
<li>Trading accounts are not insured, and the CFTC states that traders can lose all their money and may have to pay more than they put in.</li>
<li>Margin can be raised at short notice, forcing you to add money or close at a loss.</li>
<li>Fees and roll costs reduce returns, and past performance does not predict future results.</li>
<li>Money held as initial margin can only be withdrawn after trades settle, and in some cases only after every position is closed.</li>
</ul>
<p>To follow the price these contracts track, use the <a href="/gold-price/usd/">gold price per ounce in US dollars</a> page, and convert contract sizes between troy ounces, grams and tola with the <a href="/tools/gold-unit-converter/">unit converter</a>. One troy ounce is 31.1035 g (<a href="/guides/gold-facts-and-figures/">gold facts and figures</a>), so a 100 oz contract covers about 3.11 kg of gold.</p>''',
      faqs=[("How much gold is in one gold futures contract?", "The standard COMEX contract (GC) covers 100 troy ounces, about 3.11 kg. CME Group also lists 50 oz, 10 oz and 1 oz contracts, and BSE in India trades gold futures in 1 kg lots."),
            ("Do gold futures deliver real gold?", "Some do. COMEX GC ends in physical delivery of gold of at least 995 fineness, and BSE gold futures require delivery of 1 kg bars. Others, such as CME's 1-Ounce Gold contract, are settled in cash. Most traders close their position before delivery."),
            ("Can you lose more than you invest in gold futures?", "Yes. You deposit only a margin, and the CFTC warns that losses may exceed that deposit. The trader must cover the shortfall with more money."),
            ("What is the difference between the gold futures price and the spot price?", "Spot is the price for gold delivered now. A futures price is agreed now for delivery in a later month, so the two usually differ. Our gold price pages show spot.")],
      tools=[("/gold-price/usd/", "Gold price per ounce (USD)"), ("/tools/gold-unit-converter/", "Unit Converter"), ("/gold-price/24k/", "24K gold price today")],
      keyfigs=[("COMEX GC contract", "100 troy oz"), ("Price step", "$0.10 an ounce"), ("Delivery fineness", "995 minimum")],
      howto=_fu_steps, date="2026-12-26", cat="howto",
      sources=[("CME Group: Gold futures and options fact card (GC, QO, MGC contract terms)", _fu_cme),
               ("CME Group: 1-Ounce Gold futures FAQ", _fu_1oz),
               ("CFTC: Basics of futures trading", _fu_cftc),
               ("CFTC: Understand your contractual obligations", _fu_obl),
               ("BSE: Gold futures contract specification", _fu_bse)])
