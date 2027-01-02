_cv_k = [(24, "999", "99.9% (taken as 100% in our examples)"), (22, "916", "91.67%"), (21, "875", "87.5%"), (18, "750", "75%"), (14, "585", "58.5%"), (10, "417", "41.7%"), (9, "375", "37.5%")]
_cv_rows = [[f"{k}K", h, p, money(g(k)), money(melt(5, k)), money(melt(10, k)), money(melt(20, k))] for k, h, p in _cv_k]

_cv_steps = [
    ("Weigh the item in grams", "Use a digital scale that reads to at least 0.1 g, or 0.01 g for small pieces. Weigh each piece on its own."),
    ("Find the karat", "Read the hallmark stamp: 916 or 22K, 750 or 18K, 585 or 14K, 375 or 9K. If there is no stamp, treat the karat as unknown until tested."),
    ("Convert karat to purity", "Divide the karat by 24, or read the fineness number as parts per thousand. 18K is 750 parts per thousand, or 0.75."),
    ("Get today's price of pure gold per gram", "Use a live 24K price per gram in your currency. If you see a price per troy ounce, divide it by 31.1035."),
    ("Multiply", "Weight in grams times purity times the 24K price per gram gives the melt value of the gold."),
    ("Deduct what is not gold", "Subtract the estimated weight of stones, steel parts or other metals before you multiply, or ask a jeweller to weigh them."),
]

guide("how-to-calculate-gold-value-at-home", "How to Calculate Gold Value at Home: Weight × Purity × Price", "Calculating gold value",
      "Gold value = weight in grams × purity × today's 24K price per gram. Karat table and worked examples for rings, chains, tola, pennyweight and stones.",
      "karat", 7, EX + f'''
<p><strong>To calculate the value of gold, multiply its weight in grams by its purity and by today's price of pure gold per gram.</strong> For example, 10 g of 18K gold contains 7.5 g of pure gold (10 × 0.75). At the example price of {money(g())} per gram of pure gold, that is worth {money(melt(10, 18))}. This figure is the melt value: what the gold itself is worth before any buyer's deduction or any jeweller's making charge. For today's price of pure gold per gram, see the <a href="/gold-price/24k/">24K gold price today</a>.</p>

<h2>The formula</h2>
<p class="callout"><strong>Gold value = weight (g) × purity × price of 24K gold per gram</strong><br>Purity = karat ÷ 24, or the hallmark number ÷ 1,000.</p>
<p>Our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page lists every standard unit and purity used here. If your scale or your jeweller uses tola, tael, baht or another local unit, <a href="/guides/gold-weight-units-around-the-world/">gold weight units around the world</a> gives each one in grams.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _cv_steps)}</ol>

<h2>Value per gram by karat</h2>
<p>The table uses the example price. It shows the value of one gram at each karat and of three common weights. For today's figures, use the <a href="/tools/gold-value-calculator/">gold value calculator</a>, which does the same sum with the live price.</p>
{tbl(["Karat", "Hallmark", "Purity", "Per gram (example)", "5 g (example)", "10 g (example)", "20 g (example)"], _cv_rows, "Example gold value by karat and weight")}

<h2>Worked examples</h2>
<ul>
<li><strong>A 22K bangle of 25 g:</strong> 25 × 0.9167 = 22.92 g of pure gold. At the example price, {money(melt(25, 22))}.</li>
<li><strong>A 14K chain of 12 g:</strong> 12 × 0.585 = 7.02 g of pure gold. At the example price, {money(melt(12, 14))}.</li>
<li><strong>A 9K ring of 4 g:</strong> 4 × 0.375 = 1.5 g of pure gold. At the example price, {money(melt(4, 9))}.</li>
<li><strong>A 1 tola 24K bar:</strong> 11.6638 g × 0.999. At the example price, {money(melt(TOLA, 24) * 0.999)}.</li>
</ul>

<h2>How to weigh gold accurately at home</h2>
<ul>
<li>Use a jewellery scale or a kitchen scale that reads to 0.1 g. Zero it before each reading.</li>
<li>Weigh in grams. If your scale shows ounces, check whether it means avoirdupois ounces (28.35 g) or troy ounces (31.1035 g): gold is priced in troy ounces. Our <a href="/guides/troy-ounce-vs-ounce/">troy ounce guide</a> explains the difference.</li>
<li>For tola, divide grams by 11.6638. The <a href="/tools/gold-unit-converter/">unit converter</a> handles tola, tael, pennyweight and kilograms.</li>
<li>Weigh a coin or bar of known weight first to check your scale.</li>
</ul>

<h2>Convert your scale reading to grams</h2>
<p>The formula needs grams. If your scale or a buyer uses another unit, multiply by the figure in this table. The troy ounce, pennyweight, grain and avoirdupois ounce figures are exact values published by NIST, the US standards body.</p>
{tbl(["Unit", "Grams", "Example: value of 1 unit of 18K gold"], [
    ["1 troy ounce (oz t)", "31.1034768 g", money(melt(31.1034768, 18))],
    ["1 avoirdupois ounce (oz)", "28.349523125 g", money(melt(28.349523125, 18))],
    ["1 tola", "11.6638 g", money(melt(TOLA, 18))],
    ["1 pennyweight (dwt)", "1.55517384 g", money(melt(1.55517384, 18))],
    ["1 grain (gr)", "0.06479891 g", money(melt(0.06479891, 18))],
], "Gold weight units in grams, with example values for 18K gold")}
<p>In the United States, some buyers quote prices per pennyweight. A pennyweight is a twentieth of a troy ounce, or 24 grains, according to the NIST conversion chart, so a price per pennyweight is the price per gram times 1.55517384. A 14K chain that weighs 7.5 dwt weighs 11.66 g (7.5 × 1.55517384), and holds 6.82 g of pure gold. At the example price, that is {money(melt(7.5 * 1.55517384, 14))}.</p>

<h2>Worked example: a ring with a stone</h2>
<p>A stone counts in the scale reading but not in the gold value. Suppose an 18K ring weighs 6.2 g and a jeweller estimates the stone and its setting at 0.7 g. The gold weighs 5.5 g, and 5.5 × 0.75 = 4.125 g of pure gold. At the example price, the gold is worth {money(melt(5.5, 18))}, against {money(melt(6.2, 18))} if you had used the full 6.2 g. These figures are for illustration only. A buyer will make its own estimate, so ask what weight it deducted.</p>

<h2>Finding the karat if there is no hallmark</h2>
<p>Look closely with a magnifier for a stamp on the clasp, inside a ring band or on a bar's face. Our guide to <a href="/guides/gold-hallmarks-explained/">gold hallmarks</a> shows what each number means. If there is none, a jeweller can test the piece with an electronic tester or an XRF machine, usually in a few minutes. Home tests such as the magnet test can rule out some fakes but cannot tell you the karat. Our guide on <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> explains what each test shows.</p>

<h2>Why buyers offer less than your figure</h2>
<p>The number you calculate is the value of the gold at the market price. A buyer must test, refine and resell the gold, so offers are lower. A jeweller selling new jewellery adds making charges and often tax, so retail prices are higher. Use your figure as the reference point: divide any offer by it to see what share of melt value you are being offered. Our guide to <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">getting the best price for gold jewellery</a> shows how to compare buyers, and our guide to the <a href="/guides/scrap-gold-explained/">scrap gold price</a> explains what refiners deduct.</p>
<p>Valuing a relative's gold? Read <a href="/guides/how-to-value-inherited-gold/">how to value inherited gold</a> and <a href="/guides/how-to-divide-family-gold/">how to divide family gold fairly</a>.</p>''',
      faqs=[("How do I calculate the value of my gold?", "Multiply the weight in grams by the purity (karat divided by 24) and by today's price of 24K gold per gram. The result is the melt value of the gold."),
            ("How much is 1 gram of 18K gold worth?", f"One gram of 18K gold contains 0.75 g of pure gold, so it is worth 75% of the 24K price per gram. At our example price, that is {money(g(18))}."),
            ("How do I convert the price per ounce to price per gram?", "Divide the price per troy ounce by 31.1035. Gold is priced in troy ounces, which are heavier than ordinary ounces."),
            ("Why is my gold worth less than the calculation when I sell?", "Buyers pay below melt value to cover testing, refining and their margin. The calculation gives the ceiling for a scrap offer."),
            ("How do I calculate the value of 1 tola of 22K gold?", f"One tola is 11.6638 g, and 22K gold is 91.67% pure, so a tola of 22K holds 10.69 g of pure gold. Multiply 10.69 by today's 24K price per gram. At our example price, that is {money(melt(TOLA, 22))}."),
            ("How do I calculate gold value per pennyweight?", "Multiply the weight in pennyweight by 1.55517384 to get grams, then use the normal formula. One pennyweight is a twentieth of a troy ounce, according to NIST.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity Converter"), ("/gold-price/18k/", "18K gold price today")],
      keyfigs=[("Formula", "g × purity × price"), ("1 troy ounce", "31.1035 g"), ("1 tola", "11.6638 g")],
      howto=_cv_steps, date="2026-12-07", updated="2027-01-02", cat="howto",
      sources=[("NIST Office of Weights and Measures: Conversion Factors for Precious Metal Sales (troy ounce, pennyweight, grain; 24K is 99.9% gold, 18K is 75%)", "https://www.nist.gov/document/precious-metals-conversion-information-march2015pdf"),
               ("NIST Handbook 44 (2027), Appendix C: General Tables of Units of Measurement (avoirdupois ounce, grain)", "https://www.nist.gov/document/2027-hb-44-appendix-c"),
               ("UK Hallmarking Act 1973, Schedule 2: standards of fineness (375, 585, 750, 916, 990, 999)", "https://www.legislation.gov.uk/ukpga/1973/43/schedules")])
