_za_sarb = "https://www.resbank.co.za/en/home/what-we-do/financial-markets/gold-coins-purchased-from-the-public"
_za_pma = "https://lawlibrary.org.za/akn/za/act/2005/37/eng@2006-04-21"
_za_sars = "https://www.sars.gov.za/media-release/sars-commissioner-welcomes-constitutional-court-judgement-on-zero-rating-of-gold/"
_za_mint = "https://www.samint.co.za/2024-range/"

_za_steps = [
    ("Choose the form of gold", "Most private buyers choose Krugerrands or other legal tender gold coins, refined bullion bars, or 9ct and 18ct jewellery. Each is priced differently above its gold value."),
    ("Buy from the South African Mint or an authorised dealer", "The South African Reserve Bank does not sell coins to the public. It says Krugerrands can be bought from the South African Mint or an authorised coin dealer."),
    ("Work out the gold value", "Multiply the fine gold weight by the day's rand price per gram of pure gold. A 1 oz Krugerrand holds 31.1035 g of fine gold."),
    ("Ask for the selling price, the buy back price and VAT", "Ask what the dealer charges, what it would pay you for the same item today, and whether the price includes VAT at 15%."),
    ("Never buy raw gold from a private seller", "Buying unrefined gold or gold below 99.9% purity in raw form without a licence is an offence under the Precious Metals Act, and the buyer must check that the seller is entitled to sell it."),
    ("Keep the invoice", "Keep the tax invoice with the dealer's name, the item, its weight and purity, the date and the price you paid. You will need it to sell and to work out any gain."),
]

_za_fine = 0.91667
_za_sizes = [("1 oz", 1.0), ("1/2 oz", 0.5), ("1/4 oz", 0.25), ("1/10 oz", 0.1)]
_za_rows = [[n, f"{oz * OZT:.3f} g", f"{oz * OZT / _za_fine:.2f} g", money(oz * OZT * g(24))] for n, oz in _za_sizes]

_za_ex_gold = OZT * g(24)
_za_ex_price = round(_za_ex_gold * 1.06, -1)
_za_ex_buy = round(_za_ex_gold * 0.98, -1)

guide("how-to-buy-gold-in-south-africa", "How to Buy Gold in South Africa: Krugerrands, Bars, Rules", "How to buy gold in South Africa",
      "How to buy gold in South Africa: Krugerrands from the Mint or authorised dealers, VAT, the law on raw gold, and selling coins back to the Reserve Bank.",
      "mark", 8, f'''
<p><strong>To buy gold in South Africa, buy Krugerrands or other legal tender gold coins from the South African Mint or an authorised coin dealer, refined bullion bars from an established dealer, or jewellery from a jeweller, and compare the price with the gold the item contains.</strong> The South African Reserve Bank (SARB) does not sell coins to the public, but it does buy Krugerrands back for their gold content. Never buy raw or unrefined gold from a private seller: under the Precious Metals Act, 2005, acquiring it without a licence or permit is an offence.</p>
<p>The rand price of gold per gram, for 24K to 9ct, is on the <a href="/gold-price/zar/">gold price in South African rand</a> page. This guide covers where and how to buy.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _za_steps)}</ol>

<h2>Where people buy gold in South Africa</h2>
<ul>
<li><strong>The South African Mint.</strong> The Mint issues the Krugerrand and sells its collectable range through its own order form. Its 2024 range lists Krugerrands from 1/50 oz to 2 oz, struck in gold of 916.67 fineness (22 karat).</li>
<li><strong>Authorised coin dealers.</strong> The SARB page on gold coins says Krugerrands can be bought from the South African Mint or an authorised coin dealer, and the Mint publishes a list of its authorised dealers. Dealers sell coins and bars above their gold value and buy them back below their selling price.</li>
<li><strong>Jewellers.</strong> Jewellery is priced on its gold content plus design, making and the shop's margin. In South Africa it is usually sold as 9ct (37.5% gold) or 18ct (75% gold). Ask for the weight in grams and the carat on the invoice.</li>
<li><strong>A gold ETF on the JSE.</strong> NewGold, listed on the Johannesburg Stock Exchange since 2004, holds its gold in London Good Delivery bars; the same fund has a secondary listing in Nairobi, described in <a href="/guides/how-to-buy-gold-in-kenya/">how to buy gold in Kenya</a>.</li>
<li><strong>Not from the Reserve Bank.</strong> The SARB states plainly: it "does not sell coins to the public".</li>
</ul>
<p>Before paying a website or a seller you do not know, read <a href="/guides/how-to-avoid-gold-scams/">how to avoid gold scams</a> and <a href="/guides/how-to-spot-fake-gold-coins/">how to spot fake gold coins</a>.</p>

<h2>How much gold is in each Krugerrand</h2>
<p>A Krugerrand contains its stated weight in fine gold, alloyed with copper to 916.67 fineness. The table works out the fine gold and the total weight of the common sizes from those figures. The value column uses an <strong>example</strong> price, not today's price. All six sizes, proof and bullion coins and UK tax are in <a href="/guides/how-to-buy-krugerrands/">how to buy Krugerrands</a>.</p>
{tbl(["Krugerrand", "Fine gold", "Total weight (916.67 fine)", "Gold value at the example price (USD)"], _za_rows, "Fine gold and total weight of Krugerrand sizes")}
{EX}
<p>See <a href="/guides/how-to-buy-gold-coins/">how to buy gold coins</a> for how the Krugerrand compares with other bullion coins, and the <a href="/tools/gold-value-calculator/">gold value calculator</a> to value any weight and carat at today's price.</p>

<h2>How to compare a dealer's price</h2>
<p>Turn every quote into a premium over the gold the item contains. These figures are an <strong>example</strong>: a 1 oz Krugerrand with a gold value of {money(_za_ex_gold)} offered at {money(_za_ex_price)} carries a premium of {money(_za_ex_price - _za_ex_gold)}, or {(_za_ex_price / _za_ex_gold - 1) * 100:.1f}% of its gold value. If the same dealer would buy it back at {money(_za_ex_buy)}, the round trip cost is {money(_za_ex_price - _za_ex_buy)}. Ask both prices on the same day, at more than one dealer, and ask whether VAT is included.</p>

<h2>VAT on gold in South Africa</h2>
<p>The standard VAT rate is 15%. Section 11(1)(f) of the VAT Act zero-rates gold only when it is supplied in prescribed forms to the SARB, the South African Mint or a registered bank. In June 2026 the Constitutional Court confirmed, in Lueven Metals v SARS, that this does not apply to second-hand or recycled gold such as scrap jewellery, according to SARS (23 June 2026). For a private buyer, the practical step is to ask the dealer whether the quoted price includes VAT and to keep the tax invoice. The <a href="/gold-price/zar/">rand gold price page</a> sets out the VAT rule and the 2026 Budget proposal to repeal the zero rating. Tax rules change, so confirm with SARS or a registered tax practitioner.</p>

<h2>Raw gold: what the Precious Metals Act forbids</h2>
<p>If a private seller offers you gold nuggets, gold dust or "raw" bars, the law is strict. The Precious Metals Act, 2005 (Act 37 of 2005) sets these rules:</p>
{tbl(["Rule", "What the Act says", "Section"], [
    ["Unwrought precious metal", "Precious metal that is unrefined, or refined to less than 99.9% purity, in the forms the Act lists", "1"],
    ["Who may hold it", "No person may acquire, possess or dispose of unwrought precious metal unless licensed, authorised or holding a permit or certificate under the Act", "4(1), 4(3)"],
    ["Part-made gold", "Similar rules apply to semi-fabricated metal such as sheet, wire, granules or rod; a jeweller's permit is one of the allowed grounds", "5(1)"],
    ["The buyer's duty", "Buying unwrought or semi-fabricated precious metal without satisfying yourself that the seller is entitled to sell it is an offence", "20(1)(b)"],
    ["Penalty", "A fine of up to R1 million, imprisonment of up to 20 years, or both", "20(1)"],
    ["Export", "Unwrought or semi-fabricated gold may be exported only with National Treasury approval", "12(1)"],
], "Main rules of South Africa's Precious Metals Act, 2005, on raw and part-made gold")}
<p>The definition of unwrought precious metal excludes articles "processed or manufactured for one or more specific industrial, professional or artistic uses". If anyone offers you gold that is not a finished coin, refined bar or piece of jewellery, ask the South African Diamond and Precious Metals Regulator or a lawyer before you go further. This is a summary of the Act, not legal advice.</p>

<h2>Selling Krugerrands back to the Reserve Bank</h2>
<p>The SARB buys legal tender gold coins from the public, which gives you a floor to compare with a dealer's buy back price.</p>
{tbl(["Point", "SARB rule"], [
    ["Coins it buys", "Legal tender gold coins: Krugerrands, Natura and Protea series; not commemorative R5 circulation coins"],
    ["Price paid", "Gold content only, at the prevailing gold price, including proof coins; no extra for scarcity"],
    ["Payment", "In rand, electronically into your bank account, with a receipt at the time"],
    ["When", "Wednesdays, 09:00 to 12:00, by appointment only"],
    ["Documents", "Green barcoded ID book or smart ID card, proof of address and a bank statement, each not older than three months"],
    ["Festive pause", "Paused from 10 December 2026; resumes 12 January 2027"],
], "South African Reserve Bank rules for buying gold coins from the public, read 22 December 2026")}
<p>Because the SARB pays only for gold content, a coin bought at a high premium will not return that premium there. Our guide to <a href="/guides/how-to-sell-gold-coins/">selling gold coins</a> compares other ways to sell.</p>

<h2>Taking Krugerrands abroad</h2>
<p>Gold coins fall under South Africa's exchange control rules. The SARB's Currency and Exchanges guidelines for individuals, in the version we read (section 3.2), let residents export Krugerrands worth up to R30 000 as gifts to non-residents, in addition to the single discretionary allowance, with a SARS customs declaration. The SARB has since published a 2026 version, so check the current text or ask your bank before you travel.</p>

<p>This guide explains how buying gold works in South Africa. It is not legal, tax or investment advice, and it does not recommend any product or dealer. For personal decisions, speak to a registered tax practitioner or a licensed financial adviser.</p>''',
      faqs=[("Where can I buy Krugerrands in South Africa?", "From the South African Mint or an authorised coin dealer. The South African Reserve Bank does not sell coins to the public, though it buys legal tender gold coins back for their gold content."),
            ("Is it legal to buy raw gold in South Africa?", "Not without a licence or permit. Under the Precious Metals Act, 2005, no person may acquire, possess or dispose of unwrought precious metal unless licensed or authorised, and buying it without checking that the seller is entitled to sell is an offence. The penalty is a fine of up to R1 million, up to 20 years in prison, or both."),
            ("Does the Reserve Bank buy gold coins?", "Yes. The SARB buys Krugerrands, Natura and Protea coins from the public for their gold content at the prevailing gold price, on Wednesdays from 09:00 to 12:00 by appointment. The service is paused from 10 December 2026 to 12 January 2027."),
            ("Is there VAT on gold in South Africa?", "The standard rate is 15%. Section 11(1)(f) of the VAT Act zero-rates gold only when supplied in prescribed forms to the Reserve Bank, the South African Mint or a registered bank, and not second-hand or recycled gold. Ask a dealer whether its price includes VAT.")],
      tools=[("/gold-price/zar/", "Gold price in South African rand"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/gold-unit-converter/", "Gold Unit Converter")],
      keyfigs=[("Krugerrand fineness", "916.67"), ("Fine gold in 1 oz coin", "31.1035 g"), ("VAT rate", "15%")],
      howto=_za_steps, date="2026-12-22", cat="howto",
      sources=[("South African Reserve Bank: Gold Coins Purchased from the Public", _za_sarb),
               ("Precious Metals Act, 2005 (Act 37 of 2005), Laws.Africa / Law Library", _za_pma),
               ("SARS: Commissioner welcomes Constitutional Court judgement on zero-rating of gold (23 June 2026)", _za_sars),
               ("South African Mint: 2024 Collectable Coin Range (Krugerrand sizes and fineness)", _za_mint),
               ("South African Reserve Bank: Currency and Exchanges Guidelines for Individuals (section 3.2, Krugerrand coins)", "https://www.resbank.co.za/content/dam/sarb/what-we-do/financial-markets/gold-coins-purchased-from-the-public/Currency%20and%20Exchanges%20Guidelines%20for%20Individuals.pdf")])
