_dv_steps = [
    ("Write down what you hold now", "List your cash, shares, bonds, property and any gold, with the current value of each, so you can see your starting mix."),
    ("Read what the research tests", "Look at the allocations that published studies model, such as the 2.5% to 10% gold weights tested by the World Gold Council, and note the assumptions behind them."),
    ("Choose the form of gold", "Compare bars, coins, gold ETFs and savings plans on premium, yearly fees, storage and how quickly you can sell."),
    ("Set a target share and a review date", "Decide the share you want gold to make up and when you will check it, for example once a year."),
    ("Rebalance when the mix drifts", "If gold rises or falls enough to move away from your target, direct new money to the part that has fallen behind, or trim the part that has grown."),
    ("Take personal advice for the decision", "A licensed financial adviser can look at your income, debts, timescale and tax position, which no general guide can do."),
]

_dv_v = 100000 * 0.05

guide("how-to-diversify-with-gold", "How Much Gold in a Portfolio? Research Tests 2.5% to 10%", "Gold in a portfolio",
      "How much of a portfolio should be gold? Research tests 2.5% to 10%. Model weights by market, central bank gold shares, risks and how rebalancing works.",
      "karat", 9, f'''
<p><strong>There is no single correct amount of gold in a portfolio.</strong> The World Gold Council's 2026 research models gold allocations of 2.5%, 5%, 7.5% and 10% in sample portfolios and finds that the amount that worked best depended on the rest of the portfolio and on market conditions. This guide explains what that research shows, how much gold central banks hold, gold's main risks, and how investors keep a chosen mix in place. It does not tell you what share to hold.</p>

<h2>Step by step: how investors approach a gold allocation</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _dv_steps)}</ol>

<h2>What does the World Gold Council research test?</h2>
<p>The World Gold Council (WGC) is the market development body for the gold industry, so its research comes from an organisation that promotes gold. It is still the most widely cited source on the question, and it publishes its method.</p>
<p>In <a href="https://www.gold.org/goldhub/research/gold-strategic-asset-2026-edition/20450" rel="noopener" target="_blank">Gold as a strategic asset: 2026 edition</a>, published on 4 February 2026 with data to 31 December 2025, the WGC adds gold weights of 2.5%, 5%, 7.5% and 10% to hypothetical US dollar portfolios labelled defensive, moderate and aggressive. It reports that the higher the risk in a portfolio, the larger the gold weight its model selected, and that the right amount varies with each investor's other choices. In one table, five year annualised volatility for a sample portfolio was 9.8% without gold and 9.5% with a 5% gold weight.</p>
<p>On 4 December 2026 the WGC published a follow up that ran a portfolio of US shares, US Treasuries and gold, starting from 60% shares and 40% bonds and allowing gold between 0% and 10%. The weight its optimiser picked changed sharply with conditions:</p>
{tbl(["Market conditions in the study", "Gold weight chosen by the model"], [
    ["Risk on (shares rising strongly)", "1%"],
    ["Quantitative tightening style", "2%"],
    ["Risk off (shares falling)", "4%"],
    ["Quantitative easing style", "9%"],
    ["Whole history tested", "6%"],
], "Model gold weights by market regime, World Gold Council, December 2026")}
<p>Source: <a href="https://www.gold.org/goldhub/gold-focus/2026/12/you-asked-we-answered-what-golds-optimal-portfolio-weight-various-macro" rel="noopener" target="_blank">World Gold Council, 4 December 2026</a>. The WGC calls these figures illustrative and says the lesson is not to jump between exact percentages. They are model outputs based on past data, not a forecast and not a recommendation for anyone.</p>

<h2>How much gold do central banks hold?</h2>
<p>Central banks are among the largest holders of gold, and their reserve mix is often quoted in this debate. Their aims (backing a currency, holding an asset with no issuer) differ from a household's, so these figures show practice, not a model to copy.</p>
{tbl(["Holder", "Gold held", "Share of total reserves", "Data date"], [
    ["All countries (official sector)", "36,520.7 t", "26.7%", "Nov 2025"],
    ["United States", "8,133.5 t", "82.6%", "Oct 2025"],
    ["Germany", "3,350.3 t", "82.5%", "Oct 2025"],
    ["China", "2,306.3 t", "8.6%", "Dec 2025"],
    ["India", "880.2 t", "17.5%", "Dec 2025"],
], "Official gold holdings, World Gold Council table based on IMF International Financial Statistics, February 2026")}
<p>Figures are from the World Gold Council's <a href="https://www.gold.org/goldhub/data/official-gold-reserves" rel="noopener" target="_blank">official gold reserves</a> table, which uses IMF data. The share of reserves rises and falls with the gold price as well as with buying, so a high percentage can reflect price gains. The Reserve Bank of Australia said in December 2026 that rising prices had taken gold to 22% of its reserves, and it <a href="/guides/reserve-bank-of-australia-gold-sale/">sold about 36 tonnes</a> to bring the share back toward a new 10% benchmark. A later WGC note put China at about 2,387 t, or about 9% of reserves, at the end of August 2026.</p>

<h2>What are the risks of holding gold?</h2>
<ul>
<li><strong>No income.</strong> The WGC itself notes that gold pays no regular income, so any return depends on the price.</li>
<li><strong>Large swings.</strong> According to the WGC, gold gained close to 30% in 2010 and lost close to 30% in 2013, and it has underperformed over some medium term periods.</li>
<li><strong>Costs.</strong> FINRA and the CFTC point out that dealers sell above spot and buy back below it, and that storage, insurance and fees reduce returns. See <a href="/guides/gold-premium-over-spot/">the premium over spot</a>.</li>
<li><strong>Weak regulation for some routes.</strong> Retail metal dealers and some digital gold apps sit outside financial regulation in many countries. ETFs listed on an exchange fall under a securities regulator.</li>
</ul>

<h2>What does a percentage mean in money?</h2>
<p>A share is easier to judge in money. The table below shows simple arithmetic for a portfolio of 100,000 in any currency. It is an example of the calculation, not a suggested amount.</p>
{tbl(["Gold share", "Value in gold", "Grams of pure gold at our example price"], [
    [f"{p}%", f"{100000 * p / 100:,.0f}", f"{100000 * p / 100 / g():,.1f} g"] for p in (2.5, 5, 7.5, 10)
], "Example: gold share of a 100,000 portfolio")}
<p>The gram column uses our <strong>example</strong> price of {money(g())} per gram, so it assumes the portfolio is in US dollars. A 5% share of 100,000 is {_dv_v:,.0f}, which at that example price buys about {_dv_v / g():,.1f} g of pure gold before premiums and fees. The <a href="/tools/gold-value-calculator/">gold value calculator</a> and the <a href="/gold-price/">live gold price</a> page give today's figures in your currency. If you are starting with a small sum, <a href="/guides/how-to-invest-in-gold-with-little-money/">how to invest in gold with little money</a> compares the costs of the low-minimum routes.</p>

<h2>How does rebalancing work?</h2>
<p>FINRA describes <a href="https://www.finra.org/investors/learn-to-invest/key-investing-concepts/rebalancing-your-portfolio" rel="noopener" target="_blank">rebalancing</a> as regular adjustments that keep a portfolio at its target mix. It names three ways: send new money to the asset classes that have fallen behind, add new investments to them, or sell part of the ones that have grown and reinvest in the rest. FINRA says there is no official timetable, though a yearly review is common. Selling may create tax, so check the rules in your country first.</p>
<p>Gold that rose sharply can end up a larger share than you planned, and gold that fell can shrink below it. A fixed review date keeps that drift visible.</p>

<h2>Which form of gold?</h2>
<p>The form changes cost and risk more than most people expect. Physical bars and coins carry a one off premium and need storage; <a href="/guides/how-to-buy-gold-bars/">how to buy gold bars</a> covers sizes, refiners and premiums. Gold ETFs charge a yearly fee but trade like shares. Savings plans spread purchases over time. Our guide on <a href="/guides/how-to-invest-in-gold/">how to invest in gold</a> compares the routes, <a href="/guides/gold-etfs-explained/">gold ETFs explained</a> covers fund structure and fees, and <a href="/guides/how-to-start-a-gold-savings-plan/">how to start a gold savings plan</a> explains regular buying. If you are weighing gold against silver, <a href="/guides/how-to-buy-silver-vs-gold/">gold or silver investment</a> sets out how the two metals differ, and <a href="/guides/how-to-think-about-gold-and-inflation/">is gold a hedge against inflation?</a> looks at the long run record. To follow the price after you buy, read <a href="/guides/how-to-track-the-gold-price/">how to track the gold price</a>.</p>
<p>This guide is general information. It does not recommend any allocation, product or provider and does not predict prices. For a decision about your own money, speak to a licensed financial adviser.</p>''',
      faqs=[("What percentage of a portfolio should be in gold?", "There is no single answer. The World Gold Council's 2026 research tests gold weights of 2.5% to 10% in sample portfolios and finds the best amount depends on the rest of the portfolio and market conditions. A licensed adviser can look at your own position."),
            ("How much gold do central banks hold?", "About 36,520.7 tonnes in total, or 26.7% of global reserves, according to the World Gold Council table based on IMF data for November 2025."),
            ("Does gold pay any income?", "No. Gold pays no interest or dividend, so any return comes only from a change in price, less your buying, storage and selling costs."),
            ("How often should a portfolio be rebalanced?", "FINRA says there is no official timetable, though many investors review once a year. Rebalancing can trigger tax, so check local rules before selling."),
            ("Is gold always a safe asset?", "No. According to the World Gold Council, gold rose close to 30% in 2010 and fell close to 30% in 2013, and it has underperformed over some medium term periods.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/gold-savings-planner/", "Gold Savings Planner"), ("/gold-price/", "Live gold price")],
      keyfigs=[("WGC weights tested", "2.5% to 10%"), ("Central bank gold", "36,520.7 t"), ("Share of global reserves", "26.7%")],
      howto=_dv_steps, date="2026-12-09", updated="2026-12-14", cat="howto",
      sources=[('World Gold Council: Gold as a strategic asset, 2026 edition (4 February 2026)', 'https://www.gold.org/goldhub/research/gold-strategic-asset-2026-edition/20450'),
               ("World Gold Council: You asked, we answered, gold's optimal portfolio weight in various macro scenarios (4 December 2026)", 'https://www.gold.org/goldhub/gold-focus/2026/12/you-asked-we-answered-what-golds-optimal-portfolio-weight-various-macro'),
               ('World Gold Council: official gold reserves (IMF data)', 'https://www.gold.org/goldhub/data/official-gold-reserves'),
               ('FINRA: rebalancing your portfolio', 'https://www.finra.org/investors/learn-to-invest/key-investing-concepts/rebalancing-your-portfolio')])
