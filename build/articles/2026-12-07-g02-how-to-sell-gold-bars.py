_sb_bars = [("1 g", 1.0), ("10 g", 10.0), ("1 troy oz", OZT), ("100 g", 100.0), ("10 tola", 10 * TOLA), ("1 kg", 1000.0)]
_sb_rows = [[n, f"{w:,.3f} g", money(melt(w, 24) * 0.9999), money(melt(w, 24) * 0.9999 * 0.99), money(melt(w, 24) * 0.9999 * 0.97)] for n, w in _sb_bars]

_sb_steps = [
    ("Gather the bar and its papers", "Find the original invoice, the assay card or certificate, and any packaging. Do not open a sealed card."),
    ("Check the marks", "Note the refiner, weight, fineness and serial number stamped on the bar, and match them to the card and invoice."),
    ("Calculate the gold value", "Multiply the weight in grams by the fineness and by today's price per gram of pure gold."),
    ("Get written quotes", "Ask bullion dealers, the refiner if it buys back, and a bank if it deals in bullion. Ask about testing fees."),
    ("Agree how the bar will be checked", "Ask whether the buyer will test the bar, what method it uses, and what happens if you decline the offer after testing."),
    ("Complete the sale with a record", "Show identification, take payment by bank transfer, and keep the buyer's invoice with your purchase records."),
]


def _sb_dated():
    """Dated gold value of common bar sizes (A41, queue row 74) from the reference spot price and the dated exchange-rate
    snapshot; plain fallback without them. Gold value of 999.9 fine bars only, before any dealer margin."""
    from registry import REF, REF_FX, ref_has, money_ref, OZT_G
    if not REF:
        return ('<p>For today\'s gold value of a bar, multiply its weight in grams by its fineness and by the live <a href="/gold-price/24k/">24K gold price</a> '
                'per gram, or use the <a href="/tools/gold-value-calculator/">gold value calculator</a>.</p>')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    g = REF["oz"] / OZT_G * 0.9999
    bars = [("1 oz bar", OZT_G), ("100 g bar", 100.0), ("10 tola bar", 116.638), ("1 kg bar", 1000.0)]
    curs = [c for c in ("USD", "GBP", "EUR", "AUD", "CAD") if ref_has(c)]
    rows = [[n] + [money_ref(g * w, c, 0) for c in curs] for n, w in bars]
    fx = f" and exchange rates of {REF_FX['updated'].strftime('%d %B %Y').lstrip('0')}" if REF_FX and len(curs) > 1 else ""
    return (f'<p>At the last reported spot price of {money_ref(REF["oz"], "USD", 0)} an ounce ({when}), the gold in a 100 g bar of 999.9 fine gold was worth '
            f'{money_ref(g * 100, "USD", 0)} and the gold in a 1 kg bar {money_ref(g * 1000, "USD", 0)}. Gold value of 999.9 fine bars at that spot price' + fx
            + ', before any dealer margin:</p>'
            + tbl(["Bar"] + [f"Gold value ({c})" for c in curs], rows, "Gold value of common bar sizes at the dated spot price")
            + '<p>Bullion dealers usually offer a little below these figures. For the live figure, see the <a href="/gold-price/24k/">24K gold price today</a>.</p>')


def _sb_desc():
    """Dated description (A41, row 74, 20 Dec): the gold value of a 1 oz and a 1 kg bar at the reference spot price; plain fallback."""
    from registry import REF, money_ref, OZT_G
    base = "Where to sell a bar, what dealers test and how close to spot they pay."
    if not REF:
        return "How to sell gold bars: today's gold value of a 1 oz, 100 g and 1 kg bar. " + base
    when = REF["updated"].strftime("%d %b").lstrip("0")
    g = REF["oz"] / OZT_G * 0.9999
    return (f"{when}: the gold in a 1 oz bar is worth {money_ref(g * OZT_G, 'USD', 0)} and in a 1 kg bar {money_ref(g * 1000, 'USD', 0)}. " + base)


_sb_buyers = [
    ("Bullion dealer", "Buys most branded bars; quotes a buy price against spot, often online or by phone", "Ask for the price in writing and whether testing or postage is charged"),
    ("Refiner buyback", "Some refiners buy back their own bars, which they can check against their records", "Ask whether it buys bars from private sellers and the minimum size"),
    ("Bank", "Some banks that sell bullion buy it back, often only bars they sold", "Ask before you go; many banks do not buy bullion at all"),
    ("Jeweller or pawnbroker", "Quick and local, but may price a bar like scrap gold", "Compare the offer with the gold value before you agree"),
]


def _sb_faq_kg():
    from registry import REF, money_ref, OZT_G
    base = ("A 1 kg bar of 999.9 fine gold contains 999.9 g of pure gold (32.15 troy ounces), so its gold value is 999.9 times the price of a gram of pure gold. "
            "Dealers usually offer a little below that value, and may test a kilobar before paying.")
    if not REF:
        return base
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    return base + f" At the spot price of {when} the gold in a 1 kg bar was worth about {money_ref(REF['oz'] / OZT_G * 999.9, 'USD', 0)}."


guide("how-to-sell-gold-bars", "How to Sell Gold Bars: Value Today and Where to Sell", "Selling gold bars",
      _sb_desc(),
      "tola", 8, EX + f'''
<p><strong>To sell a gold bar, work out the value of its gold from the weight and fineness, then ask several bullion dealers or the refiner for a written buy price, and keep the bar in its sealed card until you agree a deal.</strong> Bars from well known refiners with matching paperwork are the easiest to sell and usually get offers closest to spot. Unbranded or damaged bars may need testing first, which takes time and can cost money.</p>
{_sb_dated()}

<h2>Where to sell a gold bar</h2>
{tbl(["Buyer", "What to expect", "Before you go"], [list(b) for b in _sb_buyers], "Where to sell a gold bar")}
<p>Whoever you sell to, compare each written offer with the gold value above. Country rules on identity checks and tax differ: see <a href="/guides/how-to-sell-gold-in-the-usa/">selling gold in the USA</a> and <a href="/guides/how-to-sell-gold-in-the-uk/">selling gold in the UK</a>. If you hold metal through a mint or bank certificate rather than a bar in your hand, see <a href="/guides/how-to-sell-a-gold-certificate/">how to sell a gold certificate</a>.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _sb_steps)}</ol>

<h2>What is your bar worth?</h2>
<p>A bar's gold value is its weight times its fineness times the price of pure gold. A 100 g bar of 999.9 fine gold contains 99.99 g of pure gold. Buyers pay a little below spot so they can resell at a margin. The table shows example values and what offers at 1% and 3% below the gold value would be. These are examples of the arithmetic, not quotes.</p>
{tbl(["Bar", "Weight", "Gold value (example)", "1% below (example)", "3% below (example)"], _sb_rows, "Example gold values for common bar sizes")}
<p>Use the <a href="/tools/gold-value-calculator/">gold value calculator</a> for today's figure, and the <a href="/tools/gold-unit-converter/">unit converter</a> if your bar is marked in ounces or tola. The <a href="/gold-price/24k/">24K gold price</a> page shows the live price per gram.</p>

<h2>Why the refiner and packaging matter</h2>
<p>The London Bullion Market Association (LBMA) keeps the Good Delivery List of refiners whose bars it has accredited, and only bars that meet its Good Delivery standards are accepted in settlement of London wholesale (Loco London) contracts. Bars from those refiners are widely recognised, so dealers are more willing to buy them without extra testing. Many small bars are sold sealed in a tamper evident card that repeats the weight, fineness and serial number. A dealer may pay less for a bar whose card has been opened, because it can no longer rely on the seal. Our guide to <a href="/guides/how-to-read-a-gold-assay-card/">reading a gold assay card</a> explains what to check on the card.</p>

<h2>How buyers check a bar</h2>
<ul>
<li><strong>Visual and weight checks.</strong> The marks, dimensions and weight should match the refiner's specification.</li>
<li><strong>Serial number checks.</strong> Some refiners let buyers confirm a serial number or scan the bar surface with an app.</li>
<li><strong>XRF analysis.</strong> An X-ray fluorescence machine reads the surface metal without damaging the bar.</li>
<li><strong>Ultrasound or conductivity tests.</strong> These look inside the bar for a core of a different metal.</li>
<li><strong>Fire assay.</strong> The most exact test, but it destroys a small sample, so it is used mainly for unbranded or large bars.</li>
</ul>
<p>Our guide on <a href="/guides/how-to-spot-fake-gold-bars/">spotting fake gold bars</a> explains why tungsten fakes need more than a weight check.</p>

<h2>Selling large bars</h2>
<p>A 1 kg bar must be sold whole, and buyers often test large bars more carefully before paying. Ask in advance how long testing takes and when payment is sent. If you want to sell gradually, smaller bars give you more choice, which is worth keeping in mind for future purchases. Our guide to the <a href="/guides/how-to-buy-1-kg-gold-bar/">1 kg gold bar</a> covers kilobar specifications, fineness and resale checks.</p>

<h2>Identity checks and reporting</h2>
<p>Dealers in many countries must check the identity of sellers under anti money laundering rules. In the United States, a business that receives more than $10,000 in cash in one transaction or related transactions reports it on IRS Form 8300. When you sell a bar to a dealer, the dealer may have to report the sale on Form 1099-B. Under the IRS instructions as corrected for 2025 and 2026, a sale of gold is reportable only if the Commodity Futures Trading Commission has approved trading that form of gold by regulated futures contract and the quantity meets that contract's minimum, and sales by one customer within 24 hours are added together. The IRS does not publish a list of reportable bar sizes, so ask your buyer whether your sale will be reported. Our guide to <a href="/guides/how-to-know-when-gold-dealers-report-to-the-irs/">when gold dealers report to the IRS</a> sets out both forms with the IRS sources. Bank transfer leaves a clear record for both sides.</p>

<h2>Tax when you sell a gold bar</h2>
<p>Gold bars are usually treated as an asset for tax purposes. In the United Kingdom, gold bars are subject to capital gains tax, unlike UK legal tender coins, and GOV.UK gives the rates for individuals from 6 April 2026 as 18% and 24% (basic and higher rate) on gains above the annual exempt amount, which is £3,000 for 2025 to 2026 and 2026 to 2027 (GOV.UK, updated 13 April 2026). The Autumn Budget of 28 October 2026 did not raise the capital gains tax rates. Rules differ by country, so keep both invoices and confirm the current rules with your tax authority. Our guides set out the rules for selling gold in <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-uk/">the UK</a>, <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-us/">the US</a> and <a href="/guides/how-to-pay-tax-on-selling-gold-in-india/">India</a>.</p>

<h2>Selling a bar by post</h2>
<p>If you post a bar to a dealer, lock the price in writing first, use the dealer's insured shipping or your own insured service for the full value, photograph the bar and card, and keep proof of posting. For general selling checks, read <a href="/guides/how-to-sell-gold-safely/">how to sell gold safely</a>, and see <a href="/guides/gold-premium-over-spot/">gold premium over spot</a> for why buy and sell prices differ.</p>''',
      faqs=[("How much is a 1 kg gold bar worth?", _sb_faq_kg()),
            ("Where can I sell a gold bar?", "Bullion dealers, the refiner that made it if it buys back, and some banks. Jewellers and pawnbrokers also buy bars but may offer less. Compare written quotes against the gold value."),
            ("Will a dealer buy a gold bar without a certificate?", "Many will, but a bar without its card or invoice may need testing first, and the offer can be lower. Bars from well known refiners are easier to sell either way."),
            ("Should I open the sealed card before selling?", "No. A dealer may pay less for a bar whose tamper evident card has been opened, because the seal is part of how it checks the bar."),
            ("How much below spot do dealers pay for gold bars?", "It varies by dealer, bar size and refiner. Ask for written quotes and divide each by the gold value to compare them.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/gold-unit-converter/", "Unit Converter"), ("/gold-price/24k/", "24K gold price today")],
      keyfigs=[("100 g bar, 999.9", "99.99 g gold"), ("10 tola bar", "116.638 g"), ("1 kg bar", "32.15 troy oz")],
      howto=_sb_steps, date="2026-12-07", updated="2026-12-28", cat="howto",
      sources=[("LBMA: Good Delivery Current List (gold)", "https://www.lbma.org.uk/good-delivery/gold-current-list"),
               ("LBMA: Good Delivery Rules and Governance", "https://www.lbma.org.uk/good-delivery/good-delivery-rules-and-governance"),
               ("IRS: Form 8300 and reporting cash payments of over $10,000", "https://www.irs.gov/businesses/small-businesses-self-employed/form-8300-and-reporting-cash-payments-of-over-10000"),
               ("IRS: Instructions for Form 1099-B (2026), Sales of precious metals", "https://www.irs.gov/pub/irs-prior/i1099b--2026.pdf"),
               ("GOV.UK: Capital Gains Tax rates and allowances (updated 13 April 2026)", "https://www.gov.uk/guidance/capital-gains-tax-rates-and-allowances"),
               ("CMS: Autumn Budget 2026, key tax announcements (28 October 2026)", "https://cms.law/en/gbr/legal-updates/autumn-budget-2026-key-tax-announcements")],
      corrections=[("2026-12-17", "The page said US dealers report sales of gold bars totalling 1 kg or more of at least 995 fineness on Form 1099-B. That threshold is not in the IRS instructions. The page now gives the IRS rule as corrected for 2025 and 2026: a sale is reportable only if the CFTC has approved a regulated futures contract for that form of gold and the quantity meets its minimum, with sales within 24 hours combined.")])
