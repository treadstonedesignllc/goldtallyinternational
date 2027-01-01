_dr = [
    ["Central bank buying", "Central banks bought 863 t in 2025, after more than 1,000 t a year in each of the three years before (1,092 t in 2024)", "World Gold Council"],
    ["Investment flows (ETFs)", "Gold ETF holdings grew 801 t in 2025, the second strongest year on record, after a fall of 2.9 t in 2024", "World Gold Council"],
    ["The price itself", "The LBMA price averaged US$3,431/oz in 2025, up 44% from US$2,386/oz in 2024, and set 53 record highs during 2025", "World Gold Council"],
    ["Crisis demand", "Gold rose 25% in US dollar terms in 2020, the year of the pandemic", "World Gold Council"],
    ["Local import duty", "India cut gold duty from 15% to 6% from 24 July 2024; the Indian price fell 7% after the budget", "World Gold Council"],
]
_fx_rows = []
for _r in (84.0, 88.4, 92.0):
    _fx_rows.append([f"₹{_r:.2f}", money(g()), f"₹{g() * _r:,.0f}", f"₹{g() * _r * 10:,.0f}"])

guide("what-moves-the-gold-price", "What affects the price of gold? The main drivers", "What moves the gold price",
      "What affects the price of gold: interest rates and the Fed, the US dollar, central bank buying, ETF flows, crises, and local duty and currency, with examples.",
      "bill", 9, f'''
<p><strong>The price of gold is set by supply and demand in the world market, and the forces that move that demand most are interest rates, the US dollar, central bank buying, investment flows and fear during crises.</strong> The price you pay locally then also moves with your currency and your country's duty and taxes. This guide explains each driver with a dated example from primary sources. It does not forecast prices. For the prices these forces produced, from the fixed $35 an ounce to 1971 to the record 2025 average, see our <a href="/guides/gold-price-history-explained/">gold price history</a>.</p>

<h2>The drivers at a glance</h2>
{tbl(["Driver", "A dated example", "Source"], _dr, "Gold price drivers with sourced examples")}
<p>Gold has a small and steady supply. According to the Banque de France, mining provided about 75% of supply in 2023 and recycling about 25%. Because new supply changes slowly, most short term moves in price come from changes in demand.</p>

<h2>Interest rates and the Federal Reserve</h2>
<p>Gold pays no interest. When interest rates after inflation, known as real rates, are high, holding gold means giving up a real return elsewhere, and when they are low or negative that cost falls. This is why markets watch decisions by the US Federal Reserve so closely. The World Gold Council's 2021 analysis of data since 1970 found that gold's average annual real return was 6.10% when US real rates were between 0% and 2.5%, and minus 0.60% when they were above 2.5%. It concluded that real rates would need to rise above 2.5% to have a meaningful long term negative effect on gold. For how a single Fed decision feeds through, including the 9 December 2026 rate rise, see <a href="/guides/fed-rate-decision-and-gold/">how Fed rate decisions affect the gold price</a>.</p>
<p>The link is not fixed. The Banque de France noted in September 2024 that rising real rates, falling inflation and a strong dollar should have pulled gold down, yet the price rose, and that the correlation with US real rates had broken down since the start of the war in Ukraine. It put the rise down to buying by central banks and individuals during high geopolitical tension. Our <a href="/gold-market-signal/">Gold Market Signal</a> from our analysis desk tracks rates, the dollar and other inputs each day.</p>

<h2>The US dollar</h2>
<p>Gold is priced in US dollars per troy ounce. When the dollar weakens, gold becomes cheaper for buyers using other currencies, and the dollar price tends to rise; when the dollar strengthens, the reverse tends to happen. The World Gold Council has shown a consistently negative correlation between gold and the US dollar using weekly data from January 1971 to March 2018. A tendency is not a rule, and the two can move together in a crisis.</p>

<h2>Central bank buying</h2>
<p>Central banks hold gold as a reserve asset that carries no default risk. Their buying has become one of the largest sources of demand. The World Gold Council reports that central banks bought 863 tonnes in 2025, below the more than 1,000 tonnes a year of 2022 to 2024 (1,092 tonnes in 2024 in its latest figures) but still far above their 2010 to 2021 average of 473 tonnes a year. The Banque de France found that central bank demand doubled between March 2021 and March 2023, led by Russia and China, and noted that the US dollar's share of global central bank reserves had fallen to 59%, a 25 year low according to the IMF.</p>
<p>Central banks also sell. The Reserve Bank of Australia said on 15 December 2026 that it had sold around 36 tonnes, a little under half of its gold, to bring gold back to 10% of its reserves after the price rise; see <a href="/guides/reserve-bank-of-australia-gold-sale/">why the Reserve Bank of Australia sold gold</a>.</p>

<h2>Investment demand and ETFs</h2>
<p>Exchange traded funds that hold physical gold let investors move large sums quickly, so their flows can push the price either way. In 2024 holdings were almost unchanged (minus 2.9 tonnes). In 2025 they grew by 801 tonnes, the second strongest year on record, and total holdings reached an all-time high of 4,025 tonnes, according to the World Gold Council. Bar and coin buying is the other large part of investment demand: it reached 1,374 tonnes in 2025, a 12-year high. Total investment demand of 2,175 tonnes in 2025 beat the previous record of 1,805 tonnes set in 2020, in the same year that the price set 53 record highs. Our guide to <a href="/guides/gold-etfs-explained/">gold ETFs</a> explains how they work.</p>

<h2>Crises, inflation and uncertainty</h2>
<p>Gold is widely held as a store of value, so demand often rises when markets, banks or governments look fragile. The World Gold Council recorded a 25% rise in the dollar gold price in 2020, the year of the pandemic, followed by a fall of about 5% in early 2021 as rates rose. Inflation can lift gold when it lowers real rates, but the effect depends on what interest rates do at the same time. Our guide <a href="/guides/how-to-think-about-gold-and-inflation/">is gold a hedge against inflation?</a> looks at 50 years of data.</p>

<h2>Local duty, tax and currency</h2>
<p>Two prices can move in different directions: the world price in dollars, and your local price. Your local price also changes when your currency moves against the dollar, and when your government changes import duty or tax.</p>
<p>India gives a clear example. The 2024 to 2025 Union Budget cut customs duty on gold from 15% to 6%, effective 24 July 2024, which the World Gold Council called the sharpest cut on record. The Indian price fell 7% after the budget while the world price did not. From 13 May 2026 the duty was raised back to 15%, made up of a 10% basic customs duty and a 5% Agriculture Infrastructure and Development Cess, which lifted the Indian price against the world price. See <a href="/guides/gold-rate-in-mumbai-today/">the gold rate in Mumbai</a> for how this shows in local rates, and <a href="/guides/is-gold-cheaper-in-dubai/">is gold cheaper in Dubai?</a> for how duty changes compare across countries.</p>
<p>The currency effect alone is simple arithmetic. The table holds our <strong>example</strong> dollar price of {money(g())} per gram fixed and changes only the rupee rate.</p>
{tbl(["USD to INR", "24K per gram in USD (example)", "24K per gram in INR", "Per 10 g in INR"], _fx_rows, "Example: the same dollar price at three rupee rates")}
<p>A 4% fall in the rupee raises the local price by about 4% even when the world price does not move. The same applies to the pound, the naira, the lira or any currency not pegged to the dollar. Gulf currencies such as the dirham and the riyal are pegged to the dollar, so their gold prices track the dollar price closely.</p>

<h2>How to follow these drivers</h2>
<p>You do not need to watch every indicator. Our <a href="/gold-market-report/">daily gold market report</a> records what moved the price each day, with sources, <a href="/guides/gold-price-2026/">Gold in 2026: the year in data</a> gives the quarterly averages and the year's highs and lows in local units, and the <a href="/guides/gold-spot-price-explained/">spot price guide</a> explains the benchmark itself. To see your local price, use the <a href="/gold-price/">live gold price</a> in 36 currencies, and read <a href="/guides/how-to-track-the-gold-price/">how to track the gold price</a> for the benchmarks banks and dealers use. If you only need to know when the price reaches a level you choose, see <a href="/guides/how-to-set-a-gold-price-alert/">how to set a gold price alert</a>. None of these tools tell you whether to buy or sell. For personal decisions, speak to a licensed adviser.</p>''',
      faqs=[("What is the biggest factor in the price of gold?", "No single factor always dominates. Interest rates and the US dollar have long been the main influences, but central bank buying of more than 1,000 tonnes a year from 2022 to 2024, and 863 tonnes in 2025, made it a major source of demand, according to the World Gold Council."),
            ("Why does gold go up when interest rates fall?", "Gold pays no interest, so lower real interest rates reduce the return given up by holding it. The link is a tendency, and the Banque de France found it broke down after the start of the war in Ukraine."),
            ("Why is gold priced in US dollars?", "The world market trades gold in US dollars per troy ounce, so a weaker dollar makes gold cheaper in other currencies and a stronger dollar makes it dearer."),
            ("Why did my local gold price rise when the world price did not?", "Your currency may have weakened against the dollar, or your government may have raised duty or tax. India's duty rise to 15% on 13 May 2026 lifted local prices against the world price."),
            ("Can anyone predict the gold price?", "No one can reliably predict it. Gold Tally International explains what has moved the price in the past and does not publish forecasts.")],
      tools=[("/gold-market-signal/", "Gold Market Signal"), ("/gold-price/", "Live gold price"), ("/gold-market-report/", "Daily gold market report")],
      keyfigs=[("Central bank buying 2025", "863 t"), ("LBMA average 2025", "US$3,431/oz"), ("Record highs in 2025", "53")],
      sources=[("World Gold Council: Gold Demand Trends Q4 and full year 2025 (29 January 2026)", "https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-full-year-2025"),
               ("World Gold Council: Gold Demand Trends full year 2025, central banks", "https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-full-year-2025/central-banks"),
               ("World Gold Council: Gold Demand Trends full year 2025, investment", "https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-full-year-2025/investment"),
               ("World Gold Council: Investment Update, April 2021 (gold returns by real rate level, 2020 performance)", None),
               ("World Gold Council: Investment Update, April 2018 (correlation between gold and the US dollar)", None),
               ("World Gold Council: Gold Focus, 26 July 2024 (Indian gold import duty cut and price reaction)", None),
               ("Banque de France: How can we account for the increase in the price of gold?, Eco Notepad No. 365, 13 September 2024", None),
               ("Business Today: India hikes gold, silver import duty to 15% (13 May 2026)", "https://www.businesstoday.in/latest/economy/story/india-hikes-gold-silver-import-duty-to-15-to-curb-imports-but-industry-warns-grey-marketers-may-531170-2026-05-13"),
               ("Xinhua: India hikes import duty on gold, silver, 13 May 2026", "https://english.news.cn/asiapacific/20260513/1a86f0de8f6e48ab831e6bf605695390/c.html")],
      updated="2026-12-15", date="2026-12-09")
