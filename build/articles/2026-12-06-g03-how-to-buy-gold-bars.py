_bars = [("1 g", 1.0), ("5 g", 5.0), ("10 g", 10.0), ("1 troy oz", OZT), ("50 g", 50.0), ("100 g", 100.0), ("10 tola", 10 * TOLA), ("1 kg", 1000.0)]
_brows = [[n, f"{w:,.3f} g", f"{w / OZT:,.4f} oz", money(melt(w, 24) * 0.9999)] for n, w in _bars]

guide("how-to-buy-gold-bars", "How to Buy Gold Bars: Where to Buy, Sizes and Premiums", "Buying gold bars",
      "How to buy gold bars: where to buy, which size costs less per gram, the marks and refiners that resell easily, the premium over spot and checks on delivery.",
      "tola", 9, EX + f'''
<p><strong>When buying a gold bar, choose a bar of 999.9 fineness from a widely recognised refiner, in a size that matches how you may want to sell later, and compare the price as a premium over the value of the gold it contains.</strong> Larger bars cost less per gram but are harder to sell in part. Check the marks and serial number against your invoice when it arrives.</p>

<h2>Where to buy gold bars</h2>
<p>Gold bars are sold by bullion dealers (online and in shops), by some refiners and national mints directly, by some banks, and in South Asia and the Gulf by jewellers who stock bars and biscuits. Whoever you choose, ask for the price per gram and the buy back price before you pay, and get an invoice that names the refiner, weight, fineness and serial number. Our guides to <a href="/guides/how-to-buy-gold-from-a-bank/">buying gold from a bank</a> and <a href="/guides/how-to-buy-gold-online-safely/">buying gold online safely</a> cover each route, and <a href="/guides/how-to-avoid-gold-scams/">how to avoid gold scams</a> lists the warning signs of a bad seller.</p>

<h2>Common bar sizes</h2>
<p>Retail bars run from 1 gram to 1 kilogram. In South Asia and the Gulf, the 10 tola bar is also widely traded. The values below use the example price for 999.9 gold.</p>
{tbl(["Bar", "Weight", "Troy ounces", "Gold value (example)"], _brows, "Gold bar sizes and example values")}
<p>Convert any other size with the <a href="/tools/gold-unit-converter/">unit converter</a>. See our <a href="/guides/tola-to-grams/">tola to grams</a> guide for the tola.</p>

<h2>Smaller bar or larger bar?</h2>
<ul>
<li><strong>Price per gram:</strong> making a 1 g bar costs nearly as much as making a 10 g bar, so small bars carry a much higher premium per gram.</li>
<li><strong>Flexibility:</strong> with several smaller bars you can sell part of your holding. A 1 kg bar must be sold whole.</li>
<li><strong>Checking:</strong> buyers may test large bars more thoroughly before paying, which can take longer.</li>
</ul>

<h2>What the marks on a bar mean</h2>
<p>A bar from a major refiner usually shows:</p>
<ul>
<li>The refiner's name or logo</li>
<li>The weight, in grams, kilograms, troy ounces or tola</li>
<li>The fineness, for example 999.9</li>
<li>A serial number, on most bars above a few grams</li>
</ul>
<p>Small minted bars are often sealed in a tamper evident card that repeats these details. Keep it sealed: an opened card can reduce what a buyer will pay. Our guide to <a href="/guides/how-to-read-a-gold-assay-card/">reading a gold assay card</a> explains each detail.</p>

<h2>Why the refiner matters</h2>
<p>The London Bullion Market Association keeps the Good Delivery list of refiners whose large bars are accepted in the London wholesale market. Under the LBMA's Good Delivery rules, a gold bar holds between 350 and 430 fine troy ounces (about 10.9 to 13.4 kg), typically a few ounces either side of 400 oz, about 12.4 kg, at a minimum fineness of 995.0. Each bar must carry a serial number, the refiner's stamp and its fineness, and bars made from January 2019 onwards must also show the year and month of manufacture. Retail buyers rarely buy those, but bars from refiners on the list are widely recognised, which makes them easier to resell. Unbranded bars may need assaying before a dealer buys them.</p>

<h2>How bar prices are set</h2>
<p>A bar's price is the spot value of its gold plus a premium covering refining, minting, distribution and the dealer's margin. When you sell back, dealers pay a little below spot. The gap between the buy and sell price is your round trip cost. Compare dealers on both, and read <a href="/guides/how-to-sell-gold-bars/">how to sell a gold bar</a> to see what buyers check when you sell. Our guide to the <a href="/guides/gold-premium-over-spot/">premium over spot</a> shows how to calculate it, and the <a href="/gold-price/24k/">24K gold price</a> page gives today's spot value per gram, tola and ounce.</p>

<h2>Cast bars and minted bars</h2>
<p>Cast bars are poured into moulds and have a rougher surface and rounded edges. Minted bars are cut from rolled gold and stamped, giving sharp edges and a polished finish. Both can be 999.9 fine. Minted bars often cost slightly more for the finish; cast bars are common in larger sizes.</p>

<h2>Checks when your bar arrives</h2>
<ol>
<li>Compare the refiner, weight, fineness and serial number with the invoice.</li>
<li>Check that tamper evident packaging is intact.</li>
<li>Weigh it on an accurate scale.</li>
<li>If anything looks wrong, contact the seller before opening sealed packaging. Our guide on <a href="/guides/how-to-spot-fake-gold-bars/">spotting fake gold bars</a> lists the warning signs.</li>
</ol>

<h2>Tax and paperwork</h2>
<p>In the UK, HMRC's VAT Notice 701/21 defines investment gold as gold of a purity not less than 995 thousandths in the form of a bar or wafer of a weight accepted by the bullion markets, and supplies of it are exempt from VAT. The EU applies a similar exemption (for one EU country in detail, see <a href="/guides/how-to-buy-gold-in-germany/">how to buy gold in Germany</a>). Singapore Customs treats gold bars of at least 99.5% purity as investment precious metals, free of GST (see <a href="/guides/how-to-buy-gold-in-singapore/">how to buy gold in Singapore</a>). New Zealand's Inland Revenue treats gold of at least 99.5% fineness as fine metal, and a dealer's sale of it is exempt from GST (see <a href="/guides/how-to-buy-gold-in-new-zealand/">how to buy gold in New Zealand</a>). In India, GST is charged on gold bars; our guide to <a href="/guides/how-to-buy-gold-in-india/">buying gold in India</a> covers the rate and the bill. In the UK, bars are subject to capital gains tax, unlike legal tender coins. Keep your invoice: you will need it when you sell. Confirm the current rules in your country.</p>
<p>Carrying a bar across a border is a separate question from buying it, and some countries treat bars far more strictly than jewellery. Vietnam does not allow passport holders to bring gold bars in or take them out at all, while declared jewellery has no upper limit (see <a href="/guides/bringing-gold-to-vietnam/">bringing gold to Vietnam</a>). Before you fly with a bar, check the rules of the country you are going to; <a href="/guides/how-to-declare-gold-at-customs/">how to declare gold at customs</a> covers the main routes.</p>
<p>For a wider view of the options, read <a href="/guides/how-to-buy-physical-gold/">how to buy physical gold</a>.</p>
<p>For the largest retail size in detail, including its weight in ounces and tola, published dimensions and resale checks, read our guide to the <a href="/guides/how-to-buy-1-kg-gold-bar/">1 kg gold bar</a>.</p>''',
      faqs=[("Where can I buy gold bars?", "From bullion dealers online or in shops, from some refiners and national mints, from some banks, and from jewellers in markets such as South Asia and the Gulf. Compare the premium over the gold value and the buy back price, and keep the invoice."),
            ("What size gold bar should I buy?", "Smaller bars cost more per gram but are easier to sell in part. Larger bars cost less per gram but must be sold whole. Many buyers mix sizes."),
            ("What is a Good Delivery gold bar?", "A bar that meets the London Bullion Market Association's standard for the wholesale market: 350 to 430 fine troy ounces, at least 995.0 fine, made by a refiner on the Good Delivery list and marked with a serial number, the refiner's stamp, the fineness and, for bars made from January 2019, the year and month of manufacture."),
            ("Should I open the sealed card on my gold bar?", "It is better not to. Dealers may pay less for bars with opened or damaged packaging."),
            ("Are gold bars 24 karat?", "Most investment bars are 999.9 or 999 fine, which is 24 karat.")],
      tools=[("/tools/gold-unit-converter/", "Unit Converter"), ("/gold-price/24k/", "24K gold price today"), ("/tools/gold-value-calculator/", "Gold Value Calculator")],
      keyfigs=[("Retail bar fineness", "999.9"), ("Good Delivery bar", "350 to 430 oz"), ("10 tola bar", "116.638 g")],
      sources=[("LBMA: Good Delivery Rules, technical specifications for gold bars", "https://www.lbma.org.uk/publications/good-delivery-rules/technical-specifications"),
               ("LBMA: A Guide to the Loco London Precious Metals Market, London Good Delivery gold and silver", "https://www.lbma.org.uk/publications/the-otc-guide/london-good-delivery-gold-and-silver"),
               ("HMRC: Gold acquisitions, imports, investments and VAT (VAT Notice 701/21)", "https://www.gov.uk/guidance/gold-acquisitions-imports-investments-and-vat-notice-70121"),
               ("Singapore Customs: Importing Investment Precious Metals", "https://www.customs.gov.sg/doing-business/import-operations/import-procedures/importing-investment-precious-metals/")],
      date="2026-12-06", updated="2026-12-18", cat="howto")
