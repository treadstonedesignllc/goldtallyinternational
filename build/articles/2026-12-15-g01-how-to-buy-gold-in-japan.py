_jp_steps = [
    ("Choose the form of gold", "Decide between bullion bars and coins, jewellery marked K24, K22 or K18, or a gold investment account or accumulation plan offered by a dealer or financial firm. Each is taxed differently when you sell."),
    ("Read the purity mark", "Japanese gold is usually stamped with its karat (K24, K18) or its fineness in parts per thousand (999.9, 750). The mark tells you how much pure gold each gram contains."),
    ("Compare the price with the gold value", "Multiply the weight in grams by the purity and by the day's yen price for 1 gram of pure gold. The difference is the premium, making charge and dealer margin."),
    ("Ask for the buy back terms", "Ask what the same seller pays when you sell the piece back, and whether a fee applies. The gap between the selling and buying price is your round trip cost."),
    ("Keep the receipt", "The purchase price and date decide your taxable gain when you sell, and whether the gain is short term or long term."),
    ("Expect identity checks when you sell", "Since October 2019 a business that buys gold bullion must keep a copy of the seller's identity document to claim its consumption tax credit, so bring a driving licence or My Number card."),
]

_jp_marks = [("K24", "999.9", 99.99), ("K22", "916", 91.67), ("K18", "750", 75.0), ("K14", "585", 58.5), ("K10", "417", 41.7)]
_jp_rows = [[k, f, f"{p:g}%", f"{10 * p / 100:.2f} g"] for k, f, p in _jp_marks]

guide("how-to-buy-gold-in-japan", "How to Buy Gold in Japan: Marks, Tax on Sale and ID Rules", "Buying gold in Japan",
      "How to buy gold in Japan: K24 and K18 marks, how a gain is taxed when you sell, the 2 million yen payment record, ID checks and the 1 kg customs rule.",
      "mark", 8, f'''
<p><strong>To buy gold in Japan, choose bars, coins or jewellery from a bullion dealer, a jeweller or a gold investment account, check the purity mark (K24 or 999.9 for pure gold, K18 or 750 for 75% gold), and keep the receipt, because a gain is taxed when you sell.</strong> According to Japan's National Tax Agency, a gain on selling gold bullion is normally capital gains income taxed together with your other income, after a special deduction of up to 500,000 yen a year. When you sell bullion for more than 2 million yen, the buyer files a payment record with the tax office.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _jp_steps)}</ol>

<h2>Where people buy gold in Japan</h2>
<ul>
<li><strong>Bullion dealers and refiners that sell to the public.</strong> They sell bars and coins at a price set from the day's gold price plus a premium. Ask for both the selling and the buying price before you pay. Gold sales in Japan carry the 10% consumption tax, and dealers' posted prices per gram normally include it, both the price you pay and the price they pay you (see <a href="/gold-price/jpy/#jpy-shop-pricing">how Japanese dealers price gold</a>).</li>
<li><strong>Jewellers.</strong> Jewellery is priced on its gold content plus design and making costs. Ask for the weight in grams and the karat on the receipt.</li>
<li><strong>Gold investment accounts and accumulation plans.</strong> Some dealers and financial firms let you buy gold in small monthly amounts and hold it in an account. The National Tax Agency notes that some gold investment accounts are taxed in a different way from bullion you hold yourself (see the tax section below), so ask the provider which rule applies.</li>
</ul>
<p>Whoever you buy from, check the business name and address, read <a href="/guides/how-to-buy-gold-online-safely/">how to buy gold online safely</a> before paying a website, and use the <a href="/gold-price/jpy/">gold price in Japanese yen</a> page to see the day's rate per gram.</p>

<h2>Purity marks on Japanese gold</h2>
<p>Gold in Japan is usually marked with K and the karat, or with its fineness in parts per thousand. Pure gold is 24 karats, so K18 means 18 parts in 24, or 75% gold. The table shows the common marks and how much pure gold 10 g of each contains.</p>
{tbl(["Karat mark", "Fineness mark", "Gold content", "Pure gold in 10 g"], _jp_rows, "Karat and fineness marks and the pure gold in 10 g")}
<p>The figures are the standard fineness values; see <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> and <a href="/guides/gold-karats-explained/">gold karats explained</a>. The <a href="/tools/karat-purity-converter/">karat and purity converter</a> works out any other mark.</p>

<h2>How to compare prices</h2>
<p>Turn every quote into the price you pay above the gold the item contains. For a 100 g bar of 999.9 gold, the gold content is 99.99 g. Multiply that by the day's yen price for 1 gram of pure gold, add 10% if the dealer's price includes consumption tax, then compare it with the dealer's selling price. The difference, as a percentage of the gold value, is the premium. For jewellery the gap is larger, because it includes design and making costs that a buyer does not pay back when you sell. Our guide to the <a href="/guides/gold-premium-over-spot/">premium over spot</a> shows the method, and the <a href="/tools/gold-value-calculator/">gold value calculator</a> does the arithmetic for any weight and karat. For bar sizes and brands, see <a href="/guides/how-to-buy-gold-bars/">how to buy gold bars</a>.</p>

<h2>How a gain on gold is taxed when you sell</h2>
<p>The National Tax Agency's tax answer No. 3161 (law as of 1 April 2026) sets out the rules for individuals selling gold bullion:</p>
{tbl(["Situation", "How the gain is treated", "Source"], [
    ["Gold bullion held 5 years or less", "Short term capital gain, taxed together with salary and other income", "NTA No. 3161"],
    ["Gold bullion held more than 5 years", "Long term capital gain: after the deduction, half the gain is taxable", "NTA No. 3161"],
    ["Special deduction", "Up to 500,000 yen a year, across all such gains in the year, short term gains first", "NTA No. 3161"],
    ["Selling regularly for profit", "Business income or miscellaneous income, depending on the facts", "NTA No. 3161"],
    ["Some gold investment accounts", "Taxed separately at 20.315%, withheld at source, and not combined in your return", "NTA No. 3161"],
], "Income tax on selling gold in Japan, individuals")}
<p>For example, if you held a bar for more than 5 years and your only gain of this kind in the year is 1,000,000 yen, you deduct 500,000 yen and half of the remaining 500,000 yen, which is 250,000 yen, is added to your taxable income. These rules can change, so confirm your position with the National Tax Agency or a licensed tax accountant (zeirishi).</p>

<h2>The 2 million yen payment record</h2>
<p>Since 1 January 2012, a business that buys gold bullion as part of its trade must file a payment record (shiharai chosho) with the tax office when it pays more than 2 million yen for gold or platinum bullion or gold or platinum coins, according to the National Tax Agency. The record lets the tax office match the sale with your tax return. In the tax year to June 2015 alone, the agency reported 2,627 cases where gains on gold and similar items had not been declared correctly, so keep your purchase receipt to prove your cost.</p>

<h2>ID checks when you sell gold bullion</h2>
<p>The National Tax Agency's tax answer No. 6499 explains that when a business buys gold or platinum bullion, it can claim the consumption tax credit on that purchase only if it keeps a copy of the seller's identity document, such as a driving licence or the front of a My Number card. The rule applies to purchases from 1 October 2019. Since April 2019, a business also loses the credit if it knew the goods were smuggled. In practice, a dealer will ask for identification before it buys bullion from you.</p>

<h2>Bringing gold into Japan</h2>
<p>Japan Customs requires travellers entering or leaving Japan to declare gold with a purity of over 90% when its total weight exceeds 1 kg, on the Declaration of Carrying of Means of Payment, separate from the normal baggage declaration. The form is available in the customs inspection areas at airports and seaports, and it can also be filed online through NACCS after registration. Cash, cheques, promissory notes and securities worth more than 1 million yen in total also need a declaration. The Ministry of Finance and Japan Customs say that gold smuggling can lead to imprisonment of up to 5 years, a fine of up to 5 times the value of the gold, or both. If you plan to travel with gold, read <a href="/guides/how-to-declare-gold-at-customs/">how to declare gold at customs</a> and confirm the current rules with Japan Customs before you fly.</p>

<p>This guide explains how buying gold works in Japan. It is not tax or investment advice, and it does not recommend any product or seller. For personal decisions, speak to a licensed tax accountant or financial adviser.</p>''',
      faqs=[("Do I pay tax when I sell gold in Japan?", "Usually, if you make a gain. The National Tax Agency treats a gain on gold bullion as capital gains income taxed with your other income, after a special deduction of up to 500,000 yen a year. If you held the gold for more than 5 years, only half of the gain after the deduction is taxable."),
            ("Does a gold shop in Japan report my sale?", "When a business pays more than 2 million yen for gold or platinum bullion or coins, it must file a payment record with the tax office. This has applied since 1 January 2012."),
            ("Why does a Japanese gold buyer ask for my ID?", "A business that buys gold or platinum bullion must keep a copy of the seller's identity document to claim its consumption tax credit, under a rule that applies to purchases from 1 October 2019."),
            ("What does K18 mean on Japanese gold?", "K18 means 18 karat gold: 18 parts gold in 24, or 75% gold. It is also marked 750. K24 or 999.9 is pure gold."),
            ("Do I need to declare gold when I enter Japan?", "Yes, if you carry gold of over 90% purity weighing more than 1 kg in total. Japan Customs requires a declaration on the form for carrying means of payment.")],
      tools=[("/gold-price/jpy/", "Gold price in Japanese yen"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[("Special deduction on gains", "Up to ¥500,000 a year"), ("Payment record on a sale", "Over ¥2 million"), ("Customs declaration", "Bullion over 1 kg")],
      howto=_jp_steps, date="2026-12-15", updated="2026-12-26", cat="howto",
      corrections=[("2026-12-26", "The customs section and FAQ said gold of 90% purity or more must be declared above 1 kg. Japan Customs sets the rule for gold of over 90% purity above 1 kg in total, on entry or departure; both now say so.")],
      sources=[("National Tax Agency: No. 3161, income from selling gold bullion (law as of 1 April 2026)", "https://www.nta.go.jp/taxes/shiraberu/taxanswer/joto/3161.htm"),
               ("National Tax Agency: No. 6499, keeping identity documents for taxable purchases of gold or platinum bullion", "https://www.nta.go.jp/taxes/shiraberu/taxanswer/shohi/6499.htm"),
               ("National Tax Agency: consumption tax law revision notice, April 2019 (revised December 2024)", "https://www.nta.go.jp/publication/pamph/shohi/kaisei/201904.htm"),
               ("National Tax Agency: investigations into capital gains on gold bullion (payment record since 1 January 2012)", "https://www.nta.go.jp/information/release/kokuzeicho/2015/shotoku_shohi/sanko04_05.htm"),
               ("Japan Customs: Customs Answer 7305, carrying cash and gold bullion into or out of Japan", "https://www.customs.go.jp/tetsuzuki/c-answer/keitaibetsuso/7305_jr.htm"),
               ("Japan Customs (English): Customs Answer 7305, declaration of carrying means of payment", "https://www.customs.go.jp/english/c-answer_e/keitaibetsuso/7305_e.htm"),
               ("Japan Customs and Ministry of Finance: stronger enforcement against gold smuggling (November 2024)", "https://www.customs.go.jp/mizugiwa/gold/reinforce.htm")])
