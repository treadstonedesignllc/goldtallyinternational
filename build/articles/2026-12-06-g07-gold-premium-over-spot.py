_spot_g = g(24)
_items = [("1 g bar", 1.0, 1.0, 0.12), ("10 g bar", 10.0, 1.0, 0.05), ("1 oz bar", OZT, 1.0, 0.035), ("1 oz coin", OZT, 1.0, 0.05), ("100 g bar", 100.0, 1.0, 0.025)]
_prows = []
for _n, _w, _f, _p in _items:
    _val = _w * _f * _spot_g
    _price = _val * (1 + _p)
    _prows.append([_n, money(_val), money(_price), f"{_p * 100:.1f}%", money(_price / _w)])
_buy = OZT * _spot_g * 1.05
_sell = OZT * _spot_g * 0.98


def _premium_dated():
    """Dated answer line (A41, queue row 41) from the reference spot price; plain fallback without it."""
    from registry import REF, money_ref
    if not REF:
        return ('For today\'s spot value of the gold in any bar or coin, see the live <a href="/gold-price/">gold price today</a>.')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    oz = REF["oz"]
    return (f'At the last reported spot price of {money_ref(oz, "USD", 0)} a troy ounce ({when}), the gold in a 1 oz coin is worth '
            f'{money_ref(oz, "USD", 0)}. An example price of {money_ref(oz * 1.05, "USD", 0)} for that coin is a 5% premium, '
            f'and an example price of {money_ref(oz * 1.10, "USD", 0)} is 10%. The live <a href="/gold-price/">gold price today</a> '
            'page shows the current spot price in your currency.')

guide("gold-premium-over-spot", "Gold Premium Over Spot: How to Calculate and Compare It", "Premium over spot",
      "Gold premium over spot: the formula, a dated 1 oz coin example, why small bars cost more per gram, the EU and UK 80% coin rule and the buy back gap.",
      "bill", 7, EX + f'''
<p><strong>The premium over spot is how much more than the value of its gold a bar or coin costs.</strong> To calculate it, divide the price by the spot value of the pure gold the item contains, subtract 1 and multiply by 100. It is the single best way to compare dealers and products, because it removes differences in size and karat. Check the buy back price too: the gap between what you pay and what a dealer pays back is your real cost.</p>
<p>{_premium_dated()}</p>

<h2>What spot means</h2>
<p>The spot price is the current wholesale price for one troy ounce of pure gold, usually quoted in US dollars. Our guide <a href="/guides/gold-spot-price-explained/">What is the spot price of gold?</a> explains where it comes from, and <a href="/guides/what-moves-the-gold-price/">what moves the gold price</a> covers the interest rates, currency moves and demand behind its changes. The <a href="/gold-price/24k/">24K gold price</a> page shows it per gram, tola and ounce in your currency.</p>

<h2>The formula</h2>
<p><strong>Premium % = (price ÷ (pure gold weight × spot price per unit) − 1) × 100</strong></p>
<p>Worked example: a 1 oz coin offered at {money(OZT * _spot_g * 1.05)} when spot is {money(SPOT)} per ounce. {money(OZT * _spot_g * 1.05)} ÷ {money(SPOT)} = 1.05. Subtract 1 and multiply by 100: the premium is 5%.</p>

<h2>Example premiums by product</h2>
<p>The premiums in this table are examples to show the method, not current market figures. Real premiums vary by dealer, product, demand and country.</p>
{tbl(["Product", "Gold value", "Example price", "Premium", "Price per gram"], _prows, "Example premiums by product")}
<p>The pattern holds in most markets: the smaller the item, the higher the premium per gram, because minting and handling cost almost the same whatever the size. Our guide to the <a href="/guides/how-to-buy-1-kg-gold-bar/">1 kg gold bar</a> looks at the large end of the range, and <a href="/guides/how-to-buy-silver-vs-gold/">gold or silver investment</a> compares premiums on the two metals.</p>

<h2>Why premiums differ</h2>
<ul>
<li><strong>Size:</strong> fixed costs spread over less gold make small items dearer per gram.</li>
<li><strong>Product:</strong> coins usually carry more than bars; proof and collector coins carry much more.</li>
<li><strong>Demand:</strong> when many people buy at once, premiums tend to rise because supply of small bars and coins is limited.</li>
<li><strong>Payment method:</strong> some dealers charge more for card payments than for bank transfers.</li>
<li><strong>Tax:</strong> where VAT or GST applies, it adds to what you pay. Investment gold is VAT exempt in the UK and EU; India charges 3% GST on bars and coins.</li>
</ul>

<h2>When is a coin's premium too high to count as investment gold?</h2>
<p>In the European Union and the United Kingdom the premium also decides the tax. Article 344 of the EU VAT Directive (2006/112/EC) treats as investment gold, exempt from VAT, gold bars and wafers of at least 995 thousandths purity in weights accepted by the bullion markets, and gold coins of at least 900 thousandths minted after 1800 that are or were legal tender and are normally sold at no more than 80% above the open market value of their gold. Member states may leave bars of 1 gram or less out of the exemption. HMRC states the same coin test as a price of no more than 180% of the gold value in <a href="https://www.gov.uk/guidance/investment-gold-coins-and-vat-notice-70121a" rel="noopener">VAT Notice 701/21A</a>. A coin type normally sold above that limit, such as many proof and collector coins, is not investment gold, so VAT can apply to it.</p>

<h2>The round trip: buying and selling</h2>
<p>Dealers buy back below spot, so your total cost is the gap between the two. For example, if you buy a 1 oz coin at a 5% premium ({money(_buy)}) and the dealer's buy back price is 2% under spot ({money(_sell)}), the round trip costs {money(_buy - _sell)}, about 7% of the gold value, before any change in the gold price. Ask every dealer for both prices. Our guide on <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">how to get the best price selling gold</a> covers what buyers deduct and how to compare offers.</p>

<h2>How to compare quotes</h2>
<ol>
<li>Check today's spot price at the moment you get the quote.</li>
<li>Find the pure gold content of each item. For 22K coins, use the gold content, not the total weight. Our <a href="/guides/how-to-buy-gold-coins/">gold coins guide</a> lists them.</li>
<li>Calculate the premium for each quote.</li>
<li>Add delivery, insurance, payment fees and tax.</li>
<li>Note each dealer's buy back price for the same item.</li>
</ol>
<p>A price far below spot is a warning sign rather than a bargain. See <a href="/guides/how-to-spot-fake-gold-bars/">how to spot fake gold bars</a> before you pay.</p>
<p>The <a href="/tools/gold-value-calculator/">gold value calculator</a> gives the gold value for any weight and karat, which is the number you divide by.</p>

<h2>Premiums on jewellery</h2>
<p>Jewellery does not have a premium in the same sense. Its price adds making charges and tax, which are not recovered when you sell. See <a href="/guides/gold-making-charges-explained/">making charges explained</a>.</p>
<p>For the full buying process, read <a href="/guides/how-to-buy-physical-gold/">how to buy physical gold</a>.</p>''',
      faqs=[("What is a normal premium over spot for gold?", "It depends on size, product, dealer and demand. Large bars carry the smallest premiums, small bars and coins more, collector coins the most. Compare several dealers on the same day."),
            ("Why do gold coins cost more than bars?", "Coins cost more to mint and are widely recognised, so dealers charge more over the gold value than for bars of the same weight."),
            ("Do I get the premium back when I sell?", "Usually not in full. Dealers pay close to or slightly below spot, so the premium is part of your cost."),
            ("What premium stops a gold coin being VAT free in the UK and EU?", "A coin type normally sold at more than 80% above the value of its gold (more than 180% of the gold value, in HMRC's wording) is not investment gold, so the VAT exemption does not apply to it. The coin must also be at least 900 thousandths pure, minted after 1800 and legal tender now or in the past."),
            ("How do I calculate the premium on a 22K coin?", "Use the pure gold content, for example 31.103 g for a 1 oz Krugerrand, not its total weight. Divide the price by the spot value of that gold, subtract 1 and multiply by 100. A price of 1.04 times the gold value is a 4% premium.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/24k/", "24K gold price today"), ("/tools/gold-unit-converter/", "Unit Converter")],
      keyfigs=[("Formula", "(Price ÷ gold value − 1) × 100"), ("Smaller items", "Higher premium"), ("Also check", "Buy back price")],
      sources=[("Karnataka Commercial Taxes Department: Updated schedule of CGST rates on goods as on 31 March 2021, under Notification 1/2017-Central Tax (Rate) (Schedule V, 1.5% central GST: headings 7108 and 7113)", "https://gst.kar.nic.in/Documents/General/GSTratescheduleforgoodsason31032021.pdf"),
               ("Council Directive 2006/112/EC, Article 344: definition of investment gold (legislation.gov.uk)", "https://www.legislation.gov.uk/eudr/2006/112/article/344"),
               ("HMRC: Investment gold coins (VAT Notice 701/21A)", "https://www.gov.uk/guidance/investment-gold-coins-and-vat-notice-70121a")],
      corrections=[("2026-12-28", "The 22K coin answer gave the pure gold in a 1 oz Krugerrand as 31.104 g. The coin holds one troy ounce of pure gold, which is 31.1034768 g (NIST Handbook 44), so it now reads 31.103 g."), ("2026-12-16", "The 22K coin answer and the formula summary said only to divide the price by the gold value, which gives a ratio, not a premium; both now subtract 1 and multiply by 100, as the formula section does.")],
      updated="2026-12-28", date="2026-12-06", cat="howto")
