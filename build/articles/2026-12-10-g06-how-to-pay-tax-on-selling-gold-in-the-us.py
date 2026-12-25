_ustx_steps = [
    ("Find your cost basis", "Start with what you paid for the gold, including the dealer premium, commissions and other costs of buying it. For inherited gold, the basis is generally the fair market value on the date of death."),
    ("Check your holding period", "Gold held more than one year gives a long term gain or loss. Gold held one year or less gives a short term result, taxed as ordinary income."),
    ("Work out the gain or loss", "Subtract your basis from what you received on the sale, after any selling costs."),
    ("Apply the collectibles rate", "Long term gains on gold coins and bullion are collectibles gains, taxed at a maximum rate of 28% rather than the usual 0%, 15% or 20%."),
    ("Check the net investment income tax", "If your modified adjusted gross income is above the threshold for your filing status, a further 3.8% may apply."),
    ("Report the sale", "Report it on Form 8949 and Schedule D of Form 1040, whether or not the dealer sent you a Form 1099-B, and keep your purchase and sale records."),
]

_oz_buy_spot = SPOT * 0.80
_oz_cost = _oz_buy_spot * 1.04
_oz_sale = SPOT * 0.99
_oz_gain = _oz_sale - _oz_cost
_ten_cost = _oz_cost * 10
_ten_sale = _oz_sale * 10
_ten_gain = _ten_sale - _ten_cost
_st_cost = SPOT * 0.95 * 1.04
_st_gain = _oz_sale - _st_cost

_ex_rows = [
    ["1 oz bar, held 3 years", money(_oz_cost), money(_oz_sale), money(_oz_gain), "Long term, collectibles", money(_oz_gain * 0.28)],
    ["10 oz of coins, held 5 years", money(_ten_cost), money(_ten_sale), money(_ten_gain), "Long term, collectibles", money(_ten_gain * 0.28)],
    ["1 oz bar, held 8 months", money(_st_cost), money(_oz_sale), money(_st_gain), "Short term, ordinary income", money(_st_gain * 0.22) + " at an illustrative 22%"],
]

guide("how-to-pay-tax-on-selling-gold-in-the-us", "Tax on selling gold in the US: rates, basis and forms", "Tax on selling gold (US)",
      "Tax on selling gold in the US: the 28% collectibles rate, short and long term rules, cost basis, the 3.8% NIIT, Form 8949 and when dealers file a 1099-B.",
      "sell", 9, EX + f'''
<p><strong>In the US, profit from selling gold coins or bullion held more than one year is a collectibles gain, taxed at a maximum federal rate of 28%, according to the IRS. Gold held one year or less is taxed as ordinary income.</strong> You pay tax only on the gain: the sale proceeds minus your cost basis, which includes the premium and commissions you paid. Sales are reported on Form 8949 and Schedule D, and a further 3.8% net investment income tax can apply to higher incomes.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _ustx_steps)}</ol>

<h2>Why gold is taxed as a collectible</h2>
<p>US tax law groups gold with art, antiques, stamps and gems. Section 408(m)(2) of the Internal Revenue Code lists "any metal or gem" and "any stamp or coin" as collectibles, and the IRS instructions for Schedule D give works of art, rugs, antiques, metals, gems, stamps, coins and alcoholic beverages as examples.</p>
<p>A point that often causes confusion: section 408(m)(3) lets an IRA hold certain coins and bullion, such as American Gold Eagles, without treating them as collectibles for IRA purposes. IRS Notice 2023-27 explains that this exception does not carry over to capital gains rates. For the rate on your gain, those same coins and bars are still collectibles. Our guide to <a href="/guides/how-to-hold-gold-in-an-ira/">holding gold in an IRA</a> covers the retirement account rules.</p>

<h2>How much tax on a gold sale: the rates</h2>
<p>Your holding period decides which rules apply. The IRS counts an asset held more than one year as long term and one year or less as short term. Net short term gains are taxed at your ordinary income tax rates.</p>
<p>For long term gains, most assets use the 0%, 15% or 20% rates. Collectibles gains are different: they are taxed at a maximum of 28%. The IRS works out the tax on these gains through the 28% Rate Gain Worksheet in the Schedule D instructions. The table shows the 2025 thresholds for the standard long term rates from IRS Topic 409, for comparison.</p>
{tbl(["Filing status (2025)", "0% rate up to", "15% rate up to", "20% rate above"], [
    ["Single", "$48,350", "$533,400", "$533,400"],
    ["Married filing jointly", "$96,700", "$600,050", "$600,050"],
    ["Head of household", "$64,750", "$566,700", "$566,700"],
    ["Married filing separately", "$48,350", "$300,000", "$300,000"],
], "2025 long term capital gains thresholds from IRS Topic 409")}
<p>These thresholds are taxable income figures for the 2025 tax year. They change each year, so check the current figures on IRS Topic 409 before you file. For the 2026 tax year, Revenue Procedure 2025-32 sets the 0% rate at taxable income up to $49,450 for single filers and married filing separately, $98,900 for married filing jointly and $66,200 for heads of household, and the 15% rate up to $545,500 (single), $306,850 (married filing separately), $613,700 (married filing jointly) and $579,600 (heads of household). For the 2027 tax year, Revenue Procedure 2026-35 (section 3.03), released on 5 November 2026, raises the 0% band to $51,050 for single filers and married filing separately, $102,100 for married filing jointly and $68,350 for heads of household, and the 15% band to $563,200, $316,800, $633,600 and $598,400 in the same order. Collectibles gains sit outside these bands and use the 28% maximum.</p>

<h2>Your cost basis: what you can subtract</h2>
<p>IRS Publication 551 says the basis of property you buy is usually its cost, plus costs of buying it such as commissions. For gold, that means the full price you paid to the dealer, including the premium over spot and any commission or other cost of buying it. The Schedule D instructions ask you to keep records showing the purchase price including commissions. Our guide to the <a href="/guides/gold-premium-over-spot/">premium over spot</a> explains how that premium is made up.</p>
<p>Three special cases:</p>
<ul>
<li><strong>Inherited gold.</strong> Publication 551 says the basis of inherited property is generally its fair market value on the date of death, or on the alternate valuation date if the estate elects it. A valuation dated to that day helps you prove the figure: see <a href="/guides/how-to-value-inherited-gold/">how to value inherited gold</a>.</li>
<li><strong>Gold received as a gift.</strong> The basis is generally the donor's adjusted basis, so ask the giver for the original invoice.</li>
<li><strong>Gold bought on a trip abroad.</strong> The basis is still what you paid, so keep the foreign jeweller's or dealer's invoice; it also proves the value when you declare the piece to US customs against your $800 exemption. See <a href="/guides/bringing-gold-to-the-usa/">US customs rules for gold brought from abroad</a>.</li>
</ul>

<h2>Worked examples</h2>
<p>These examples use our example spot price of {money(SPOT)} per troy ounce. They assume the gold was bought when spot was lower, with an example premium of 4% on purchase, and sold to a dealer at 99% of spot. The last column shows the most federal tax the 28% maximum allows on a long term gain. The short term line uses a 22% ordinary rate purely as an illustration; your own rate depends on your income.</p>
{tbl(["Example", "Cost basis", "Sale proceeds", "Gain", "Treatment", "Maximum federal tax on gain"], _ex_rows, "Worked examples of tax on selling gold in the US at example prices")}
<p>In the first case, a bar bought for {money(_oz_cost)} and sold for {money(_oz_sale)} gives a gain of {money(_oz_gain)}. At the 28% maximum, the federal tax would be no more than {money(_oz_gain * 0.28)}. If the net investment income tax also applied, 3.8% of the gain, {money(_oz_gain * 0.038)}, would be added. To value your own gold at today's price, use the <a href="/tools/gold-value-calculator/">gold value calculator</a> or the <a href="/gold-price/usd/">gold price in US dollars</a> page. The weight of a troy ounce in grams is on our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page.</p>

<h2>Losses on gold</h2>
<p>If you sell for less than your basis, you have a capital loss. According to IRS Topic 409, capital losses first offset capital gains, and if losses exceed gains you can deduct up to $3,000 a year from other income, or $1,500 if married filing separately.</p>

<h2>The 3.8% net investment income tax</h2>
<p>IRS Publication 550 says the net investment income tax is 3.8% of the lower of your net investment income or the amount by which your modified adjusted gross income exceeds a threshold. The tax is figured on Form 8960.</p>
{tbl(["Filing status", "MAGI threshold"], [
    ["Married filing jointly", "$250,000"],
    ["Married filing separately", "$125,000"],
    ["Single", "$200,000"],
    ["Head of household", "$200,000"],
], "Net investment income tax thresholds from IRS Publication 550")}

<h2>Does a gold dealer report your sale to the IRS?</h2>
<p>Some sales are reported on Form 1099-B and many are not. The IRS instructions for Form 1099-B say a broker does not need to report a sale of gold, silver, platinum or palladium in a form that is not approved by the Commodity Futures Trading Commission for trading in regulated futures contracts, or a sale of less than the minimum quantity set for such a contract. Sales to the same customer within 24 hours are added together for this test. The instructions give the example of a single gold coin, which is not reportable when every approved contract for gold coins calls for delivery of at least 25 coins. The IRS has published a correction saying this coin example is being removed from the 2025 and 2026 instructions; the general rule is unchanged.</p>
<p>Whether or not a dealer files a 1099-B does not change what you owe. A gain is taxable either way, and you report it yourself. For the practical side of selling, see <a href="/guides/how-to-sell-gold-coins/">how to sell gold coins</a> and <a href="/guides/how-to-sell-gold-bars/">how to sell a gold bar</a>.</p>

<h2>How to report the sale</h2>
<p>IRS Topic 409 says capital gains and losses are reported on Form 8949 and Schedule D of Form 1040. List each sale on Form 8949 with the dates bought and sold, the proceeds and your basis. Long term collectibles gains are then carried through the 28% Rate Gain Worksheet to line 18 of Schedule D. Keep invoices, sale receipts and any valuations for as long as the IRS can ask about the return.</p>

<h2>Gold ETFs, futures and state tax</h2>
<p>Funds are a separate case. The Schedule D instructions say that selling an interest in a partnership or trust held more than one year may give a collectibles gain. If you hold a gold exchange traded fund, read the tax section of the fund's prospectus to see how its shares are treated, and see <a href="/guides/gold-etfs-explained/">gold ETFs explained</a> for how these funds work.</p>
<p>States may also tax capital gains, at their own rates and on their own rules. Check with your state tax agency. For buying, sales tax and dealer choice, read <a href="/guides/how-to-buy-gold-in-the-usa/">how to buy gold in the US</a>.</p>
<p>The rates and thresholds on this page are those the IRS published for the 2025 tax year, plus the 2026 bands set by Revenue Procedure 2025-32 and the 2027 bands set by Revenue Procedure 2026-35 where the text names those years. Confirm the current figures before you file, and speak to a tax professional about your own situation. For when dealers file Form 8300 or 1099-B, see <a href="/guides/how-to-know-when-gold-dealers-report-to-the-irs/">do gold dealers report to the IRS</a>, and for the selling process, <a href="/guides/how-to-sell-gold-in-the-usa/">how to sell gold in the USA</a>, and for the checks that apply anywhere, <a href="/guides/how-to-sell-gold-safely/">how to sell gold safely</a>.</p>''',
      faqs=[("What is the tax rate on selling gold in the US?", "Long term gains on gold coins and bullion are collectibles gains, taxed at a maximum federal rate of 28%. Gold held one year or less is taxed at ordinary income rates. The 3.8% net investment income tax may also apply."),
            ("Are American Gold Eagles taxed as collectibles?", "Yes, for capital gains. IRS Notice 2023-27 explains that coins and bullion an IRA may hold under section 408(m)(3) are still collectibles for the capital gains rate."),
            ("Do I pay tax if the dealer does not send a 1099-B?", "Yes. A gain is taxable whether or not a Form 1099-B is filed. You report the sale on Form 8949 and Schedule D yourself."),
            ("What is the cost basis of inherited gold?", "According to IRS Publication 551, it is generally the fair market value on the date of death, or the alternate valuation date if the estate elects it."),
            ("Can I deduct a loss on gold?", "Capital losses offset capital gains. If losses exceed gains, IRS Topic 409 allows up to $3,000 a year against other income, or $1,500 if married filing separately.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/usd/", "Gold price in US dollars"), ("/tools/gold-unit-converter/", "Unit Converter")],
      keyfigs=[("Collectibles rate (maximum)", "28%"), ("Long term holding", "More than 1 year"), ("Net investment income tax", "3.8%")],
      howto=_ustx_steps, date="2026-12-10", updated="2026-12-20", cat="howto",
      sources=[("IRS: Topic no. 409, Capital gains and losses", "https://www.irs.gov/taxtopics/tc409"),
               ("IRS: Instructions for Schedule D (Form 1040) (2025)", "https://www.irs.gov/pub/irs-pdf/i1040sd.pdf"),
               ("IRS: Notice 2023-27, Treatment of certain nonfungible tokens as collectibles", "https://www.irs.gov/pub/irs-drop/n-23-27.pdf"),
               ("IRS: Publication 550 (2025), Investment income and expenses", "https://www.irs.gov/pub/irs-pdf/p550.pdf"),
               ("IRS: Instructions for Form 1099-B", "https://www.irs.gov/instructions/i1099b"),
               ("IRS: Correction to the 2025 and 2026 Instructions for Form 1099-B, sales of precious metals", "https://www.irs.gov/forms-pubs/correction-to-the-2025-and-2026-instructions-for-form-1099-b-page-5-under-sales-of-precious-metals"),
               ("IRS: Revenue Procedure 2025-32, 2026 inflation adjustments", "https://www.irs.gov/pub/irs-drop/rp-25-32.pdf"),
               ("IRS: Revenue Procedure 2026-35, 2027 inflation adjustments (section 3.03, maximum capital gains rate amounts)", "https://www.irs.gov/pub/irs-drop/rp-26-35.pdf"),
               ("IRS: Publication 551, Basis of assets", "https://www.irs.gov/publications/p551")])
