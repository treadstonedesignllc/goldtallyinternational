_in_steps = [
    ("Find your purchase date and cost", "Look out the bill for each piece. For inherited or gifted gold, use the previous owner's purchase date and cost. For gold acquired before 1 April 2001, you may use its fair market value on 1 April 2001 as the cost."),
    ("Work out how long you held it", "Physical gold, jewellery, coins and bars held for more than 24 months are long term capital assets. Held for 24 months or less, the gain is short term."),
    ("Calculate the gain", "Subtract the cost of acquisition from the sale price. Indexation does not apply to gold transferred on or after 23 July 2024."),
    ("Apply the right rate", "Long term gains on transfers from 23 July 2024 are taxed at 12.5%. Short term gains are added to your total income and taxed at your normal slab rates."),
    ("Check for an exemption", "Section 54F can exempt a long term gain that is reinvested in a residential house, subject to conditions. Confirm with a tax adviser before relying on it."),
    ("Report it in your return", "Show the gain under the head capital gains in your income tax return, and keep the purchase and sale records."),
]

_ing = float(round(g(24, "INR")))  # whole rupees, so the sale price in the table is 50 times the per gram price shown
_cost_pg = 4800.0  # example purchase cost per gram, not a historical rate
_w = 50.0
_sale = _w * _ing
_cost = _w * _cost_pg
_gain = _sale - _cost
_lt = _gain * 0.125 * 1.04

guide("how-to-pay-tax-on-selling-gold-in-india", "Capital Gains Tax on Gold in India: 12.5% After 24 Months", "Tax on selling gold in India",
      "Tax on selling gold in India: held over 24 months, the gain pays 12.5% without indexation; held less, your slab rate. Inherited gold, SGBs and an example.",
      "bill", 8, EX + f'''
<p><strong>In India, gold held for more than 24 months is a long term capital asset, and the gain on selling it is taxed at 12.5%, without indexation, for transfers on or after 23 July 2024.</strong> Gold held for 24 months or less gives a short term gain, which is added to your total income and taxed at your normal slab rates. Gold jewellery counts as a capital asset even if you wear it, so the same rules apply to jewellery, coins and bars. The same rules are explained <a href="/hi/guides/how-to-pay-tax-on-selling-gold-in-india/" hreflang="hi">in Hindi</a>.</p>
<p class="callout">Tax rules change. This page reflects the Income Tax Department's published guidance as checked in December 2026. Confirm the current rates and your own position with a chartered accountant or the Income Tax Department before you file.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _in_steps)}</ol>

<h2>Is gold jewellery a capital asset?</h2>
<p>Yes. Personal effects such as clothes and furniture are not capital assets, but the Income Tax Department states that jewellery and ornaments of gold, silver and platinum are capital assets even when they are kept for personal use. Selling them can therefore create a capital gain. Physical gold bars and coins are capital assets in the same way. The department's long term capital gains tutorial uses physical gold in its own worked example.</p>
<p>A few gold products are excluded from the definition of capital asset: the gold bonds issued in 1977 and 1980, Gold Deposit Bonds, and deposit certificates under the Gold Monetisation Scheme, 2015.</p>

<h2>Short term or long term: the 24 month rule</h2>
<p>The holding period decides which rate applies. According to the Income Tax Department, an asset held for more than 24 months is long term, while listed shares, equity fund units and similar listed securities become long term after 12 months. For transfers made before 23 July 2024, the general period was 36 months.</p>
{tbl(["Physical gold sold", "Long term if held", "Long term rate", "Indexation"], [
    ["Before 23 July 2024", "More than 36 months", "20%", "Allowed"],
    ["On or after 23 July 2024", "More than 24 months", "12.5%", "Not allowed"],
], "Long term capital gains tax on physical gold in India")}
<p>Short term gains on assets other than listed equity, including gold and silver, are charged at the normal rates that apply to your total income. Deductions under sections 80C to 80U can be claimed against them. In its own illustration for the 2025 to 26 financial year, the department uses the old regime slabs for a resident individual under 60:</p>
{tbl(["Total income", "Rate in the department's illustration"], [
    ["Up to ₹2.5 lakh", "Nil"],
    ["₹2.5 lakh to ₹5 lakh", "5%"],
    ["₹5 lakh to ₹10 lakh", "20%"],
    ["Above ₹10 lakh", "30%"],
    ["Health and education cess", "4% of the tax"],
], "Slab rates used in the Income Tax Department illustration for short term capital gains, FY 2025 to 26, old regime")}
<p>These are the rates used in that illustration, not necessarily the ones that apply to you. Check which tax regime you are in and its current slabs.</p>
<p>Gold exchange traded funds and gold mutual funds have their own holding period and rate rules, which depend on how the fund is classified and when you bought the units. Check the tax note from your fund house and the current law before you sell. Our guide to <a href="/guides/gold-etfs-explained/">gold ETFs</a> explains how the funds work.</p>

<h2>A worked example</h2>
<p>Suppose you bought 50 g of 24K gold bars at an <strong>example</strong> cost of {money(_cost_pg, "INR", 0)} per gram and sold them more than 24 months later, after 23 July 2024, at our example price of {money(_ing, "INR", 0)} per gram. These are illustrative figures, not historical rates.</p>
{tbl(["Item", "Example figure"], [
    ["Sale price, 50 g at the example price", money(_sale, "INR", 0)],
    ["Cost of acquisition, 50 g at the example cost", money(_cost, "INR", 0)],
    ["Long term capital gain", money(_gain, "INR", 0)],
    ["Tax at 12.5% plus 4% cess", money(_lt, "INR", 0)],
    ["If sold within 24 months", money(_gain, "INR", 0) + " added to income at your slab rates"],
], "Example capital gains tax on selling 50 g of gold in India")}
<p>The <a href="/tools/gold-value-calculator/">gold value calculator</a> shows what your gold is worth at today's rate, and the <a href="/gold-price/inr/">gold price in India</a> page gives the current rate per gram and per 10 g.</p>

<h2>What is the cost of inherited or gifted gold?</h2>
<p>When you receive gold by gift or inheritance, the Income Tax Department treats the cost to the previous owner as your cost of acquisition, and the time the previous owner held it is added to your own holding period. Gold that a parent bought many years ago is therefore usually long term when you sell it.</p>
<p>For gold acquired before 1 April 2001, you may take its fair market value on 1 April 2001 as the cost instead of the original price. Keep evidence of that value, such as a valuation report. Our guide on <a href="/guides/how-to-value-inherited-gold/">valuing inherited gold</a> covers listing and weighing a collection.</p>

<h2>Which gold transactions are not treated as a sale?</h2>
<ul>
<li><strong>Sovereign Gold Bond redemption.</strong> From 1 April 2026, the gain on redemption is exempt only for an individual who subscribed at the original issue and held the bond until maturity (section 70(1)(x) of the Income-tax Act, 2025, as reported by Business Today and NISM). Premature redemption and bonds bought on the exchange are taxed as capital gains. See <a href="/guides/how-to-redeem-sovereign-gold-bonds/">how to redeem Sovereign Gold Bonds</a>.</li>
<li><strong>Electronic Gold Receipts.</strong> Converting physical gold into an Electronic Gold Receipt, or converting the receipt back into physical gold, is not a transfer under section 47(viid). The holding period of the original gold carries over.</li>
</ul>

<h2>Can reinvesting in a house reduce the tax?</h2>
<p>Section 54F can exempt a long term gain on an asset other than a house, such as gold, when the sale proceeds are reinvested in a residential house, subject to conditions. The exemption is not available if you own more than one house on the date of the sale. Gains you have not yet invested can be deposited in the Capital Gains Accounts Scheme before the due date of your return. The conditions are detailed, so confirm your case with a tax adviser.</p>

<h2>What changed with the Income-tax Act, 2025?</h2>
<p>The Income-tax Act, 2025 came into force on 1 April 2026 and replaced the Income-tax Act, 1961. Parliament passed it on 12 August 2025, it received assent on 21 August 2025, and the Income-tax Rules, 2026 were notified on 20 March 2026. The department says the new Act simplifies the law without altering the underlying tax policy. Apart from the Sovereign Gold Bond rule, the section numbers on this page (47(viid), 54F, 112) are from the 1961 Act, and the numbering changed under the 2025 Act, so confirm the current provisions before you file.</p>

<h2>How do you report the sale?</h2>
<p>Show the gain under the head capital gains in your income tax return for the year of the sale, with the dates of purchase and sale, the sale value and the cost. Keep the purchase bill, the sale bill or bank record of the payment, and any valuation report. For hallmark, HUID and GST checks when you buy, read <a href="/guides/how-to-buy-gold-in-india/">how to buy gold in India</a>, for how buyers in India price old gold, the BIS rules on unhallmarked pieces and the Rs 2 lakh cash rule, read <a href="/guides/selling-gold-in-india/">selling gold in India</a>, and for getting a fair price when you sell, read <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">the best place to sell gold jewellery</a> and <a href="/guides/how-to-sell-gold-safely/">how to sell gold safely</a>.</p>''',
      faqs=[("How much tax do I pay on selling gold in India?", "For transfers on or after 23 July 2024, gold held more than 24 months is taxed at 12.5% on the gain, without indexation, plus cess. Gold held for 24 months or less is taxed at your normal slab rates."),
            ("Is there tax on selling inherited gold?", "Tax is due on the gain when you sell it. The cost is the previous owner's cost, and their holding period counts towards yours, so the gain is usually long term."),
            ("Can I still use indexation on gold?", "Not for gold transferred on or after 23 July 2024. The Income Tax Department keeps indexation for transfers after that date only for land or buildings acquired before 23 July 2024 by resident individuals and HUFs, who pay the lower of the tax with and without indexation."),
            ("Is the gain on Sovereign Gold Bonds taxable on redemption?", "From 1 April 2026, only if you subscribed at the original issue and held the bond until maturity. Premature redemption, even after the fifth year, and bonds bought on the exchange give a taxable capital gain."),
            ("Is gold jewellery I wear taxed when I sell it?", "Yes, a gain can be taxed. The Income Tax Department treats gold, silver and platinum jewellery as capital assets even when kept for personal use.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/inr/", "Gold price in India today"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator")],
      keyfigs=[("Long term after", "24 months"), ("Long term rate", "12.5%"), ("Rule in force from", "23 July 2024")],
      howto=_in_steps, date="2026-12-10", updated="2026-12-30", cat="howto",
      sources=[("Income Tax Department: Tax on long-term capital gains (tutorial, as amended by Finance Act 2025)", "https://incometaxindia.gov.in/Tutorials/15-%20LTCG.pdf"),
               ("Income Tax Department: Section 112, tax on long-term capital gains", "https://www.incometaxindia.gov.in/w/section-112-63"),
               ("Income Tax Department: Tax on short-term capital gains", "https://www.incometaxindia.gov.in/w/tax-on-short-term-capital-gains%E2%80%8B"),
               ("Income Tax Department: Income under the head capital gains", "https://incometaxindia.gov.in/Documents/Left%20Menu/income-from-capital-gains.htm"),
               ("Income Tax Department: Capital gains", "https://incometaxindia.gov.in/w/capital-gain"),
               ("Income Tax Department: Income-tax Act, 2025 comes into force from 1 April 2026 (press release)", "https://www.incometaxindia.gov.in/documents/d/guest/press-release-income-tax-act-2025-comes-into-force-from-01-april-2026-pdf"),
               ("Business Today: SGB exemption limited to original subscribers held to maturity, from 1 April 2026", "https://www.businesstoday.in/personal-finance/investment/story/up-to-39-tax-on-sgb-gains-investors-face-up-tough-tax-trap-after-budget-2026-clarifies-exemption-rules-514178-2026-02-02"),
               ("NISM: How Budget 2026 changes Sovereign Gold Bond taxation", "https://www.nism.ac.in/blog/how-budget-2026-changes-sovereign-gold-bond-sgb-taxation")],
      corrections=[("2026-12-30", "In the worked example, the sale price of 50 g was worked out from the unrounded example price per gram, so it did not equal 50 times the price per gram shown in the text (for example ₹506,680 against 50 x ₹10,134 = ₹506,700). The example now uses the price per gram in whole rupees, so the sale price, the gain and the tax follow from the figures on the page."),
                   ("2026-12-10", "Updated Sovereign Gold Bond redemption to the rule in force from 1 April 2026, corrected the Gold Monetisation Scheme year to 2015 and narrowed the indexation answer to land or buildings acquired before 23 July 2024.")])
