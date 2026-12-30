_sg_steps = [
    ("Compare what drives each price", "Most gold demand comes from jewellery, investors and central banks. More than half of silver demand comes from industry, so silver is also tied to manufacturing."),
    ("Check how each metal is taxed where you live", "In the UK, the VAT exemption for investment gold covers gold only. Check with your tax authority how silver and gold are taxed in your country."),
    ("Compare premiums as a share of metal value", "Ask each dealer for the full price of a bar or coin and divide it by the value of the metal it contains, for both metals."),
    ("Check storage space and cost", "The same amount of money buys many times more weight of silver than of gold, which changes what a safe, bank box or vault costs you."),
    ("Ask for the buy back price before you pay", "Find out what the dealer pays when you sell, for both metals, so you know your round trip cost."),
    ("Record each purchase", "Keep the invoice, the weight, the fineness and the price paid for every bar or coin."),
]

_gpo, _spo = SPOT, SILVER
_ratio = _gpo / _spo
_budget = 10000
_g_oz, _s_oz = _budget / _gpo, _budget / _spo
_g_g, _s_g = _g_oz * OZT, _s_oz * OZT

_gold_t = 5002.3
_silv_m = 1130.6
_mix = [
    ["Gold, 2025 (tonnes)", "1,638.0 t (jewellery)", "2,175.3 t (bars, coins and ETFs)", "863.3 t (central banks)", "322.8 t (technology)", "5,002.3 t"],
    ["Share of gold demand", f"{1638.0 / _gold_t:.0%}", f"{2175.3 / _gold_t:.0%}", f"{863.3 / _gold_t:.0%}", f"{322.8 / _gold_t:.0%}", ""],
    ["Silver, 2025 (million oz)", "189.3 Moz (jewellery)", "217.7 Moz (coins and bars)", "Not a reported category", "657.4 Moz (industrial)", "1,130.6 Moz"],
    ["Share of silver demand", f"{189.3 / _silv_m:.0%}", f"{217.7 / _silv_m:.0%}", "", f"{657.4 / _silv_m:.0%}", ""],
]

guide("how-to-buy-silver-vs-gold", "Gold or silver investment: how the two metals differ", "Gold vs silver",
      "Gold or silver investment: how the two metals differ on what drives demand, price swings, the gold to silver ratio, tax, premiums and storage space.",
      "karat", 8, EX + f'''
<p><strong>Gold and silver can both be held as bars, coins or funds, but they behave differently: industry accounted for about 58% of silver demand in 2025, against about 6% for gold, and silver's price has moved far more sharply.</strong> The same money also buys many times more weight of silver, and in the UK the VAT exemption for investment gold does not extend to silver. This guide compares the two on facts and costs. It does not say which, if either, suits you; for a personal decision, speak to a licensed financial adviser.</p>

<h2>What is the difference between gold and silver?</h2>
<p>Gold (symbol Au, atomic number 79) is a yellow metal with a density of 19.3 g/cm3 that is unaffected by air, while silver (symbol Ag, atomic number 47) is a shiny white metal with a density of 10.5 g/cm3 that tarnishes slowly as sulfur compounds in the air form black silver sulfide on its surface. Gold is also far dearer: at our <strong>example</strong> prices, one gram of gold buys about {_ratio:.0f} grams of silver.</p>
{tbl(["Property", "Gold", "Silver"], [
    ["Chemical symbol", "Au", "Ag"],
    ["Atomic number", "79", "47"],
    ["Colour", "Yellow", "Shiny white"],
    ["Density", "19.3 g/cm3", "10.5 g/cm3"],
    ["Melting point", "1,064.18 °C", "961.78 °C"],
    ["In air", "Unaffected, does not tarnish", "Tarnishes slowly to black silver sulfide"],
    ["Example price per gram", money(_gpo / OZT), money(_spo / OZT)],
    ["Grams of silver one gram of gold buys (example)", f"{_ratio:.1f}", ""],
], "Gold and silver compared: physical properties and an example price")}
<p>Element data are from the Royal Society of Chemistry periodic table; the Los Alamos National Laboratory periodic table also describes gold as unaffected by air and most reagents. Because gold is about 1.8 times as dense, a gram of gold takes up a little over half the space of a gram of silver. Prices are <strong>examples</strong>; see the live <a href="/gold-price/24k/">24K gold price</a> and the <a href="/silver-price/">silver price today</a> for current figures. The rest of this guide compares the two as investments.</p>

<h2>What drives demand for each metal?</h2>
<p>According to the World Gold Council, total gold demand reached 5,002.3 tonnes in 2025, the first year above 5,000 tonnes. Investment in bars, coins and exchange traded funds (ETFs) was the largest part, followed by jewellery and central bank buying. Technology used 322.8 tonnes.</p>
<p>The Silver Institute's World Silver Survey 2026 puts total silver demand in 2025 at 1,130.6 million ounces, of which industrial uses took 657.4 million ounces. Silver's price therefore depends on manufacturing as well as on investors, while gold's is driven more by interest rates, the US dollar and central bank buying. Our guide <a href="/guides/what-moves-the-gold-price/">what moves the gold price</a> explains those drivers with past examples.</p>
{tbl(["Demand in 2025", "Jewellery", "Investment", "Central banks", "Industry and technology", "Total"], _mix, "Gold and silver demand by use in 2025")}
<p>Gold figures are from the World Gold Council's Gold Demand Trends for full year 2025; silver figures are from the World Silver Survey 2026. The two bodies use different categories and units, so compare the shares rather than the raw numbers. Silver also has a silverware category, which is why its shares do not add up to 100%.</p>
<p>On the supply side, the Silver Institute reports 846.6 million ounces of mine production and 197.6 million ounces of recycling in 2025, and a market deficit of 40.3 million ounces, the fifth in a row.</p>

<h2>Which metal's price moves more?</h2>
<p>Recent history shows how sharply silver can move. The Silver Institute reports that silver averaged $40.03 an ounce in 2025, up from $28.27 in 2024. It reached an all time high above $121 on 29 January 2026 and then fell 38% from peak to trough in a single day. Gold's average LBMA price in 2025 was $3,431.5 an ounce, according to the World Gold Council.</p>
<p>A larger swing works in both directions: a holding can gain or lose more in a short time. Neither metal pays interest or dividends, so any result depends only on the price when you sell and on your costs. We do not forecast either price.</p>

<h2>Which metal is easier to sell?</h2>
<p><strong>Gold trades in a much larger and deeper market than silver, and costs less to trade in wholesale markets: the World Gold Council measured an average bid to ask spread of about 2 basis points (0.02%) for gold against about 9 basis points (0.09%) for silver.</strong> In its March 2026 report "Gold, the safe haven versus silver, the wildcard", the Council estimates gold held in financial form at about US$15 trillion, mostly physical bullion, and describes the silver market as considerably smaller. It also finds silver's price volatility to be roughly twice gold's.</p>
{tbl(["Average daily trading volume, five years to February 2026", "Gold", "Silver"], [
    ["Exchange traded funds", "US$2.3 billion", "US$0.7 billion"],
    ["Futures", "US$55 billion", "US$11 billion"],
    ["Over the counter (OTC) market", "US$97 billion", "US$13 billion"],
    ["Average bid to ask spread, Feb 2025 to Feb 2026", "2.3 basis points", "9.3 basis points"],
    ["Widest spread measured in that period", "11.0 basis points", "125.3 basis points"],
], "Gold and silver market liquidity compared (World Gold Council data)")}
<p>A basis point is one hundredth of one per cent. The spread figures come from one minute market data between 5 February 2025 and 17 February 2026, and show that silver's trading cost can widen sharply when the market is stressed. The Council also notes that silver trading surged in early 2026, with silver futures averaging about US$71 billion a day and silver ETFs about US$11.4 billion, so volumes vary a lot from year to year.</p>
<p>These are wholesale and exchange figures. When you sell bars or coins to a shop or dealer, your cost is the gap between its selling price and its buy back price, which is usually far wider than the wholesale spread and differs for each metal and product. Ask for both prices before you pay, and see our guide on <a href="/guides/how-to-sell-gold-safely/">how to sell gold safely</a> for the steps.</p>

<h2>What is the gold to silver ratio?</h2>
<p>The gold to silver ratio is the number of ounces of silver that one ounce of gold would buy: the gold price per ounce divided by the silver price per ounce. At our <strong>example</strong> prices of {money(_gpo)} for gold and {money(_spo)} for silver, the ratio is {_ratio:.1f}. It changes every day: compare the live <a href="/gold-price/usd/">gold price</a> with the <a href="/silver-price/usd/">silver price per ounce in US dollars</a>, or see the <a href="/silver-price/">silver price today</a> in other currencies. The Silver Institute reports that it peaked at 107 to 1 in April 2025 and fell below 55 to 1 in December 2025. The ratio describes relative prices; it is not a signal that either metal is cheap or dear.</p>

<h2>How much metal does the same money buy?</h2>
<p>The table shows what an example budget of {money(_budget, dp=0)} buys at our example prices, before any premium or tax.</p>
{tbl(["Metal", "Example price per oz", "Troy ounces", "Weight"], [
    ["Gold", money(_gpo), f"{_g_oz:,.2f} oz", f"{_g_g:,.1f} g"],
    ["Silver", money(_spo), f"{_s_oz:,.1f} oz", f"{_s_g / 1000:,.2f} kg"],
], "Example: what the same budget buys in gold and silver")}
<p>At these example prices, the silver weighs about {_ratio:.0f} times as much as the gold, the same number as the ratio. A large silver holding needs a bigger safe or more vault space, and some vaults charge by weight or value, so ask how fees are set. Our guide on <a href="/guides/how-to-store-gold-safely/">how to store gold safely</a> covers home safes, bank boxes and vaults. Convert between grams, ounces and kilograms with the <a href="/tools/gold-unit-converter/">unit converter</a>, and see <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> for the troy ounce in grams.</p>

<h2>Large bars: the wholesale standards</h2>
<p>The London Bullion Market Association (LBMA) sets the specifications for bars traded in the London wholesale market. Retail buyers rarely hold these, but they show how differently the two markets work.</p>
{tbl(["Good Delivery bar", "Weight", "Minimum fineness"], [
    ["Gold", "350 to 430 fine troy oz (about 10.9 to 13.4 kg)", "995.0"],
    ["Silver", "1,000 troy oz, plus or minus 10% (about 32 kg)", "999.0"],
], "LBMA Good Delivery bar specifications for gold and silver")}

<h2>How is each metal taxed when you buy?</h2>
<p>In the UK, HM Revenue and Customs (HMRC) VAT Notice 701/21 exempts supplies of investment gold from VAT. Investment gold means a bar or wafer at least 995 thousandths fine, of a weight accepted by the bullion markets, or a coin minted after 1800 that is at least 900 thousandths fine, is or was legal tender in its country of origin, and is normally sold for no more than 180% of the open market value of its gold. Other supplies of gold remain taxable at the standard rate. The exemption covers gold only, so check how silver bars and coins are taxed before comparing prices. The <a href="/silver-price/gbp/">silver price today in the UK</a> shows the value per gram, ounce and kilo in pounds before any VAT or dealer premium. Our guide <a href="/guides/how-to-buy-gold-in-the-uk/">how to buy gold in the UK</a> covers the gold side in detail.</p>
<p>Elsewhere, the rules differ by country, and sometimes between the two metals. Check the current treatment of both gold and silver with your tax authority before you buy, and check the rules on tax when you sell. Country guides such as <a href="/guides/how-to-buy-gold-in-india/">how to buy gold in India</a> and <a href="/guides/how-to-buy-gold-in-germany/">how to buy gold in Germany</a> set out the gold rules with sources. For the euro area, the <a href="/silver-price/eur/">silver price today in euros</a> gives the metal value before VAT and premiums.</p>

<h2>Comparing premiums</h2>
<p>A dealer's price is the value of the metal plus a premium for refining, minting, shipping, insurance and margin. Costs such as minting and packing are paid per piece, while a silver coin holds much less metal value than a gold coin of the same size, so compare premiums as a percentage, not in money. Divide the full price, including delivery and any tax, by the weight of pure metal, and ask for the buy back price too. Our guide to the <a href="/guides/gold-premium-over-spot/">premium over spot</a> shows the method, and the <a href="/gold-price/usd/">gold price in US dollars</a> page gives today's gold value per gram and ounce.</p>

<h2>Ways to hold either metal</h2>
<ul>
<li><strong>Bars and coins:</strong> you own the metal directly and pay a premium, plus storage and insurance.</li>
<li><strong>Exchange traded funds:</strong> funds listed on a stock exchange that hold metal in a vault; you pay a yearly fee and need a brokerage account. Our guide to <a href="/guides/gold-etfs-explained/">gold ETFs</a> explains how they work.</li>
<li><strong>Mining shares:</strong> shares in companies that produce the metal, which carry company risks as well as price risk.</li>
</ul>
<p>Our guide <a href="/guides/how-to-invest-in-gold/">how to invest in gold</a> compares the routes for gold, and <a href="/guides/how-to-diversify-with-gold/">how much gold in a portfolio</a> summarises what published research says about holding it, without personal advice. If you pay zakat, silver counts too: <a href="/guides/zakat-on-silver/">zakat on silver</a> sets out the 595 g nisab and how to count sterling silver. For jewellery or cutlery stamped 925, <a href="/guides/sterling-silver-value/">what sterling silver is worth</a> works out the silver value from the weight.</p>''',
      faqs=[("What is the difference between gold and silver?", f"Gold (Au, atomic number 79) is a yellow metal with a density of 19.3 g/cm3 that does not tarnish in air. Silver (Ag, atomic number 47) is a shiny white metal with a density of 10.5 g/cm3 that tarnishes slowly to black silver sulfide. At our example prices one gram of gold buys about {_ratio:.0f} grams of silver."),
            ("Is silver or gold a better investment?", "Neither is better for everyone. Gold demand comes mainly from investors, jewellery and central banks; about 58% of silver demand in 2025 was industrial, and silver's price has swung more sharply. A licensed adviser can help with a personal decision."),
            ("Does the UK VAT exemption for investment gold cover silver?", "No. HMRC VAT Notice 701/21 exempts investment gold only. Check with HMRC how silver bars and coins are taxed before you compare prices."),
            ("What is the gold to silver ratio?", f"It is the gold price per ounce divided by the silver price per ounce. At our example prices of {money(_gpo)} and {money(_spo)} it is {_ratio:.1f}. The Silver Institute reports it peaked at 107 to 1 in April 2025 and fell below 55 to 1 in December 2025."),
            ("Is silver harder to sell than gold?", "In wholesale markets, yes. The World Gold Council measured an average bid to ask spread of about 9 basis points for silver against about 2 for gold between February 2025 and February 2026, and gold trades far larger daily volumes. A dealer's buy back price for bars and coins is a separate figure, so ask for it before you pay.")],
      tools=[("/tools/gold-unit-converter/", "Unit Converter"), ("/gold-price/usd/", "Gold price in US dollars"), ("/gold-price/24k/", "24K gold price today")],
      keyfigs=[("Industrial share of silver demand, 2025", "About 58%"), ("Gold demand, 2025", "5,002.3 t"), ("Example gold to silver ratio", f"{_ratio:.1f}")],
      howto=_sg_steps, date="2026-12-10", updated="2026-12-28", cat="howto",
      sources=[("HMRC: Gold imports and exports (VAT Notice 701/21)", "https://www.gov.uk/guidance/gold-acquisitions-imports-investments-and-vat-notice-70121"),
               ("Royal Society of Chemistry: Periodic table, gold", "https://periodic-table.rsc.org/element/79/gold"),
               ("Royal Society of Chemistry: Periodic table, silver", "https://periodic-table.rsc.org/element/47/silver"),
               ("Los Alamos National Laboratory: Periodic table, gold", "https://periodic.lanl.gov/79.shtml"),
               ("LBMA: Good Delivery technical specifications", "https://www.lbma.org.uk/publications/good-delivery-rules/technical-specifications"),
               ("The Silver Institute: World Silver Survey 2026 (April 2026)", "https://silverinstitute.org/wp-content/uploads/2026/04/World-Silver-Survey-2026.pdf"),
               ("World Gold Council: Gold the safe haven versus silver the wildcard (March 2026), as published by the Perth Mint", "https://www.perthmint.com/globalassets/assets/documents/invest/gold-the-safe-haven-versus-silver-the-wildcard.pdf"),
               ("World Gold Council: Gold Demand Trends full year 2025 (29 January 2026)", "https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-full-year-2025")])
