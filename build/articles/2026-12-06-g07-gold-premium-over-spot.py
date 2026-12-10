_spot_g = g(24)
_items = [("1 g bar", 1.0, 1.0, 0.12), ("10 g bar", 10.0, 1.0, 0.05), ("1 oz bar", OZT, 1.0, 0.035), ("1 oz coin", OZT, 1.0, 0.05), ("100 g bar", 100.0, 1.0, 0.025)]
_prows = []
for _n, _w, _f, _p in _items:
    _val = _w * _f * _spot_g
    _price = _val * (1 + _p)
    _prows.append([_n, money(_val), money(_price), f"{_p * 100:.1f}%", money(_price / _w)])
_buy = OZT * _spot_g * 1.05
_sell = OZT * _spot_g * 0.98

guide("gold-premium-over-spot", "Gold premium over spot: how to compare dealer prices", "Premium over spot",
      "What the premium over spot is on gold bars and coins, why small items cost more per gram, how to calculate it from any quote, and the buy back spread to check.",
      "bill", 7, EX + f'''
<p><strong>The premium over spot is how much more than the value of its gold a bar or coin costs.</strong> To calculate it, divide the price by the spot value of the pure gold the item contains, subtract 1 and multiply by 100. It is the single best way to compare dealers and products, because it removes differences in size and karat. Check the buy back price too: the gap between what you pay and what a dealer pays back is your real cost.</p>

<h2>What spot means</h2>
<p>The spot price is the current wholesale price for one troy ounce of pure gold, usually quoted in US dollars. Our guide <a href="/guides/gold-spot-price-explained/">What is the spot price of gold?</a> explains where it comes from, and <a href="/guides/what-moves-the-gold-price/">what moves the gold price</a> covers the interest rates, currency moves and demand behind its changes. The <a href="/gold-price/24k/">24K gold price</a> page shows it per gram, tola and ounce in your currency.</p>

<h2>The formula</h2>
<p><strong>Premium % = (price ÷ (pure gold weight × spot price per unit) − 1) × 100</strong></p>
<p>Worked example: a 1 oz coin offered at {money(OZT * _spot_g * 1.05)} when spot is {money(SPOT)} per ounce. {money(OZT * _spot_g * 1.05)} ÷ {money(SPOT)} = 1.05, so the premium is 5%.</p>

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

<h2>The round trip: buying and selling</h2>
<p>Dealers buy back below spot, so your total cost is the gap between the two. For example, if you buy a 1 oz coin at a 5% premium ({money(_buy)}) and the dealer's buy back price is 2% under spot ({money(_sell)}), the round trip costs {money(_buy - _sell)}, about 7% of the gold value, before any change in the gold price. Ask every dealer for both prices.</p>

<h2>How to compare quotes</h2>
<ol>
<li>Check today's spot price at the moment you get the quote.</li>
<li>Find the pure gold content of each item. For 22K coins, use the gold content, not the total weight. Our <a href="/guides/how-to-buy-gold-coins/">gold coins guide</a> lists them.</li>
<li>Calculate the premium for each quote.</li>
<li>Add delivery, insurance, payment fees and tax.</li>
<li>Note each dealer's buy back price for the same item.</li>
</ol>
<p>The <a href="/tools/gold-value-calculator/">gold value calculator</a> gives the gold value for any weight and karat, which is the number you divide by.</p>

<h2>Premiums on jewellery</h2>
<p>Jewellery does not have a premium in the same sense. Its price adds making charges and tax, which are not recovered when you sell. See <a href="/guides/gold-making-charges-explained/">making charges explained</a>.</p>
<p>For the full buying process, read <a href="/guides/how-to-buy-physical-gold/">how to buy physical gold</a>.</p>''',
      faqs=[("What is a normal premium over spot for gold?", "It depends on size, product, dealer and demand. Large bars carry the smallest premiums, small bars and coins more, collector coins the most. Compare several dealers on the same day."),
            ("Why do gold coins cost more than bars?", "Coins cost more to mint and are widely recognised, so dealers charge more over the gold value than for bars of the same weight."),
            ("Do I get the premium back when I sell?", "Usually not in full. Dealers pay close to or slightly below spot, so the premium is part of your cost."),
            ("How do I calculate the premium on a 22K coin?", "Use the pure gold content, for example 31.104 g for a 1 oz Krugerrand, not its total weight, then divide the price by the spot value of that gold.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/24k/", "24K gold price today"), ("/tools/gold-unit-converter/", "Unit Converter")],
      keyfigs=[("Formula", "Price ÷ gold value"), ("Smaller items", "Higher premium"), ("Also check", "Buy back price")],
      date="2026-12-06", cat="howto")
