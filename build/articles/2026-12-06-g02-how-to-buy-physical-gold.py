_steps = [
    ("Decide bars or coins", "Bars usually carry lower premiums per gram; coins are easier to sell in small amounts and are recognised worldwide."),
    ("Choose a size", "Smaller pieces cost more per gram but give flexibility when selling part of your holding."),
    ("Pick a reputable seller", "Use a bank, a national mint, an established bullion dealer or a refiner, with a physical address and clear buy back prices."),
    ("Compare the premium", "Convert each quote into a percentage above the spot value of the gold it contains."),
    ("Pay and get a full invoice", "The invoice should show the product, weight, fineness, serial number for bars, price and any tax."),
    ("Check the item on arrival", "Match the weight, fineness, serial number and packaging to the invoice before you sign for delivery."),
    ("Store and insure it", "Decide between a home safe, a bank box or a professional vault, and confirm insurance cover."),
]

guide("how-to-buy-physical-gold", "How to Buy Physical Gold: 7 Steps, Premiums and Checks", "Buying physical gold",
      "How to buy physical gold in 7 steps: bars or coins, a reputable seller, how to work out the premium over spot, the invoice, checks and storage.",
      "tola", 9, EX + f'''
<p><strong>To buy physical gold, choose bars or coins of 999 or 999.9 fineness, buy from a reputable bank, mint or bullion dealer, compare prices as a premium over the spot value, and keep a full invoice.</strong> Then plan where to store and insure it. The steps below take you through each part, with the checks that protect you from overpaying or buying a fake.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _steps)}</ol>

<h2>Investment gold and jewellery are different</h2>
<p>Investment bars and coins are priced close to the value of the gold they contain. Jewellery is priced on gold plus making charges and often tax, and the making charge is not paid back when you sell. If your aim is to hold gold, bars and bullion coins cost much less over the metal value. See <a href="/guides/gold-making-charges-explained/">making charges explained</a>.</p>

<h2>Bars or coins?</h2>
{tbl(["", "Bars", "Bullion coins"], [
    ["Typical fineness", "999.9 (24K)", "999.9, or 916.7 (22K) for some classic coins"],
    ["Premium over spot", "Usually lower, falls as size rises", "Usually higher than bars of the same weight"],
    ["Recognition", "Depends on the refiner", "Very high for major national mints"],
    ["Selling part of a holding", "Harder with large bars", "Easy, one coin at a time"],
    ["Tax", "Varies by country", "Some coins have tax advantages, for example UK legal tender coins and capital gains tax"]], "Bars compared with coins")}
<p>Our guides on <a href="/guides/how-to-buy-gold-bars/">buying gold bars</a> and <a href="/guides/how-to-buy-gold-coins/">buying gold coins</a> go deeper into each.</p>

<h2>Who to buy from</h2>
<ul>
<li><strong>National mints</strong> such as the Royal Mint, the Royal Canadian Mint and the Perth Mint sell directly in many countries.</li>
<li><strong>Banks</strong> in some countries sell bars and coins over the counter.</li>
<li><strong>Bullion dealers</strong> publish live buy and sell prices. Look for a long trading record, a physical address, clear policies and membership of a trade body where one exists.</li>
<li><strong>Refiners</strong> on the LBMA Good Delivery list produce bars that are widely accepted for resale.</li>
</ul>

<h2>What the big mints sell</h2>
<p>The three best known national mints in the English speaking world all strike their main bullion coins in 999.9 gold, that is 99.99% pure. Each coin is legal tender with a face value far below its gold value, so the face value plays no part in the price. The figures below come from each mint's own product page.</p>
{tbl(["Product", "Issuer", "Fineness", "Gold content", "Diameter", "Face value"], [
    ["Britannia 1 oz coin (2025)", "The Royal Mint, UK", "999.9", "1 troy oz", "32.69 mm", "GBP 100"],
    ["Britannia 1 g minted bar", "The Royal Mint, UK", "999.9", "1 g", "14.7 x 8.9 mm", "None (bar)"],
    ["Gold Maple Leaf 1 oz coin (2025)", "Royal Canadian Mint", "99.99%", "31.11 g", "30 mm", "CAD 50"],
    ["Gold Maple Leaf 1/2, 1/4, 1/10, 1/20 oz", "Royal Canadian Mint", "99.99%", "15.55 g, 7.77 g, 3.11 g, 1.55 g", "25, 20, 16, 14.1 mm", "CAD 20, 10, 5, 1"],
    ["Australian Kangaroo 1 oz coin (2026)", "The Perth Mint", "99.99%", "1 troy oz", "32.60 mm (maximum)", "AUD 100"]], "Bullion coins and bars from three national mints, from the issuers' product pages, December 2026")}
<p>Fractional coins such as the 1/10 oz Maple Leaf usually carry a higher premium per gram than the 1 oz coin, as small bars do; the <a href="/guides/gold-premium-over-spot/">premium over spot</a> guide explains why. The Royal Canadian Mint states that the Gold Maple Leaf was the first bullion coin struck to 9999 purity. For a full list of coin sizes and the classic 22K coins (sovereign, Krugerrand, American Eagle), see <a href="/guides/how-to-buy-gold-coins/">how to buy gold coins</a>.</p>
<p>Be wary of sellers who contact you first, push you to decide quickly, refuse to show a buy back price, or offer gold well below the market price. If you order from a website, <a href="/guides/how-to-buy-gold-online-safely/">how to buy gold online safely</a> lists the checks to make before you pay, and <a href="/guides/how-to-avoid-gold-scams/">gold scams</a> describes the common schemes.</p>

<h2>How to judge the price</h2>
<p>Every quote can be compared the same way: divide the price by the value of the pure gold in the item, subtract 1 and multiply by 100. That gives the premium as a percentage, whatever the size, currency or seller. At the example price, 1 troy ounce of pure gold is worth {money(SPOT)}. A 1 oz coin offered at {money(SPOT * 1.05)} carries a 5% premium. The example quotes below show the method on three common sizes.</p>
{tbl(["Item (example quote)", "Pure gold value", "Quoted price", "Premium"], [
    ["1 oz bullion coin, 999.9", money(SPOT), money(SPOT * 1.05), "5%"],
    ["10 g bar, 999.9", money(g() * 10), money(g() * 10 * 1.04), "4%"],
    ["1 g bar, 999.9", money(g()), money(g() * 1.12), "12%"]], "Premium over spot worked out on example quotes")}
<p>The quotes in this table are examples chosen to show the arithmetic, not market rates. For a 22K (916) coin, such as a sovereign, the pure gold value is the coin's weight times 0.9167; see <a href="/guides/22k-vs-24k-gold/">22K vs 24K gold</a> for how the two fineness levels compare. Our guide to the <a href="/guides/gold-premium-over-spot/">premium over spot</a> explains what is normal and why small items cost more per gram. Check today's spot value with the <a href="/gold-price/24k/">24K gold price</a> page.</p>

<h2>Checking what you receive</h2>
<ul>
<li>Bars from major refiners carry the refiner's mark, weight, fineness and usually a serial number. Many small bars come sealed in a tamper evident card (an assay card).</li>
<li>Weigh the item on an accurate scale and compare it with the stated weight. Our <a href="/tools/gold-unit-converter/">unit converter</a> handles grams, troy ounces and tola.</li>
<li>Keep sealed packaging intact. Resellers may pay less for opened or damaged packs.</li>
<li>Learn the signs of fakes in <a href="/guides/how-to-spot-fake-gold-bars/">how to spot fake gold bars</a>.</li>
</ul>

<h2>Storage and insurance</h2>
<p>Gold kept at home needs a secure safe and usually a specific insurance cover. Bank boxes and professional vaults add a yearly cost. Compare options in <a href="/guides/how-to-store-gold-safely/">how to store gold safely</a>.</p>

<h2>VAT and GST on investment gold</h2>
<p>Most large markets either exempt investment gold from sales tax or tax it at a low rate, but only when the bar or coin meets a legal purity test. Jewellery and gold below the test are taxed at the normal rate. The table shows the rule as each authority states it, checked in December 2026.</p>
{tbl(["Market", "Tax on investment bars and coins", "Purity test", "Authority"], [
    ["United Kingdom", "Exempt from VAT", "Bars and wafers at least 995 thousandths; coins at least 900 thousandths, minted after 1800, legal tender, normally sold at no more than 180% of their gold value", "HMRC VAT Notice 701/21 (updated 31 Dec 2020) and 701/21A (updated 3 Jul 2026)"],
    ["European Union", "Exempt from VAT in every member state", "Same test: bars 995, coins 900 minted after 1800 and sold at no more than 80% above their gold value", "Council Directive 2006/112/EC, Articles 344 and 346"],
    ["India", "3% GST (IGST) on gold, heading 7108; jewellery, heading 7113, also 3%", "None: all gold is taxed", "Notification 9/2025 Integrated Tax (Rate), in force from 22 Sep 2025"],
    ["United Arab Emirates", "Zero rated for VAT (standard rate 5%)", "Investment grade gold and silver of 99% purity", "UAE Ministry of Finance VAT page"],
    ["Singapore", "Exempt from GST, on local sale and on import, when the metal qualifies", "Gold bars of 99.5% purity or higher, as ingots, bars, wafers or listed coins; collectible and commemorative coins excluded", "Singapore Customs, GST exemption for investment precious metals"]], "Sales tax on investment gold in five markets, from each authority's page, December 2026")}
<p>Two points follow from the table. First, a coin sold as a collector piece at a high premium can fail the price test and lose the exemption, so ask the seller whether VAT or GST is included. Second, in India the 3% applies to the whole price of jewellery, whether or not the making charge is shown separately, according to the GST Council's sector FAQ. Tax rules change, so confirm the current rate with your tax authority before you buy. Capital gains tax when you sell is a separate question; our guides on tax when selling gold in <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-uk/">the UK</a>, <a href="/guides/how-to-pay-tax-on-selling-gold-in-india/">India</a> and <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-us/">the US</a> explain it.</p>
<p>Our country guides cover the detail for <a href="/guides/how-to-buy-gold-in-the-uk/">the UK</a>, <a href="/guides/how-to-buy-gold-in-india/">India</a>, <a href="/guides/how-to-buy-gold-in-bangladesh/">Bangladesh</a>, <a href="/guides/how-to-buy-gold-in-pakistan/">Pakistan</a>, <a href="/guides/how-to-buy-gold-in-the-usa/">the US</a>, <a href="/guides/how-to-buy-gold-in-canada/">Canada</a>, <a href="/guides/how-to-buy-gold-in-australia/">Australia</a>, <a href="/guides/how-to-buy-gold-in-new-zealand/">New Zealand</a>, <a href="/guides/how-to-buy-gold-in-germany/">Germany</a>, <a href="/guides/how-to-buy-gold-in-saudi-arabia/">Saudi Arabia</a>, <a href="/guides/how-to-buy-gold-in-turkey/">Turkey</a>, <a href="/guides/how-to-buy-gold-in-singapore/">Singapore</a>, <a href="/guides/how-to-buy-gold-in-malaysia/">Malaysia</a>, <a href="/guides/how-to-buy-gold-in-hong-kong/">Hong Kong</a>, <a href="/guides/how-to-buy-gold-in-vietnam/">Vietnam</a>, <a href="/guides/how-to-buy-gold-in-japan/">Japan</a>, <a href="/guides/how-to-buy-gold-in-brazil/">Brazil</a> and <a href="/guides/how-to-buy-gold-in-nigeria/">Nigeria</a>. Buying in the UAE, where many visitors shop for gold, is covered in <a href="/guides/how-to-buy-gold-in-dubai/">how to buy gold in Dubai</a>.</p>
<h2>How to sell it back</h2>
<p>Plan the sale before you buy, because the buy back price decides what the gold is really worth to you. Before you pay, ask the seller three things: whether it buys back what it sells, how it sets the buy back price (usually a stated amount or percentage below spot), and whether it pays less for opened packs or scratched coins. When you sell, compare at least two buy back quotes the same way you compared purchase prices, as a percentage of the spot value of the pure gold. Keep the original invoice and packaging, since many buyers ask for them. Our guides on <a href="/guides/how-to-sell-gold-coins/">how to sell gold coins</a> and <a href="/guides/how-to-sell-gold-bars/">how to sell gold bars</a> go through each step, and <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">selling gold jewellery</a> covers pieces bought with making charges.</p>

<p>Physical gold is one of several ways to own gold. <a href="/guides/how-to-invest-in-gold/">How to invest in gold</a> compares it with vaulted gold, ETFs, funds, mining shares and futures. Some banks also sell coins, bars and gold accounts; see <a href="/guides/how-to-buy-gold-from-a-bank/">how to buy gold from a bank</a> for what they offer and how buy back works. For coins, bars, jewellery, country rules and selling, browse <a href="/guides/topics/buying-gold/">all our buying guides</a>.</p>''',
      faqs=[("Where is the safest place to buy physical gold?", "From a national mint, a bank or an established bullion dealer that publishes buy and sell prices, has a physical address and gives a full invoice."),
            ("Is it better to buy gold bars or coins?", "Bars usually cost less over the gold value, while coins are easier to recognise and to sell one at a time. Many buyers hold some of each."),
            ("How much more than spot will I pay for physical gold?", "It depends on the product and size. Large bars carry small premiums and small bars and coins carry larger ones. Compare quotes as a percentage above the spot value."),
            ("How do I work out the premium on a gold bar or coin?", "Divide the price by the value of the pure gold it contains, subtract 1 and multiply by 100. The pure gold value is the weight in grams times the fineness times today's price per gram of pure gold."),
            ("Do I pay VAT or GST on gold bars and coins?", "It depends on the country. Investment gold is exempt from VAT in the UK and the EU and zero rated in the UAE when it meets the purity test, Singapore exempts qualifying bars of 99.5% purity or more, and India charges 3% GST on all gold.")],
      tools=[("/gold-price/24k/", "24K gold price today"), ("/tools/gold-unit-converter/", "Unit Converter"), ("/tools/gold-value-calculator/", "Gold Value Calculator")],
      keyfigs=[("Bar fineness", "999.9"), ("1 troy ounce", "31.1035 g"), ("Main check", "Premium over spot")],
      sources=[('Council Directive 2006/112/EC (EU VAT Directive), Title XII, Chapter 5: special scheme for investment gold, Articles 344 and 346', 'https://legislation.gov.uk/eudr/2006/112/title/XII/chapter/5/data.pdf'),
               ('HMRC: Gold acquisitions, imports, investments and VAT (VAT Notice 701/21)', 'https://www.gov.uk/guidance/gold-acquisitions-imports-investments-and-vat-notice-70121'),
               ('HMRC: Investment gold coins and VAT (VAT Notice 701/21A)', 'https://www.gov.uk/guidance/investment-gold-coins-and-vat-notice-70121a'),
               ('CBIC: Notification No. 9/2025 Integrated Tax (Rate), Schedule IV, headings 7108 and 7113 at 3%', 'https://courier.cbic.gov.in/ECCS/advisory/2025/NOTIFICATION%20NO.%209_2025-INTEGRATED%20TAX%20(RATE)%20-1759486719.pdf'),
               ('GST Council: Sectoral FAQ, gems and jewellery', 'https://www.gstcouncil.gov.in/sites/default/files/2024-02/sectoral-fq-gems-jewellery.pdf'),
               ('UAE Ministry of Finance: Value Added Tax (VAT)', 'https://mof.gov.ae/en/public-finance/tax/value-added-tax-vat/'),
               ('IRAS: Supplies exempt from GST (investment precious metals)', 'https://www.iras.gov.sg/taxes/goods-services-tax-(gst)/charging-gst-(output-tax)/when-is-gst-not-charged/supplies-exempt-from-gst'),
               ('Singapore Customs: GST exemption for investment precious metals', 'https://www.customs.gov.sg/at-customs/arriving-in-singapore/gst-exemption-for-investment-precious-metals/'),
               ('The Royal Mint: Britannia 2025 1 oz gold bullion coin', 'https://royalmint.com/invest/bullion/bullion-coins/gold-coins/britannia-2025-1oz-gold-bullion-coin'),
               ('The Royal Mint: Britannia 1 g minted gold bar', 'https://royalmint.com/invest/bullion/bullion-bars/gold-bars/britannia-1g-minted-gold-bar'),
               ('Royal Canadian Mint: 2025 Gold Maple Leaf 1 oz 99.99% pure (bullion)', 'https://www.mint.ca/en/shop/coins/2025/2025-gml-1-oz-9999-pure-gold-coin-bullion'),
               ('The Perth Mint: Australian Kangaroo 2026 1 oz gold bullion coin', 'https://www.perthmint.com/shop/bullion/bullion-coins/australian-kangaroo-2026-1oz-gold-bullion-coin/')],
      howto=_steps, date="2026-12-06", updated="2026-12-26", cat="howto")
