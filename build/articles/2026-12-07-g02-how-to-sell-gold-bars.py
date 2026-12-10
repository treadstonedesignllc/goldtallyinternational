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

guide("how-to-sell-gold-bars", "How to sell a gold bar: buyers, checks and paperwork", "Selling gold bars",
      "How to sell a gold bar for a fair price: what buyers check, why the refiner and sealed card matter, how to compare quotes and which papers to keep.",
      "tola", 8, EX + f'''
<p><strong>To sell a gold bar, work out the value of its gold from the weight and fineness, then ask several bullion dealers or the refiner for a written buy price, and keep the bar in its sealed card until you agree a deal.</strong> Bars from well known refiners with matching paperwork are the easiest to sell and usually get offers closest to spot. Unbranded or damaged bars may need testing first, which takes time and can cost money.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _sb_steps)}</ol>

<h2>What is your bar worth?</h2>
<p>A bar's gold value is its weight times its fineness times the price of pure gold. A 100 g bar of 999.9 fine gold contains 99.99 g of pure gold. Buyers pay a little below spot so they can resell at a margin. The table shows example values and what offers at 1% and 3% below the gold value would be. These are examples of the arithmetic, not quotes.</p>
{tbl(["Bar", "Weight", "Gold value (example)", "1% below (example)", "3% below (example)"], _sb_rows, "Example gold values for common bar sizes")}
<p>Use the <a href="/tools/gold-value-calculator/">gold value calculator</a> for today's figure, and the <a href="/tools/gold-unit-converter/">unit converter</a> if your bar is marked in ounces or tola. The <a href="/gold-price/24k/">24K gold price</a> page shows the live price per gram.</p>

<h2>Why the refiner and packaging matter</h2>
<p>The London Bullion Market Association keeps the Good Delivery list of refiners whose large bars are accepted in the London wholesale market. Bars from those refiners are widely recognised, so dealers are more willing to buy them without extra testing. Many small bars are sold sealed in a tamper evident card that repeats the weight, fineness and serial number. A dealer may pay less for a bar whose card has been opened, because it can no longer rely on the seal. Our guide to <a href="/guides/how-to-read-a-gold-assay-card/">reading a gold assay card</a> explains what to check on the card.</p>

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
<p>Dealers in many countries must check the identity of sellers under anti money laundering rules. In the United States, cash payments of more than $10,000 are reported on IRS Form 8300, and dealers have long reported customer sales of gold bars totalling 1 kg or more of at least 995 fineness on Form 1099-B. Dealers apply these thresholds in slightly different ways, so ask your buyer. Bank transfer leaves a clear record for both sides.</p>

<h2>Tax when you sell a gold bar</h2>
<p>Gold bars are usually treated as an asset for tax purposes. In the United Kingdom, gold bars are subject to capital gains tax, unlike UK legal tender coins, and the Royal Mint gives the rates as 18% for basic rate taxpayers and 24% for higher rate taxpayers on gains above the annual exempt amount. Rules differ by country, so keep both invoices and confirm the current rules with your tax authority. Our guides set out the rules for selling gold in <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-uk/">the UK</a>, <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-us/">the US</a> and <a href="/guides/how-to-pay-tax-on-selling-gold-in-india/">India</a>.</p>

<h2>Selling a bar by post</h2>
<p>If you post a bar to a dealer, lock the price in writing first, use the dealer's insured shipping or your own insured service for the full value, photograph the bar and card, and keep proof of posting. For general selling checks, read <a href="/guides/how-to-sell-gold-safely/">how to sell gold safely</a>.</p>''',
      faqs=[("Where can I sell a gold bar?", "Bullion dealers, the refiner that made it if it buys back, and some banks. Jewellers and pawnbrokers also buy bars but may offer less. Compare written quotes against the gold value."),
            ("Will a dealer buy a gold bar without a certificate?", "Many will, but a bar without its card or invoice may need testing first, and the offer can be lower. Bars from well known refiners are easier to sell either way."),
            ("Should I open the sealed card before selling?", "No. A dealer may pay less for a bar whose tamper evident card has been opened, because the seal is part of how it checks the bar."),
            ("How much below spot do dealers pay for gold bars?", "It varies by dealer, bar size and refiner. Ask for written quotes and divide each by the gold value to compare them.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/gold-unit-converter/", "Unit Converter"), ("/gold-price/24k/", "24K gold price today")],
      keyfigs=[("100 g bar, 999.9", "99.99 g gold"), ("10 tola bar", "116.638 g"), ("1 kg bar", "32.15 troy oz")],
      howto=_sb_steps, date="2026-12-07", cat="howto")
