_irs_steps = [
    ("Check how you are paying or being paid", "Form 8300 is about cash a business receives. Paying a dealer more than $10,000 in cash, in one transaction or related ones, triggers it."),
    ("Check what you are selling", "Form 1099-B applies to a precious metals sale only if the form of the metal is approved for a CFTC regulated futures contract and the quantity meets that contract's minimum."),
    ("Remember the 24 hour rule", "Sales by one customer within 24 hours are added together for the 1099-B test, and cash payments within 24 hours are related for Form 8300."),
    ("Never split a payment to avoid a report", "Breaking up a cash transaction to disguise the amount is structuring, which the IRS says can bring penalties."),
    ("Report your own gain either way", "You report a gold sale on Form 8949 and Schedule D whether or not the dealer files anything."),
]

_eagle_cost = 4 * SPOT * 1.05

guide("how-to-know-when-gold-dealers-report-to-the-irs", "Do gold dealers report to the IRS? 8300 and 1099-B rules", "Do gold dealers report to the IRS",
      "Do gold dealers report to the IRS? When Form 8300 applies to cash over $10,000, which sales go on Form 1099-B, the 24 hour rule and your own reporting duty.",
      "bill", 8, EX + f'''
<p><strong>Gold dealers report to the IRS in two main cases: on Form 8300 when they receive more than $10,000 in cash from a customer, and on Form 1099-B when they buy certain precious metals from you in quantities that match a regulated futures contract.</strong> Many ordinary sales trigger neither form. Whether or not a dealer reports, you must report any gain yourself on Form 8949 and Schedule D, according to the IRS.</p>
<p>This guide explains each rule. For the tax rates on a gain, see <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-us/">tax on selling gold in the US</a>.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _irs_steps)}</ol>

<h2>The reports at a glance</h2>
{tbl(["Report", "Filed by", "Triggered when", "Deadline or timing"], [
    ["Form 8300", "The business receiving cash", "More than $10,000 in cash received in one transaction or related transactions", "Within 15 days of receiving the cash; statement to the payer by 31 January of the next year"],
    ["Form 1099-B", "The broker or dealer buying from you", "Sale of gold in a form and quantity approved for a CFTC regulated futures contract", "Annual information return"],
    ["Suspicious activity report", "Dealers, voluntarily", "Activity the dealer finds suspicious; FinCEN encourages but does not require dealers to file", "No fixed trigger amount"],
    ["Form 8949 and Schedule D", "You", "Any sale of gold at a gain or loss", "With your tax return"],
], "When gold dealers and sellers report to the IRS")}

<h2>Form 8300: cash over $10,000</h2>
<p>The IRS Form 8300 reference guide says a trade or business must file Form 8300 when it receives more than $10,000 in cash in the course of its business, in one transaction or in related transactions. The form is due within 15 days of receiving the cash, or on the next business day if the 15th day falls on a weekend or holiday, and the business must send the payer a written statement by 31 January of the following year.</p>
<p>Since 1 January 2024, a business must file Form 8300 electronically if it is required to file at least 10 information returns of other types in the calendar year. Forms 8300 themselves do not count toward the 10, and a business cannot ask for a waiver from e-filing Form 8300 alone, according to the same IRS guide.</p>
<p>What counts as cash matters:</p>
<ul>
<li><strong>Always cash:</strong> US and foreign currency and coins.</li>
<li><strong>Sometimes cash:</strong> cashier's checks, bank drafts, traveler's checks and money orders with a face value of $10,000 or less, when used in a designated reporting transaction, such as the retail sale of collectibles, or when the customer is trying to avoid a report.</li>
<li><strong>Not cash:</strong> personal checks, instruments with a face value over $10,000, and wire transfers.</li>
</ul>
<p>Payments from the same payer within 24 hours are related, and the IRS notes that this means 24 hours, not a calendar or banking day. Payments further apart are related too if the business knows or has reason to know they are connected, and instalment payments within one year are added together.</p>
<p><strong>Example:</strong> four 1 oz American Gold Eagles bought at our example spot price of {money(SPOT)} with an example premium of 5% cost about {money(_eagle_cost)}. Paid in banknotes, that is more than $10,000 in cash, so the dealer files Form 8300. Paid by wire transfer, it is not cash for this purpose.</p>
<p>Every rule in the IRS guide is framed around cash a business receives. When you sell gold to a dealer and the dealer pays you, the dealer is not receiving cash from you, and the IRS guide does not describe a Form 8300 duty for that payment.</p>

<h2>Form 1099-B: which gold sales are reported</h2>
<p>When you sell gold to a dealer, the dealer may have to file Form 1099-B. The IRS instructions, as corrected for 2025 and 2026, say a sale of gold, silver, platinum or palladium is not reportable if the Commodity Futures Trading Commission has not approved trading that form of the metal by regulated futures contract. Even when such a contract exists for that form, the sale is not reportable if the quantity, by weight or number of items, is below the contract's minimum.</p>
<p>Two further rules apply. Sales by the same customer within 24 hours are combined and treated as a single sale. And the exception does not apply if the broker knows or has reason to know that sales are being made to avoid information reporting. The IRS published a correction to the 2025 and 2026 instructions that rewrote this section and removed its example. The National Coin and Bullion Association reports that the correction was posted on 30 January 2026 and that the removed example referred to a single gold coin. The IRS does not publish a list of reportable items in these instructions, so ask the dealer whether your sale will be reported.</p>

<h2>Anti money laundering rules for dealers</h2>
<p>Separate from IRS forms, FinCEN's rule at 31 CFR 1027 requires many dealers in precious metals to run a written anti money laundering programme. A business is a dealer under the rule if, in the prior year, it both bought and sold more than $50,000 of covered goods, which include gold of at least 500 parts per thousand and items that get half or more of their value from precious metals or stones. The programme must include risk based controls, a compliance officer, training and independent testing.</p>
<p>FinCEN states that the rule does not require dealers to file suspicious activity reports, but strongly encourages them to do so voluntarily, and that it does not change the duty to file Form 8300.</p>
<p>Crossing the US border with gold or cash falls under separate rules: more than $10,000 in currency or monetary instruments goes on FinCEN Form 105, while gold bars go on the customs declaration as goods. Our guide on <a href="/guides/bringing-gold-to-the-usa/">bringing gold to the USA</a> covers both.</p>

<h2>Structuring is a separate offence</h2>
<p>The IRS describes structuring as breaking up a large cash transaction into smaller ones to disguise the true amount, and says attempting it can bring penalties. Because related payments within 24 hours, or connected payments over a longer period, are added together, splitting a purchase does not avoid the report and can itself be the problem. The IRS guide lists penalties for businesses that fail to file Form 8300, including a criminal fine of up to $25,000, or $100,000 for a corporation, and up to five years in prison for willful failure.</p>

<h2>Your own duty to report a gold sale</h2>
<p>The IRS instructions for Form 8949 say you report sales even if you did not receive a Form 1099-B. Without one, you use box C for short term sales or box F for long term sales, and you enter code C in column (f) for collectibles. IRS Topic 409 says net gains from selling collectibles such as coins are taxed at a maximum rate of 28%. To value what you are selling, use the <a href="/tools/gold-value-calculator/">gold value calculator</a> and the <a href="/gold-price/usd/">gold price in US dollars</a>. For the practical side, see <a href="/guides/how-to-sell-gold-coins/">how to sell gold coins</a> and <a href="/guides/how-to-sell-gold-in-the-usa/">how to sell gold in the USA</a>.</p>''',
      faqs=[("Do gold dealers report purchases to the IRS?", "A dealer files Form 8300 when it receives more than $10,000 in cash from a customer in one transaction or related transactions. Payment by personal check or wire transfer is not cash for this purpose."),
            ("Do gold dealers report when I sell gold to them?", "Only some sales. Form 1099-B applies to precious metals only where the form of the metal is approved for a CFTC regulated futures contract and the quantity meets that contract's minimum. Sales within 24 hours are combined."),
            ("Do I have to report a gold sale if I get no 1099-B?", "Yes. The IRS instructions for Form 8949 say you report sales even without a Form 1099-B, using box C or F, and code C for collectibles."),
            ("Is it illegal to split a cash gold purchase into smaller amounts?", "Breaking up a cash transaction to disguise its size is structuring, and the IRS says it can bring penalties. Related cash payments within 24 hours are added together in any case."),
            ("Do gold dealers have to file suspicious activity reports?", "FinCEN says its rule for dealers in precious metals does not require them to file suspicious activity reports, but it strongly encourages voluntary filing.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/usd/", "Gold price in US dollars")],
      keyfigs=[("Form 8300 trigger", "Over $10,000 in cash"), ("Filing deadline", "15 days"), ("Aggregation window", "24 hours")],
      howto=_irs_steps, date="2026-12-11", updated="2026-12-30", cat="howto",
      corrections=[("2026-12-13", "The page dated the IRS correction to the Form 1099-B precious metals section 28 June 2026. The IRS page gives no posting date; the National Coin and Bullion Association reports it was posted on 30 January 2026. The page now says so.")],
      sources=[("IRS: Form 8300 reference guide", "https://irs.gov/businesses/small-businesses-self-employed/irs-form-8300-reference-guide"),
               ("IRS: Correction to the 2025 and 2026 Instructions for Form 1099-B, sales of precious metals", "https://www.irs.gov/forms-pubs/correction-to-the-2025-and-2026-instructions-for-form-1099-b-page-5-under-sales-of-precious-metals"),
               ("Greysheet: NCBA advocacy leads to IRS update clarifying non-reportable precious metals sales (26 March 2026)", "https://www.greysheet.com/news/story/ncba-advocacy-leads-to-irs-update-clarifying-non-reportable-precious-metals-sales/5029"),
               ("IRS: Instructions for Form 8949", "https://irs.gov/instructions/i8949"),
               ("IRS: Topic 409, capital gains and losses", "https://www.irs.gov/taxtopics/tc409"),
               ("eCFR via Cornell LII: 31 CFR 1027.100, definitions for dealers in precious metals", "https://www.law.cornell.edu/cfr/text/31/1027.100"),
               ("eCFR via Cornell LII: 31 CFR 1027.210, anti-money laundering programs", "https://www.law.cornell.edu/cfr/text/31/1027.210"),
               ("FinCEN: Frequently asked questions on the dealers in precious metals rule", "https://www.fincen.gov/system/files/shared/faq060305.pdf")])
