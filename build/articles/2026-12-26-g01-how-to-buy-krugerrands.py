_kr_rm = "https://www.royalmint.com/invest/bullion-ranges/world-coins/krugerrand--2024-1oz-gold-bullion-coin/"
_kr_sam = "https://samint.co.za/2022-range"

_kr_sizes = [
    ("1 oz", 33.930, "32.69 mm"),
    ("1/2 oz", 16.965, "27.00 mm"),
    ("1/4 oz", 8.482, "22.00 mm"),
    ("1/10 oz", 3.393, "16.50 mm"),
    ("1/20 oz", 1.697, "12.00 mm"),
    ("1/50 oz", 0.679, "8.00 mm"),
]
_kr_pur = 0.9167


def _kr_fine(w):
    return w * _kr_pur


_kr_rows = [[n, f"{w:.3f} g", d, f"{_kr_fine(w):.2f} g", money(_kr_fine(w) * g(24, "USD"), "USD")] for n, w, d in _kr_sizes]

_kr_g1 = _kr_fine(33.930) * g(24, "USD")
_kr_g10 = _kr_fine(3.393) * g(24, "USD")
_kr_p1 = round(_kr_g1 * 1.04)
_kr_p10 = round(_kr_g10 * 1.12)
_kr_b1 = round(_kr_g1 * 0.98)


def _kr_prem(price, gold):
    return f"{(price / gold - 1) * 100:.1f}%"


_kr_ex_rows = [
    ["1 oz Krugerrand, dealer selling price", money(_kr_g1, "USD"), money(_kr_p1, "USD", 0), _kr_prem(_kr_p1, _kr_g1), money(_kr_p1 / _kr_fine(33.930), "USD")],
    ["1/10 oz Krugerrand, dealer selling price", money(_kr_g10, "USD"), money(_kr_p10, "USD", 0), _kr_prem(_kr_p10, _kr_g10), money(_kr_p10 / _kr_fine(3.393), "USD")],
    ["1 oz Krugerrand, dealer buy back price", money(_kr_g1, "USD"), money(_kr_b1, "USD", 0), _kr_prem(_kr_b1, _kr_g1), money(_kr_b1 / _kr_fine(33.930), "USD")],
]

_kr_steps = [
    ("Pick the size", "The 1 oz coin holds one troy ounce of gold. Fractional sizes hold less gold and usually cost more for each gram of it."),
    ("Work out the gold value", "Multiply the pure gold in the coin (31.10 g for 1 oz) by the day's price per gram of 24K gold."),
    ("Turn each quote into a premium", "Divide the dealer's price by the gold value and subtract 1. Compare premiums and the price per gram of pure gold, not headline prices."),
    ("Ask for the buy back price", "Ask what the same dealer pays for the coin today. The gap between the two prices is what a round trip costs you."),
    ("Check the coin when it arrives", "Weigh it on a scale that reads to 0.01 g and measure the diameter: 33.93 g and about 32.7 mm for the 1 oz coin."),
    ("Keep the invoice", "Keep the dealer's name, the coin, size, year, date and price. You need it to sell and for tax."),
]

guide("how-to-buy-krugerrands", "How to Buy Krugerrands: Sizes, Gold Content and Premiums", "How to buy Krugerrands",
      "How to buy Krugerrands: weight and pure gold of all six sizes, how to judge a dealer's premium, buy back prices, UK VAT and CGT, and how to check a coin.",
      "karat", 7, f'''
<p><strong>To buy Krugerrands, work out how much gold the coin holds, then compare dealers on the premium they charge above that gold value and on the price they pay to buy it back.</strong> A 1 oz Krugerrand weighs 33.930 g of 22 carat gold (916.7 fineness) and contains one troy ounce, 31.10 g, of pure gold, according to the South African Mint and the Royal Mint. The rest of the weight is alloy, which makes the coin harder than pure gold.</p>
<p>The Krugerrand has been struck since 1967, when South Africa introduced a legal tender gold coin linked to the daily gold price. It is sold by dealers in many countries. For South African rules on buying, VAT and selling coins to the Reserve Bank, see <a href="/guides/how-to-buy-gold-in-south-africa/">how to buy gold in South Africa</a>.</p>

<h2>How much gold is in each Krugerrand size?</h2>
<p>The South African Mint lists six gold Krugerrand sizes in its 2022 range. All are 22 carat. The pure gold column multiplies each weight by 0.9167, and the value column is an <strong>example</strong> at the example gold price used across this site, not today's price.</p>
{tbl(["Size", "Weight", "Diameter", "Pure gold", "Example gold value"], _kr_rows, "Gold Krugerrand sizes and gold content")}
{EX}
<p>The diameters are those the South African Mint gives for its 2022 proof coins; the Royal Mint lists 32.77 mm for the 2024 1 oz bullion coin, so allow a small margin when you measure. The 1/4 oz was one of the first fractional sizes, added in 1980, and the 1/20 oz and 1/50 oz were added in 2017 for the coin's 50th year. For today's value, enter the weight and 22 carat in the <a href="/tools/gold-value-calculator/">gold value calculator</a> or check the <a href="/gold-price/22k/">22K gold price</a>.</p>

<h2>Is a Krugerrand 22 or 24 carat?</h2>
<p>The gold Krugerrand is 22 carat, 916.7 parts gold per thousand. Because each coin is heavier than its gold content, a 1 oz Krugerrand still holds a full troy ounce of gold, the same as a 24 carat 1 oz coin such as the Britannia or Maple Leaf. When you compare coins, compare the pure gold, not the total weight. Standard purity figures are on our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page, and <a href="/guides/how-to-buy-gold-coins/">how to buy gold coins</a> compares the main bullion coins side by side.</p>

<h2>How to compare a dealer's price</h2>
<p>Every dealer adds a premium to the gold value to cover minting, transport and its margin. Divide the price by the gold value to see it. The figures below are <strong>examples</strong> at the site's example gold price, with premiums we chose to show the method; they are not quotes from any dealer.</p>
{tbl(["Example", "Gold value", "Example price", "Premium over gold", "Price per gram of pure gold"], _kr_ex_rows, "Example: premium over gold value for Krugerrands")}
<p>The last column is the fair way to compare sizes. A 1/10 oz coin costs far less than a 1 oz coin, but you usually pay more for each gram of gold in it, because the cost of striking a coin does not shrink with its size. The buy back row shows the other side: a dealer may pay less than the gold value, and a coin bought and sold on the same day loses the gap between the two prices. Our guide to the <a href="/guides/gold-premium-over-spot/">gold premium over spot</a> explains what drives the margin.</p>

<h2>Bullion or proof Krugerrands?</h2>
<ul>
<li><strong>Bullion coins</strong> are struck for investors and priced mainly on their gold. The Royal Mint sells the 2024 1 oz coin finished to the South African Mint's bullion standard in a single coin capsule.</li>
<li><strong>Proof coins</strong> are struck to a higher finish in limited numbers for collectors. The South African Mint's 2022 range limited the 1 oz gold proof to 1,000 coins. The gold is the same, but the price is set by collectors and can be far above the gold value.</li>
</ul>
<p>If what you want is the gold, ask for bullion coins and compare premiums. If you pay extra for a proof or a year, the gold value shows how much of the price depends on collector demand when you sell.</p>

<h2>Are Krugerrands VAT free and tax free in the UK?</h2>
<p>The Royal Mint states that its 1 oz Krugerrand is VAT free for private individuals who are not registered for VAT, and that the coins are not exempt from capital gains tax. This is the main difference from the sovereign and the Britannia, which are UK currency and free of capital gains tax. A gain on Krugerrands can be taxed once your total gains for the year pass the annual exempt amount; <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-uk/">tax on selling gold in the UK</a> works through the rules and an example. For the sovereign side, see <a href="/guides/how-to-buy-gold-sovereigns/">how to buy gold sovereigns</a>. VAT and tax on coins differ in every country, so confirm the current rule where you live.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _kr_steps)}</ol>
<p>A coin that is light, the wrong size or offered well below the gold value is a warning sign. <a href="/guides/how-to-spot-fake-gold-coins/">How to spot fake gold coins</a> covers weight, size, ping and magnet checks with official specifications, and <a href="/guides/how-to-sell-gold-coins/">how to sell gold coins</a> covers buyers when you want to sell.</p>
<p>This guide explains how Krugerrands are made and priced. It does not recommend any coin, dealer or amount. For a personal decision, speak to a licensed adviser.</p>''',
      faqs=[("How much gold is in a Krugerrand?", "A 1 oz Krugerrand weighs 33.930 g and contains one troy ounce, 31.10 g, of pure gold. The smaller sizes hold 1/2, 1/4, 1/10, 1/20 or 1/50 of an ounce."),
            ("Is a Krugerrand pure gold?", "No. It is 22 carat gold, 916.7 parts per thousand. The coin is heavier than its gold content, so a 1 oz Krugerrand still contains a full troy ounce of gold."),
            ("Are Krugerrands VAT free in the UK?", "Yes, for private individuals who are not registered for VAT, according to the Royal Mint. They are not exempt from capital gains tax, unlike sovereigns and Britannias."),
            ("Why do small Krugerrands cost more per gram?", "Striking, packing and handling cost about the same for a small coin as for a large one, so the premium is a larger share of the price. Compare sizes on the price per gram of pure gold."),
            ("Can you buy Krugerrands from the South African Reserve Bank?", "No. The Reserve Bank says it does not sell coins to the public. It buys Krugerrands back for their gold content, and new coins come from the South African Mint or authorised dealers.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/22k/", "22K gold price"), ("/gold-price/zar/", "Gold price in rand")],
      keyfigs=[("1 oz Krugerrand", "33.930 g, 22 carat"), ("Pure gold", "31.10 g (1 troy oz)"), ("First struck", "1967")],
      howto=_kr_steps, date="2026-12-26", cat="howto",
      sources=[("South African Mint: 2022 Krugerrand and Big Five range (sizes, mass, diameter)", _kr_sam),
               ("The Royal Mint: Krugerrand 2024 1oz gold bullion coin (fineness, diameter, VAT and CGT)", _kr_rm)])
