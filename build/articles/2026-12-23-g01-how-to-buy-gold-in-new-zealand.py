_nz_gst = "https://www.ird.govt.nz/en/gst/charging-gst/exempt-supplies"
_nz_qb = "https://www.taxtechnical.ird.govt.nz/questions-we-ve-been-asked/2017/qb1708-qb-1708-are-proceeds-from-the-sale-of-gold-bullion-income"
_nz_cash = "https://dia.govt.nz/AML-CFT-High-value-dealers-Prohibited-cash-transactions-for-specified-high-value-goods"
_nz_moj = "https://www.justice.govt.nz/about/news-and-media/news/prohibited-cash-transactions-for-specified-high-value-goods/"

_nz_steps = [
    ("Decide between fine gold and jewellery", "Bars and coins of at least 99.5% gold count as fine metal and carry no GST when a dealer sells them. Jewellery and 22 carat coins are below that fineness and are priced with GST."),
    ("Check the fineness on the item and the invoice", "Look for 999.9, 9999 or 99.99% on bars and 24 carat coins. If the figure is below 995, the GST exemption for fine metal does not apply."),
    ("Work out the gold value in NZ dollars", "Multiply the weight in grams by the fineness and by the day's price per gram of pure gold, then compare the dealer's price with that figure."),
    ("Pay by bank transfer or card for large amounts", "A trader may not buy or sell precious metals or jewellery for cash of NZ$10,000 or more, including a series of related cash payments."),
    ("Keep the invoice", "Keep the dealer's name, the item, its weight and fineness, the date and the price paid. You need it to sell and to show Inland Revenue what you paid if a gain is taxable."),
]

_nz_rows = [
    ["24 carat bar or coin", "99.99%", "Yes (at least 99.5%)", "No GST when a dealer sells it"],
    ["Gold at exactly the line", "99.5%", "Yes", "No GST when a dealer sells it"],
    ["22 carat coin", "91.67%", "No", "Standard GST if the seller is GST registered"],
    ["18ct jewellery", "75%", "No", "Standard GST if the seller is GST registered"],
    ["14ct jewellery", "58.5%", "No", "Standard GST if the seller is GST registered"],
    ["9ct jewellery", "37.5%", "No", "Standard GST if the seller is GST registered"],
]

_nz_ex_gold = OZT * g(24)
_nz_ex_bar = round(_nz_ex_gold * 1.04, -1)
_nz_ex_coin22 = round(_nz_ex_gold * 1.05, -1)
_nz_fx = 1.8609  # NZ$ per US$, ExchangeRate-API reference rate of 24 Dec 2026 (src/static/data/fx-ref.json)
_nz_gst_rate = 0.15


def _nzd(v):
    return f"NZ${v:,.0f}"


_nz_ex_rows = [
    ["Fine gold in the item (1 troy ounce)", _nzd(_nz_ex_gold * _nz_fx), _nzd(_nz_ex_gold * _nz_fx)],
    ["Dealer's price before GST", _nzd(_nz_ex_bar * _nz_fx), _nzd(_nz_ex_coin22 * _nz_fx)],
    ["GST", "None (fine metal, exempt)", _nzd(_nz_ex_coin22 * _nz_fx * _nz_gst_rate)],
    ["Price you pay", _nzd(_nz_ex_bar * _nz_fx), _nzd(_nz_ex_coin22 * _nz_fx * (1 + _nz_gst_rate))],
    ["Premium over the gold value", f"{(_nz_ex_bar / _nz_ex_gold - 1) * 100:.1f}%", f"{(_nz_ex_coin22 * (1 + _nz_gst_rate) / _nz_ex_gold - 1) * 100:.1f}%"],
]

guide("how-to-buy-gold-in-new-zealand", "How to Buy Gold in New Zealand: GST, Cash Limit and Tax", "How to buy gold in New Zealand",
      "How to buy gold in New Zealand: why 99.5% bullion is GST free and jewellery is not, the NZ$10,000 cash limit, and when Inland Revenue taxes a gain.",
      "bill", 7, f'''
<p><strong>To buy gold in New Zealand, buy bars or coins of at least 99.5% purity from a bullion dealer, or jewellery from a jeweller, and pay by bank transfer or card for any purchase of NZ$10,000 or more.</strong> Inland Revenue treats gold of 99.5% fineness or more as fine metal, and a dealer's sale of fine metal is an exempt supply, so it carries no GST. Jewellery and 22 carat coins are below that line and are sold with GST. If you buy bullion mainly to sell it later, Inland Revenue says the gain is usually taxable income.</p>
<p>The price per gram in NZ dollars, from 24K to 9ct, is on the <a href="/gold-price/nzd/">gold price in New Zealand</a> page. This guide covers how to buy and what the rules mean for you.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _nz_steps)}</ol>

<h2>Which gold is GST free in New Zealand?</h2>
<p>Inland Revenue defines fine metal as gold of a fineness of not less than 99.5%, in any form. The sale of fine metal by a dealer, or its import by anyone, is an exempt supply. The one exception is newly refined fine metal that a refiner supplies to a dealer as an investment item, which is zero-rated. The same page sets the lines for silver (99.9%) and platinum (99%).</p>
<p>The fineness on the item decides the GST treatment, not whether you call it bullion. The table applies the 99.5% line to the gold purities sold in New Zealand.</p>
{tbl(["Item", "Gold content", "Fine metal under the 99.5% rule?", "GST when you buy it"], _nz_rows, "GST on gold in New Zealand by purity, from the Inland Revenue fine metal definition")}
<p>A 22 carat coin such as a sovereign or a Krugerrand is 91.67% gold, so on Inland Revenue's definition it is not fine metal and the exemption does not apply. Ask any dealer whether the price includes GST before you compare it with another. Purity figures for each karat are on our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page.</p>

<h2>Where people buy gold in New Zealand</h2>
<ul>
<li><strong>Bullion dealers.</strong> They sell bars and coins in a range of weights and buy them back. They price each item above its gold value and buy it back below their selling price.</li>
<li><strong>Jewellers.</strong> Jewellery is usually sold as 9ct, 14ct or 18ct. The price covers the gold, the design, the making and the shop's margin, plus GST. Ask for the weight in grams and the carat on the invoice.</li>
<li><strong>Online sellers you do not know.</strong> Check the business before you pay, and read <a href="/guides/how-to-avoid-gold-scams/">how to avoid gold scams</a> and <a href="/guides/how-to-spot-fake-gold-bars/">how to spot fake gold bars</a>.</li>
</ul>
<p>Our guides to <a href="/guides/how-to-buy-gold-bars/">buying gold bars</a> and <a href="/guides/how-to-buy-gold-coins/">buying gold coins</a> explain sizes, brands and premiums in more detail.</p>

<h2>How to compare a dealer's price</h2>
<p>Turn each quote into a premium over the gold the item contains, in NZ dollars and with GST included. The figures below are <strong>examples</strong>, not today's prices: an example gold price of {money(SPOT)} an ounce, converted at NZ${_nz_fx} to the US dollar (ExchangeRate-API reference rate, 24 December 2026). A bar holding 1 troy ounce of fine gold contains {_nzd(_nz_ex_gold * _nz_fx)} of gold. A 22 carat coin with the same fine gold is below 99.5% fineness, so a GST registered seller adds GST at 15%, the standard rate Inland Revenue states, on top of its price.</p>
{tbl(["Example", "1 oz bar, 99.99%", "22 carat coin, 1 oz fine gold"], _nz_ex_rows, "Example: comparing a bar and a 22 carat coin in NZ dollars with GST")}
<p>Before GST the coin looks only slightly dearer than the bar. Once 15% GST is added, the coin costs {_nzd(_nz_ex_coin22 * _nz_fx * (1 + _nz_gst_rate) - _nz_ex_bar * _nz_fx)} more for the same amount of gold. Compare the two on their GST inclusive prices, and ask for the selling and the buy back price on the same day.</p>
{EX}
<p>Value any weight and carat at today's price with the <a href="/tools/gold-value-calculator/">gold value calculator</a>, and see <a href="/guides/gold-premium-over-spot/">gold premium over spot</a> for what drives the margin.</p>

<h2>Can you pay cash for gold in New Zealand?</h2>
<p>Not for large amounts. Since 11 May 2023, a person in trade must not buy or sell jewellery, watches, gold, silver or other precious metals, or precious stones, for cash of NZ$10,000 or more, according to the Department of Internal Affairs and the Ministry of Justice. The limit counts a series of related cash payments together, so splitting a payment does not get round it. It applies to dealers both when they sell to you and when they buy from you.</p>
{tbl(["Point", "Rule"], [
    ["Limit", "Cash transactions of NZ$10,000 or more are prohibited"],
    ["Goods covered", "Jewellery, watches, gold, silver or other precious metals, precious stones, motor vehicles and boats"],
    ["Linked payments", "A series of related cash transactions counts as one"],
    ["Who it binds", "A person in trade, when buying or when selling"],
    ["In force since", "11 May 2023"],
], "New Zealand cash limit for precious metals and jewellery")}

<h2>Is a gain on gold taxed in New Zealand?</h2>
<p>A gain on gold can be taxable income in New Zealand. In its statement QB 17/08 (20 September 2017), Inland Revenue says that, as with any personal property, an amount from selling gold is income under section CB 4 of the Income Tax Act 2007 if you acquired the gold for the dominant purpose of disposing of it.</p>
<ul>
<li><strong>Bullion starts with a strong presumption.</strong> Because bullion pays no income while you hold it, Inland Revenue says its nature strongly indicates it was bought to be sold.</li>
<li><strong>Labels do not change it.</strong> Calling the purchase a long term investment, a hedge against inflation, diversification or a store of value is not enough on its own, according to the statement.</li>
<li><strong>The test looks at all the facts.</strong> These include the type of asset, your occupation, how and why you bought it, how many similar deals you made, how long you held it and how it was used and sold. The onus is on you, with clear and compelling evidence.</li>
<li><strong>Gifts are outside section CB 4.</strong> The statement reads the section as covering disposal by sale or similar, not gifts.</li>
</ul>
<p>Keep every invoice so you can show what you paid. This is a summary of the published statement, not tax advice: confirm your position with Inland Revenue or a chartered accountant, as rules and interpretations change.</p>

<h2>Storing gold you buy</h2>
<p>Bars and coins kept at home need a safe place; check whether your contents insurance covers bullion and up to what amount. Many dealers also offer storage in a vault. Ask whether the metal is allocated to you, who insures it and what it costs each year. Our guide on <a href="/guides/how-to-store-gold-safely/">how to store gold safely</a> compares the options.</p>

<p>This guide explains how buying gold works in New Zealand. It is not legal, tax or investment advice, and it does not recommend any product or dealer. For personal decisions, speak to a chartered accountant or a licensed financial adviser.</p>''',
      faqs=[("Is gold bullion GST free in New Zealand?", "Yes, if it is fine metal: gold of at least 99.5% fineness. Inland Revenue treats a dealer's sale of fine metal, and any import of it, as an exempt supply. Gold below 99.5%, such as jewellery and 22 carat coins, does not qualify."),
            ("Do Krugerrands and sovereigns carry GST in New Zealand?", "They are 22 carat, 91.67% gold, which is below the 99.5% fineness in Inland Revenue's definition of fine metal, so the GST exemption does not apply when a GST registered dealer sells them."),
            ("Can I buy gold with cash in New Zealand?", "Only below NZ$10,000. Since 11 May 2023 a trader may not buy or sell precious metals, jewellery or precious stones in a cash transaction, or a series of related cash transactions, of NZ$10,000 or more."),
            ("Do I pay tax when I sell gold in New Zealand?", "Possibly. Inland Revenue's statement QB 17/08 says a gain on gold is income under section CB 4 if you acquired it for the dominant purpose of selling it, and that bullion's nature strongly points to that purpose. Check your case with a chartered accountant.")],
      tools=[("/gold-price/nzd/", "Gold price in New Zealand dollars"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/gold-unit-converter/", "Gold Unit Converter")],
      keyfigs=[("GST free fineness", "99.5% or more"), ("Cash limit", "Under NZ$10,000"), ("Tax test", "Dominant purpose of sale")],
      howto=_nz_steps, date="2026-12-23", updated="2026-12-25", cat="howto",
      sources=[("Inland Revenue: Exempt supplies (fine metal)", _nz_gst),
               ("Inland Revenue: What GST is (rate 15%)", "https://www.ird.govt.nz/gst/what-gst-is"),
               ("Inland Revenue: QB 17/08, Are proceeds from the sale of gold bullion income? (20 September 2017)", _nz_qb),
               ("Department of Internal Affairs: Prohibited cash transactions for specified high value goods", _nz_cash),
               ("Ministry of Justice: Prohibited cash transactions for specified high value goods", _nz_moj)])
