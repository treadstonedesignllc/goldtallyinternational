_sgb_steps = [
    ("Find your bond's issue date", "Check your holding statement, demat account or certificate for the series name and issue date. Early redemption opens after the fifth year from that date."),
    ("Note the next interest date", "Interest is paid every six months. Early redemption is only possible on one of these interest payment dates."),
    ("Apply in time", "Contact the bank, post office, SHCIL office or agent you bought through about 30 days before the interest date. The RBI says requests are accepted only if made at least one day before that date."),
    ("Check your bank details", "Redemption money goes to the bank account you gave when you applied, so make sure it is still open and correct."),
    ("Check the RBI price", "Shortly before each redemption date, the RBI publishes the price per unit in a press release. One unit is one gram of gold."),
    ("Keep the records", "Save the credit advice, the press release and your interest statements for your tax return."),
]

_sgb_prices = [
    ("SGB 2020-21 Series III", "16 Jun 2020", "16 Dec 2026", 12624),
    ("SGB 2019-20 Series I", "11 Jun 2019", "11 Dec 2026", 12894),
    ("SGB 2019-20 Series VII", "10 Dec 2019", "10 Dec 2026", 12887),
    ("SGB 2021-22 Series III", "8 Jun 2021", "8 Dec 2026", 12746),
    ("SGB 2021-22 Series VIII", "7 Dec 2021", "7 Dec 2026", 12613),
    ("SGB 2021-22 Series II", "1 Jun 2021", "1 Dec 2026", 12469),
    ("SGB 2020-21 Series II", "19 May 2020", "19 Nov 2026", 13345),
    ("SGB 2019-20 Series VI", "30 Oct 2019", "30 Oct 2026", 14213),
    ("SGB 2020-21 Series I", "28 Apr 2020", "28 Oct 2026", 14159),
    ("SGB 2021-22 Series VI", "7 Sep 2021", "7 Sep 2026", 15334),
    ("SGB 2021-22 Series V", "17 Aug 2021", "17 Aug 2026", 15295),
    ("SGB 2018-19 Series VI", "12 Feb 2019", "12 Aug 2026", 15102),
    ("SGB 2018-19 Series IV", "1 Jan 2019", "1 Jul 2026", 14086),
    ("SGB 2019-20 Series I", "11 Jun 2019", "11 Jun 2026", 15038),
    ("SGB 2021-22 Series III", "8 Jun 2021", "8 Jun 2026", 15512),
    ("SGB 2021-22 Series I", "25 May 2021", "25 May 2026", 15840),
]
_sgb_rows = [[s, i, r, f"₹{p:,}"] for s, i, r, p in _sgb_prices]

_sgb_next = [
    ("SGB 2020-21 Series IX", "5 Jan 2021", "5 Jan 2027", "5 Dec 2026 to 28 Dec 2026"),
    ("SGB 2020-21 Series IV", "14 Jul 2020", "14 Jan 2027", "14 Dec 2026 to 4 Jan 2027"),
    ("SGB 2019-20 Series II", "16 Jul 2019", "16 Jan 2027", "16 Dec 2026 to 6 Jan 2027"),
    ("SGB 2021-22 Series IX", "18 Jan 2022", "18 Jan 2027", "18 Dec 2026 to 8 Jan 2027"),
    ("SGB 2020-21 Series X", "19 Jan 2021", "19 Jan 2027", "19 Dec 2026 to 11 Jan 2027"),
    ("SGB 2021-22 Series IV", "20 Jul 2021", "20 Jan 2027", "19 Dec 2026 to 11 Jan 2027"),
    ("SGB 2019-20 Series VIII", "21 Jan 2020", "21 Jan 2027", "21 Dec 2026 to 11 Jan 2027"),
]

guide("how-to-redeem-sovereign-gold-bonds", "SGB redemption: how to redeem sovereign gold bonds", "SGB redemption",
      "SGB redemption explained: maturity after 8 years, early redemption from year five, how the RBI sets the price, how to apply, and tax on interest and gains.",
      "bill", 8, f'''
<p><strong>Sovereign gold bonds (SGBs) are redeemed by the Reserve Bank of India (RBI) at maturity after 8 years, or early from the fifth year on an interest payment date.</strong> The redemption price is the simple average of the closing price of 999 gold published by the India Bullion and Jewellers Association (IBJA) for the 3 business days before repayment, and the money is paid into your bank account. From 1 April 2026, the capital gain is exempt from tax only for an individual who subscribed at the original issue and held the bond until maturity; the 2.5% yearly interest is always taxable.</p>

<h2>Step by step: early redemption</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _sgb_steps)}</ol>
<p>The rules on this page come from the RBI's frequently asked questions on the scheme, last updated on 4 February 2019. Each tranche is issued under its own notification, so check the terms for your series with your bank or the RBI.</p>

<h2>When can you redeem an SGB?</h2>
<p>Each bond has a tenor of 8 years. The RBI allows early encashment or redemption after the fifth year from the date of issue, but only on the dates when interest is paid. Interest is paid every six months, so a bond issued in a given month has two possible redemption windows each year from year five onwards, roughly six months apart.</p>
<p>At full maturity you do not have to apply. The RBI FAQ says the investor is advised one month before maturity, and the maturity proceeds are credited to the bank account on record. If your account details have changed since you bought the bond, update them with the issuing bank, post office or agent before that date.</p>

<h2>How the RBI sets the redemption price</h2>
<p>The price is not chosen by your bank. Under the scheme, the RBI uses the simple average of the closing price of gold of 999 purity, as published by IBJA, for the 3 business days before the date of repayment. The RBI announces this price per unit in a press release a few days before the redemption date.</p>
<p>One unit of an SGB is one gram of gold, so the price per unit is in effect the average price of one gram of 999 gold over those three days. You can compare it with the <a href="/gold-price/inr/">gold price in India today</a> or the <a href="/gold-price/24k/">24K gold price</a> page. For the units and purity behind these figures, see <a href="/guides/gold-facts-and-figures/">gold facts and figures</a>.</p>

<h2>Recent RBI premature redemption prices</h2>
<p>The table lists premature redemption prices published by the RBI in 2026, newest first. Each price is per unit, that is per gram, and was set from the IBJA average for the three business days before the redemption date.</p>
{tbl(["Series", "Issue date", "Redemption date", "Price per unit"], _sgb_rows, "RBI premature redemption prices for sovereign gold bonds, 2026")}
<p>Source: RBI press releases on premature redemption prices, May to December 2026. The prices for 10, 11 and 16 December 2026 are as reported by AIR News, Upstox and Angel One from the RBI's announcements. The price for a given date is the same for every series redeemed on that date, because it depends only on the gold price, not on the issue price you paid.</p>
<p>To see what your holding would bring at one of these prices, multiply the number of units by the price. For example, 50 units redeemed on 8 December 2026 at ₹12,746 per unit came to ₹637,300. The <a href="/tools/gold-value-calculator/">gold value calculator</a> does the same sum for any weight at today's price.</p>

<h2>Next early redemption dates</h2>
<p>The RBI publishes a calendar of premature redemption dates every six months. Its calendar for October 2026 to March 2027 (press release 2026-2027/938, 21 August 2026) lists these dates in January 2027. Your request must reach the bank, post office, SHCIL office or agent inside the window shown.</p>
{tbl(["Series", "Issue date", "Redemption date", "Request window"], [list(r) for r in _sgb_next], "RBI premature redemption dates for sovereign gold bonds, January 2027")}
<p>The same calendar lists 12 more tranches with dates in February and March 2027. The RBI says the dates can move if a holiday is declared, so confirm yours with your bank or the RBI press release before you apply.</p>

<h2>Where to apply</h2>
<p>SGBs were sold through nationalised banks, scheduled private and foreign banks, designated post offices, the Stock Holding Corporation of India (SHCIL) and authorised stock exchanges, either directly or through agents. To redeem early, the RBI tells investors to approach the same bank, SHCIL office, post office or agent about 30 days before the interest date. A request made less than one day before the interest date will not be accepted, so the safe course is to apply well inside the window.</p>
<p>If you hold your bonds in a demat account through a broker, ask the broker or your depository participant how it handles redemption requests, since the process runs through them.</p>

<h2>Selling on the stock exchange instead</h2>
<p>Bonds held in demat form can be traded on the stock exchanges. This gives you a way out before year five, or between redemption windows. The price on the exchange is set by buyers and sellers, so it can be above or below the RBI redemption price. Check the bid and ask prices and your broker's charges before you place an order. The tax treatment of an exchange sale also differs from a redemption, as the next section explains.</p>

<h2>How redemption is taxed</h2>
<p>There are two parts to the money you receive from an SGB, and they are taxed differently.</p>
{tbl(["What you receive", "Tax position", "Source"], [
    ["Interest at 2.5% a year", "Taxable under the Income-tax Act. No tax is deducted at source.", "RBI SGB FAQ"],
    ["Gain on redemption by the RBI, for an individual", "From 1 April 2026, exempt only if the individual subscribed at original issue and held the bond until maturity", "RBI SGB FAQ, Income Tax Department"],
    ["Gain on sale or transfer, for example on the stock exchange", "Taxable as a capital gain: 12.5% without indexation if held more than 12 months, slab rates if held 12 months or less (sales on or after 23 July 2024)", "Business Today"],
], "Tax on sovereign gold bond income for individuals")}
<p>The interest is 2.50% a year, fixed, on the amount you first invested, not on the current value of the gold. It is paid every six months into your bank account, and the last instalment is paid with the principal at maturity. As an example, a ₹50,000 investment earns ₹1,250 a year, paid as two instalments of ₹625. You report it as income in your return.</p>
<p>From 1 April 2026, under section 70(1)(x) of the Income-tax Act, 2025 as changed by Budget 2026, the exemption applies only to an individual who subscribed at the original issue and held the bond until maturity, as reported by Business Today and NISM. Premature redemption, even after the fifth year, and bonds bought on the exchange no longer qualify, so the gain on them is taxed as a capital gain. Before 1 April 2026, redemption by an individual was not treated as a transfer under section 47(viic) of the 1961 Act. A sale to another investor on the exchange is a transfer, so the gain is taxed under the capital gains rules. For sales on or after 23 July 2024, a bond held for more than 12 months gives a long-term gain taxed at 12.5% without indexation, and a bond held for 12 months or less gives a short-term gain taxed at your slab rate, as reported by Business Today. The indexation benefit that the RBI FAQ mentions no longer applies to these sales. Tax law in India has changed several times in recent years, so confirm the current treatment and rates with the Income Tax Department or a tax adviser before you sell. Our guide to <a href="/guides/how-to-pay-tax-on-selling-gold-in-india/">tax on selling gold in India</a> covers gold in its other forms.</p>

<h2>What to check before you redeem</h2>
<ul>
<li><strong>Your series and issue date.</strong> These decide when your redemption windows fall.</li>
<li><strong>Your bank account.</strong> Money can only go to the account on record.</li>
<li><strong>The exchange price.</strong> If you want to exit between windows, compare it with the latest RBI price.</li>
<li><strong>Your holding limits and records.</strong> The scheme allowed from 1 g up to 4 kg per financial year for individuals and Hindu undivided families, and 20 kg for trusts. Keep the allotment advice, as you may need it later.</li>
</ul>
<p>Whether to redeem, hold to maturity or sell is a personal decision that depends on your other assets, your tax position and when you need the money. A licensed financial adviser can help you weigh it. For how SGBs compare with other ways to hold gold, read <a href="/guides/how-to-invest-in-gold/">how to invest in gold</a>, <a href="/guides/gold-etfs-explained/">gold ETFs explained</a> and <a href="/guides/how-to-buy-gold-in-india/">how to buy gold in India</a>.</p>''',
      faqs=[("When can I redeem my sovereign gold bond early?", "After the fifth year from the date of issue, on an interest payment date. Apply to your bank, post office, SHCIL office or agent about 30 days before that date; the RBI accepts requests made at least one day before it."),
            ("How is the SGB redemption price calculated?", "It is the simple average of the closing price of 999 gold published by the India Bullion and Jewellers Association for the 3 business days before the repayment date. The RBI announces it per unit, and one unit is one gram."),
            ("Is SGB redemption tax free?", "From 1 April 2026, the gain is exempt only for an individual who subscribed at the original issue and held the bond until maturity. Premature redemption and bonds bought on the exchange are taxed as capital gains. The 2.5% interest is taxable, and a sale on the stock exchange is taxed as a capital gain. Confirm the current rules with the Income Tax Department."),
            ("Do I need to apply to redeem at maturity?", "The RBI FAQ says investors are advised one month before maturity and the proceeds are credited to the bank account on record. Keep your account details up to date with the bank or agent."),
            ("Can I sell an SGB before five years?", "Yes, if it is held in demat form you can sell it on a stock exchange. The price is set by the market and can differ from the RBI redemption price, and the gain is taxed as a capital gain.")],
      tools=[("/gold-price/inr/", "Gold price in India (INR)"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/24k/", "24K gold price today")],
      keyfigs=[("Tenor", "8 years"), ("Early redemption", "From year 5"), ("Interest", "2.50% a year"), ("1 unit", "1 g of 999 gold")],
      howto=_sgb_steps, date="2026-12-10", updated="2026-12-23", cat="howto",
      sources=[("Reserve Bank of India: Sovereign Gold Bond Scheme FAQs", "https://www.rbi.org.in/scripts/FS_FAQs.aspx?Id=109"),
               ("Income Tax Department: Income under the head Capital Gains", "https://incometaxindia.gov.in/Documents/Left%20Menu/income-from-capital-gains.htm"),
               ("Business Today: Tax rules on selling gold and SGBs from 23 July 2024 (30 October 2024)", "https://www.businesstoday.in/personal-finance/investment/story/diwali-2024-bought-gold-on-dhanteras-here-are-the-new-tax-rules-on-purchase-and-selling-of-yellow-metal-452058-2024-10-30"),
               ("Reserve Bank of India: SGB calendar for premature redemption, October 2026 to March 2027 (21 August 2026)", "https://rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=63416"),
               ("Reserve Bank of India: Premature redemption price for SGB 2020-21 Series II (18 November 2026)", "https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=63996"),
               ("AIR News: RBI fixes premature redemption price of SGB 2019-20 Series VII at Rs 12,887 (10 December 2026)", "https://newsonair.gov.in/rbi-fixes-premature-redemption-price-of-sgb-2019-20-series-vii-at-rs-12887-per-unit/"),
               ("Upstox: SGB 2019-20 Series I premature redemption at Rs 12,894 (11 December 2026)", "https://upstox.com/news/personal-finance/investing/sgb-2019-20-series-i-premature-redemption-today-rbi-sets-price-at-12-894-g-check-how-much-money-investors-are-set-to-gain/article-204881/"),
               ("Angel One: SGB 2020-21 Series III premature redemption on 16 December 2026 at Rs 12,624", "https://www.angelone.in/news/market-updates/sgb-2020-21-series-iii-delivers-172-83-return-as-rbi-opens-premature-redemption-on-december-16-2026"),
               ("Reserve Bank of India: Premature redemption price for SGB 2021-22 Series III (7 December 2026)", "https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64144"),
               ("Reserve Bank of India: Premature redemption price for SGB 2021-22 Series II (30 November 2026)", "https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64084"),
               ("Reserve Bank of India: Premature redemption price for SGB 2021-22 Series VIII (4 December 2026)", "https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64127"),
               ("Reserve Bank of India: Premature redemption price for SGB 2019-20 Series VI (29 October 2026)", "https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=63884"),
               ("Reserve Bank of India: Premature redemption price for SGB 2021-22 Series VI (4 September 2026)", "https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=63525"),
               ("Business Today: SGB exemption limited to original subscribers held to maturity, from 1 April 2026", "https://www.businesstoday.in/personal-finance/investment/story/up-to-39-tax-on-sgb-gains-investors-face-up-tough-tax-trap-after-budget-2026-clarifies-exemption-rules-514178-2026-02-02"),
               ("NISM: How Budget 2026 changes Sovereign Gold Bond taxation", "https://www.nism.ac.in/blog/how-budget-2026-changes-sovereign-gold-bond-sgb-taxation")],
      corrections=[("2026-12-15", "The opening summary said every individual's redemption gain is tax free; it now gives the 1 April 2026 rule. Exchange sales were said to keep indexation; since 23 July 2024 long-term gains are taxed at 12.5% without indexation."), ("2026-12-10", "Updated the tax on redemption to the Budget 2026 rule in force from 1 April 2026: exempt only for original subscribers who hold to maturity.")])
