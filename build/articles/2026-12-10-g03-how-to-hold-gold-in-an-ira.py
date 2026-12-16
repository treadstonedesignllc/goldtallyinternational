_ira_steps = [
    ("Check what the IRS allows", "IRA money may not buy collectibles. Gold is allowed only as certain coins described in 31 USC 5112, coins issued under the laws of a US state, or bullion of the required fineness."),
    ("Open a self directed IRA with a trustee", "A bank or an IRS approved non bank trustee must keep physical possession of IRA bullion, so the account has to be with a trustee that accepts metals."),
    ("Move money in by contribution, transfer or rollover", "Contributions are capped each year. If you take a distribution and roll it over yourself, the IRS says the rollover must be completed by the 60th day after you receive it."),
    ("Get every cost in writing", "Ask the dealer for the price compared with the gold value and the buy back price, and ask the trustee for its account, storage and insurance fees."),
    ("Keep the metal with the trustee", "Do not take the coins or bars home. The US Tax Court held in 2021 that coins kept in the owner's home safe were taxable distributions."),
    ("Check the seller and get personal advice", "Retail metal dealers are not federally regulated. Check the seller with your state regulator and speak to a licensed adviser before moving retirement money."),
]

_pg = g()
_spread_rows = []
for _m in (0.0, 0.30, 1.00, 3.00):
    _val = 7500 / (1 + _m)
    _spread_rows.append([f"{_m * 100:.0f}% above gold value", money(7500, dp=0), money(_val, dp=0), f"{_val / _pg:,.1f} g", money(7500 - _val, dp=0)])

guide("how-to-hold-gold-in-an-ira", "Gold IRA rules: what the IRS allows and how it works", "Gold IRA rules",
      "Gold IRA rules explained: which gold coins and bullion the IRS allows, why a trustee must hold it, 2026 and 2027 limits, the home storage case, fees and scam warnings.",
      "sell", 9, EX + f'''
<p><strong>Under US tax law, an IRA may not invest in collectibles, but it may hold certain gold coins and gold bullion of a set fineness, as long as a bank or an IRS approved non bank trustee keeps physical possession of the metal.</strong> If the IRA buys a collectible, or the owner keeps the gold at home, the IRS treats its cost as a distribution, which is generally taxed as ordinary income and may carry a 10% additional tax. A "gold IRA" is not a separate kind of account: it is a dealer's name for a self directed IRA that holds metal.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _ira_steps)}</ol>

<h2>What does the IRS allow in an IRA?</h2>
<p>Section 408(m) of the Internal Revenue Code defines collectibles to include any metal or gem and any stamp or coin. According to the IRS, there are three exceptions that matter for gold:</p>
<ul>
<li>certain gold, silver or platinum coins described in 31 USC 5112;</li>
<li>coins issued under the laws of any US state;</li>
<li>gold, silver, platinum or palladium bullion of a certain fineness, but only if a bank or an approved non bank trustee has physical possession of it.</li>
</ul>
<p>The IRS links the fineness test for bullion to the fineness required for delivery under a regulated futures contract. It does not publish a list of approved products, so ask the trustee which coins and bars it accepts before anything is bought. Our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page explains fineness marks such as 999.9 and the troy ounce.</p>
<p>The IRS states that the same rule applies when the IRA owns a limited liability company that buys the gold. Placing an LLC between the IRA and the metal does not remove the trustee requirement.</p>

<h2>What happens if the rules are broken?</h2>
<p>When an IRA acquires a collectible, the IRS treats the amount invested as distributed to the owner in that year. The distribution equals the cost of the item, is generally taxed as ordinary income, and a 10% additional tax may also apply.</p>

<h3>The 2021 home storage case</h3>
<p>In McNulty v. Commissioner, 157 T.C. No. 10 (2021), the US Tax Court looked at a self directed IRA that owned an LLC. The LLC bought American Eagle gold coins, which were shipped to the owner's home and kept in a safe there. As reported by the Journal of Accountancy, the court held that her physical control of the coins made their cost taxable distributions, stating that personal control over IRA assets by the owner is against the very nature of an IRA. It rejected the argument that the trustee custody rule applies only to bullion and not to coins, and upheld accuracy related penalties.</p>
{tbl(["Year", "Distribution found by the court", "Tax deficiency"], [
    ["2015", "$374,000", "$250,558"],
    ["2016", "$37,380", "$18,094"],
], "McNulty v. Commissioner: amounts reported by the Journal of Accountancy")}
<p>Offers of a "home storage gold IRA" run against this ruling and against the IRS requirement that a trustee hold the metal.</p>

<h2>How much can go into an IRA in 2026 and 2027?</h2>
<p>The annual contribution limit applies whatever the IRA holds, metal included. The IRS announced the 2026 figures on 13 November 2025 and the 2027 figures on 12 November 2026: the IRA limit stays at $7,500 for 2027 and the catch up contribution for people aged 50 and over stays at $1,100.</p>
{tbl(["Limit", "2025", "2026", "2027"], [
    ["IRA contribution limit", "$7,000", "$7,500", "$7,500"],
    ["Extra catch up contribution, age 50 and over", "$1,000", "$1,100", "$1,100"],
], "IRA contribution limits for 2025 to 2027 (IRS, IR-2025-111 and IR-2026-136)")}
<p>Larger sums usually reach a self directed IRA by moving existing retirement money. If you receive a distribution and roll it into another IRA yourself, the IRS says the rollover must be completed by the 60th day after you receive it. The CFTC, FINRA and the North American Securities Administrators Association warned in March 2024 that fraudulent dealers often push people to roll retirement plans into metals. Confirm the current limits and rollover rules with the IRS or a tax adviser before acting.</p>

<h2>What does a gold IRA cost?</h2>
<p>There are two layers of cost. The first is the price of the metal compared with the value of the gold it contains. The CFTC says spreads on metals sold for IRAs can range from 30 to 300 percent or more. FINRA reports that some fraudulent dealers charged spreads above 300 percent and that some victims lost one third to one half of their savings to markups and fees. The second layer is the account itself: the CFTC notes that storage, insurance and administration fees may apply, and FINRA says self directed IRA fees are typically higher than those of ordinary IRAs.</p>
<p>The table shows what a $7,500 contribution would buy in gold at different markups, using our <strong>example</strong> price of {money(_pg)} per gram of pure gold. The markups are illustrations within the range the CFTC describes, not quotes from any seller.</p>
{tbl(["Price paid", "Amount spent", "Gold value received (example)", "Pure gold (example)", "Lost to the markup"], _spread_rows, "Example: effect of dealer markups on a $7,500 IRA purchase")}
<p>Ask for the dealer's price per ounce, then compare it with the <a href="/gold-price/usd/">gold price in US dollars</a> today. The <a href="/tools/gold-value-calculator/">gold value calculator</a> gives the melt value of any coin or bar from its weight and purity, and our guide to the <a href="/guides/gold-premium-over-spot/">premium over spot</a> shows how to turn a quote into a percentage. FINRA also suggests asking what the dealer will pay to buy the metal back.</p>

<h2>What regulators warn about</h2>
<ul>
<li><strong>No federal regulator for dealers.</strong> FINRA says retail metal dealers are not federally regulated and suggests checking a dealer with your state regulator.</li>
<li><strong>Coins sold as special.</strong> The CFTC says only certain bullion coins can go in an IRA. FINRA calls "semi numismatic" a made up term used to sell coins at higher markups.</li>
<li><strong>Tax claims.</strong> The CFTC says there are no special tax breaks for self directed IRAs compared with other IRAs.</li>
<li><strong>Advice from salespeople.</strong> The CFTC says a salesperson who gives investment advice must be registered.</li>
<li><strong>Scale of losses.</strong> According to the CFTC, its cases over the past decade involved dealers selling more than $500 million of overpriced metals, and these schemes are a particular threat to self directed IRA holders.</li>
</ul>
<p>Our guide to <a href="/guides/how-to-avoid-gold-scams/">gold scams</a> lists further warning signs.</p>

<h2>Is there another way to hold gold in an IRA?</h2>
<p>FINRA points out that exchange traded products backed by gold can be held in an ordinary IRA as a regulated alternative to physical metal. They trade through a broker and carry a yearly expense ratio, and you own fund units rather than coins or bars. See <a href="/guides/gold-etfs-explained/">gold ETFs explained</a> for how they work and what they cost. Gold held outside a retirement account follows different rules: <a href="/guides/how-to-buy-gold-in-the-usa/">how to buy gold in the US</a> covers dealers and sales tax, and <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-us/">tax on selling gold in the US</a> covers the collectibles rate on gains.</p>
<p>This page explains the rules and does not suggest whether gold belongs in your retirement savings or how much. For a personal decision, speak to a licensed financial adviser or tax professional.</p>''',
      faqs=[("Can I keep my IRA gold at home?", "No. The IRS says IRA bullion must be in the physical possession of a bank or an approved non bank trustee. In McNulty v. Commissioner (2021) the US Tax Court held that coins kept in the owner's home safe were taxable distributions."),
            ("What gold is allowed in an IRA?", "Certain gold coins described in 31 USC 5112, coins issued under the laws of a US state, and gold bullion of the fineness the IRS requires, held by a trustee. Ask the trustee which products it accepts."),
            ("What happens if my IRA buys a collectible coin?", "The IRS treats the cost as a distribution in the year of purchase. It is generally taxed as ordinary income and a 10% additional tax may apply."),
            ("How much can I put into an IRA in 2026?", "The IRS limit for 2026 is $7,500, plus a $1,100 catch up contribution for people aged 50 and over. The IRS announced on 12 November 2026 that both figures stay the same for 2027."),
            ("Is a gold IRA a special type of account?", "No. FINRA says gold IRA is a label dealers use for a self directed IRA that holds metal. The CFTC says there are no special tax breaks for self directed IRAs.")],
      tools=[("/gold-price/usd/", "Gold price in US dollars"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/guides/gold-facts-and-figures/", "Gold facts and figures")],
      keyfigs=[("IRA limit 2026 and 2027", "$7,500"), ("Catch up, 50 and over", "$1,100"), ("Rollover deadline", "60 days")],
      howto=_ira_steps, date="2026-12-10", updated="2026-12-16", cat="howto",
      sources=[("IRS: Retirement plans FAQs regarding IRAs", "https://www.irs.gov/retirement-plans/retirement-plans-faqs-regarding-iras"),
               ("IRS: Investments in collectibles in individually directed qualified plan accounts", "https://www.irs.gov/retirement-plans/investments-in-collectibles-in-individually-directed-qualified-plan-accounts"),
               ("IRS: 401(k) limit increases to $24,500 for 2026, IRA limit increases to $7,500 (IR-2025-111, 13 November 2025)", "https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500"),
               ("IRS: 401(k) limit increases to $25,500 for 2027, IRA limit remains $7,500 (IR-2026-136, 12 November 2026)", "https://www.irs.gov/newsroom/401k-limit-increases-to-25500-for-2027-ira-limit-remains-7500"),
               ("Journal of Accountancy: Don't try this at home, on McNulty v. Commissioner (March 2022)", "https://www.journalofaccountancy.com/issues/2022/mar/gold-coins-taxpayer-home-taxable-ira-distributions.html"),
               ("CFTC: Lies versus facts, the truth behind gold and silver IRA scams (March 2024)", "https://www.cftc.gov/sites/default/files/2024/03/MetalsIRALies_0.pdf"),
               ("CFTC: Joint effort launches to warn retirees about precious metals fraud (release 8881-24, 20 March 2024)", "https://www.cftc.gov/PressRoom/PressReleases/8881-24"),
               ("FINRA: 10 things to ask before buying physical gold, silver or other metals", "https://www.finra.org/investors/insights/buying-physical-gold-or-other-metals")])
