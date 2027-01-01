_coins = [
    ("Britannia (UK)", "Royal Mint", 31.210, "999.9", 31.207),
    ("Sovereign (UK)", "Royal Mint", 7.988, "916.7", 7.322),
    ("Maple Leaf (Canada)", "Royal Canadian Mint", 31.110, "999.9", 31.103),
    ("Krugerrand (South Africa)", "Rand Refinery", 33.930, "916.7", 31.103),
    ("American Eagle (US)", "US Mint", 33.931, "916.7", 31.103),
    ("Philharmonic (Austria)", "Austrian Mint", 31.103, "999.9", 31.103),
    ("Kangaroo (Australia)", "Perth Mint", 31.107, "999.9", 31.103),
    ("Centenario (Mexico)", "Mexican Mint", 41.666, "900", 37.500),
]
_crows = [[n, m, f"{gw:.3f} g", f, f"{fw:.3f} g", money(melt(fw, 24))] for n, m, gw, f, fw in _coins]

guide("how-to-buy-gold-coins", "How to buy gold coins: bullion coins compared", "Buying gold coins",
      "How to buy gold bullion coins: the major coins compared by weight and gold content, bullion versus collector coins, premiums, tax and how to check a coin.",
      "mark", 9, EX + f'''
<p><strong>For investment, buy bullion coins from major national mints, such as the Britannia, Maple Leaf, Krugerrand, American Eagle, Philharmonic or Kangaroo, and compare prices by the gold they contain, not by the coin's face value.</strong> A 1 ounce bullion coin contains at least one troy ounce of pure gold whatever its alloy. Avoid paying collector premiums unless you collect coins for their own sake.</p>

<h2>The major bullion coins compared</h2>
<p>Some coins are 24K (999.9). Others are 22K (916.7) and weigh more so that they still contain a full ounce of gold. Values use the example price.</p>
{tbl(["Coin", "Mint", "Total weight", "Fineness", "Pure gold", "Gold value (example)"], _crows, "Gold bullion coins compared")}
<p>The <a href="/tools/gold-value-calculator/">gold value calculator</a> gives today's value for any of these weights.</p>

<h2>22K coins and 24K coins</h2>
<p>A 22K coin such as the Krugerrand or American Eagle contains the same ounce of gold as a 24K coin, plus a small amount of copper that makes it harder and more resistant to scratches. You pay for the gold, not the alloy. 24K coins are softer and mark more easily. Our <a href="/guides/22k-vs-24k-gold/">22K vs 24K guide</a> explains the difference.</p>

<h2>Bullion coins and collector coins</h2>
<ul>
<li><strong>Bullion coins</strong> are made in large numbers and priced close to their gold value.</li>
<li><strong>Proof and limited edition coins</strong> have special finishes, low mintages and presentation boxes, and sell for well above their gold value. Dealers buying them back may pay only the gold value; see <a href="/guides/how-to-sell-gold-coins/">how to sell gold coins</a>.</li>
<li><strong>Older coins</strong> such as historic sovereigns may carry a numismatic premium that depends on date and condition. Our guide to <a href="/guides/how-to-buy-gold-sovereigns/">buying gold sovereigns</a> shows how to compare bullion, proof and dated coins on their gold value.</li>
</ul>

<h2>Premiums on coins</h2>
<p>Coins usually cost more over spot than bars of the same weight, because of minting and wider recognition. Fractional coins (1/2, 1/4 and 1/10 oz) cost more again per gram. Compare quotes as a premium over the gold value: see the <a href="/guides/gold-premium-over-spot/">premium over spot</a> guide. Check the spot price on the <a href="/gold-price/usd/">gold price in US dollars</a> page or in your own currency.</p>

<h2>Tax points to know</h2>
<ul>
<li><strong>United Kingdom:</strong> Britannias and sovereigns from 1837 onwards are UK legal tender, and HMRC treats them as currency, so they are exempt from capital gains tax for UK residents. Bars and foreign coins are not. Investment gold coins listed by HMRC are also exempt from VAT.</li>
<li><strong>European Union:</strong> qualifying investment gold coins are exempt from VAT.</li>
<li><strong>Elsewhere:</strong> rules vary. Check with your tax authority before you buy.</li>
</ul>

<h2>Where to buy</h2>
<p>Buy from the issuing mint, a bank or an established bullion dealer; our guide to <a href="/guides/how-to-buy-gold-from-a-bank/">buying gold from a bank</a> covers bank fees and buy back terms. Avoid buying bullion coins from auction sites or individuals unless you can test them, because counterfeit coins exist; our guide on <a href="/guides/how-to-spot-fake-gold-coins/">how to spot fake gold coins</a> lists the official weights and sizes to check. Our guide on <a href="/guides/how-to-buy-gold-online-safely/">buying gold online safely</a> explains how to check a dealer. Our country guides cover local tax and dealer rules for coin buyers in <a href="/guides/how-to-buy-gold-in-the-uk/">the UK</a>, <a href="/guides/how-to-buy-gold-in-the-usa/">the US</a>, <a href="/guides/how-to-buy-gold-in-canada/">Canada</a>, <a href="/guides/how-to-buy-gold-in-australia/">Australia</a> and <a href="/guides/how-to-buy-gold-in-south-africa/">South Africa</a>, home of the Krugerrand.</p>

<h2>Checking a coin</h2>
<ol>
<li>Weigh it on an accurate scale and compare with the table above.</li>
<li>Measure the diameter and thickness against the mint's published specification.</li>
<li>Compare the design details with images on the mint's website. Modern coins from several mints include security features such as micro engraving.</li>
<li>If in doubt, ask a dealer to test it with a precious metal verifier or XRF machine. Our guide on <a href="/guides/how-to-tell-if-gold-is-real/">telling if gold is real</a> covers the tests.</li>
</ol>

<h2>Storing coins</h2>
<p>Keep coins in their capsules or tubes and handle them by the edge. Scratches do not change the gold content but can reduce what a buyer offers. For storage options, see <a href="/guides/how-to-store-gold-safely/">how to store gold safely</a>.</p>
<p>Once you own coins, <a href="/guides/how-to-clean-gold-coins-and-bars/">should you clean gold coins and bars?</a> explains why not, and how to handle and store them.</p>''',
      faqs=[("Which gold coin is best for investment?", "The major bullion coins all contain a set amount of gold and are widely recognised. Differences come down to premium, local recognition and tax treatment where you live."),
            ("Does a Krugerrand contain a full ounce of gold?", "Yes. A 1 oz Krugerrand weighs about 33.93 g at 22K and contains one troy ounce (31.103 g) of pure gold."),
            ("How much gold is in a sovereign?", "A full sovereign weighs about 7.99 g at 22K and contains about 7.32 g of pure gold."),
            ("Are UK gold coins free of capital gains tax?", "For UK residents, Britannias and sovereigns from 1837 onwards are treated as currency and are exempt from capital gains tax. Check current HMRC guidance.")],
      tools=[("/tools/gold-coin-melt-value/", "Gold Coin Melt Value"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/usd/", "Gold price in US dollars"), ("/tools/gold-unit-converter/", "Unit Converter")],
      keyfigs=[("1 oz coin gold", "31.103 g"), ("Sovereign gold", "7.32 g"), ("Krugerrand weight", "33.93 g")],
      sources=[('The Royal Mint: Britannia 2018 one ounce gold bullion coin (31.210 g, 999.9)', 'https://www.royalmint.com/collect/archive/britannia-2018-one-ounce-gold-bullion-coin/'), ('The Royal Mint: South African 2018 Gold Krugerrand 1 oz (33.930 g, .9167)', 'https://www.royalmint.com/collect/archive/south-african-2018-gold-krugerrand-one-ounce-gold-coin-7fa39e9e/'), ('Royal Canadian Mint: 2025 Gold Maple Leaf 1 oz (31.11 g, 99.99%)', 'https://www.mint.ca/en/shop/coins/2025/2025-gml-1-oz-9999-pure-gold-coin-bullion'), ('United States Mint: American Eagle gold coins (1 oz weighs 33.931 g, 91.67% gold)', 'https://www.usmint.gov/learn/coins-and-medals/collectible-coins/american-eagle/gold-proof')],
      corrections=[("2026-12-26", "The coins table, a FAQ and the key figures gave the pure gold in the 1 oz Maple Leaf, Krugerrand, American Eagle and Kangaroo as 31.104 g. Each issuer states one troy ounce of pure gold, which is 31.1034768 g (NIST Handbook 44), so these now read 31.103 g, the same as the Philharmonic row."), ("2026-12-14", "The coins table gave the 1 oz Britannia a total weight of 31.104 g. The Royal Mint states 31.210 g at 999.9 fineness, so it now reads 31.210 g with 31.207 g of pure gold.")],
      updated="2026-12-26", date="2026-12-06", cat="howto")
