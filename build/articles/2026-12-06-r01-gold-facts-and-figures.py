_units = [
    ["Troy ounce (oz t)", "31.1034768 g", "Worldwide bullion and spot prices"],
    ["Gram (g)", "1 g", "Jewellery and retail prices in most countries"],
    ["Kilogram (kg)", "1,000 g = 32.1507 oz t", "Large bars"],
    ["Tola", "11.6638 g", "India, Pakistan, Nepal, the Gulf"],
    ["Vori or bhori", "11.664 g = 16 ana", "Bangladesh"],
    ["Ana", "0.729 g = 6 rati", "Bangladesh"],
    ["Rati", "0.1215 g", "Bangladesh and South Asia"],
    ["Masha", "0.97198 g = 8 ratti", "South Asia, traditional"],
    ["Tael (Hong Kong gold tael)", "37.429 g", "Hong Kong and southern China"],
    ["Baht weight", "15.244 g bullion, 15.16 g jewellery", "Thailand"],
    ["Pennyweight (dwt)", "1.55517384 g", "United States jewellery trade"],
    ["Grain", "0.06479891 g", "Historic coin and bullion weights"],
    ["Avoirdupois ounce", "28.349523 g", "Not used for gold; 9.7% lighter than a troy ounce"],
]
_k = [[f"{k}K", m, f"{p * 100:.2f}%".replace(".00%", "%"), money(SPOT / OZT * p) + " per g"] for k, m, p in
      [(24, "999", 0.999), (23, "958", 0.958), (22, "916", 0.9167), (21, "875", 0.875), (20, "833", 0.833), (18, "750", 0.75), (14, "585", 0.585), (10, "417", 0.417), (9, "375", 0.375)]]
_coins = [["Britannia (UK)", "31.104 g", "999.9", "31.104 g"], ["Sovereign (UK)", "7.988 g", "916.7", "7.322 g"], ["Maple Leaf (Canada)", "31.110 g", "999.9", "31.104 g"],
          ["Krugerrand (South Africa)", "33.930 g", "916.7", "31.104 g"], ["American Eagle (US)", "33.931 g", "916.7", "31.104 g"], ["Philharmonic (Austria)", "31.103 g", "999.9", "31.103 g"]]

guide("gold-facts-and-figures", "Gold facts and figures: units, karats, weights and formulas", "Gold facts and figures",
      "Every key gold number in one place: troy ounce, tola, vori and tael in grams, karat purity and hallmarks, coin weights, bar standards, zakat nisab and the price formulas.",
      "karat", 8, EX + f'''
<p><strong>The numbers behind every gold price, in one reference.</strong> A troy ounce is 31.1034768 grams, a tola is 11.6638 grams, a Bangladeshi vori is 11.664 grams, and 22 karat gold is 91.67% pure. This page collects the units, purities, standards and formulas used to price gold anywhere in the world, with sources, so you can check any figure you are given.</p>

<h2>Gold weight units in grams</h2>
{tbl(["Unit", "In grams", "Where it is used"], _units, "Gold weight units")}
<p>Convert between any of these with the <a href="/tools/gold-unit-converter/">gold unit converter</a>. Our guides to <a href="/guides/tola-to-grams/">tola to grams</a> and the <a href="/guides/troy-ounce-vs-ounce/">troy ounce</a> explain the history, and <a href="/guides/gold-weight-units-around-the-world/">gold weight units around the world</a> shows where each unit is used.</p>

<h2>Karat, hallmark and purity</h2>
{tbl(["Karat", "Hallmark", "Pure gold", "Gold value (example price)"], _k, "Karat purity and hallmarks")}
<p>Karat counts gold in parts of 24. Hallmarks state the same purity in parts per thousand. See <a href="/guides/what-is-916-gold/">what 916 gold means</a>, <a href="/guides/21k-gold-explained/">21K gold explained</a> and the <a href="/tools/karat-purity-converter/">karat and purity converter</a>.</p>

<h2>Price formulas</h2>
<ul>
<li><strong>Price per gram of pure gold</strong> = spot price per troy ounce ÷ 31.1034768.</li>
<li><strong>Price per gram of a karat</strong> = price per gram of pure gold × purity (for 22K, × 0.9167).</li>
<li><strong>Price per tola</strong> = price per gram × 11.6638. <strong>Per vori</strong> = price per gram × 11.664.</li>
<li><strong>Melt value of an item</strong> = weight in grams × purity × price per gram of pure gold.</li>
<li><strong>Jewellery bill</strong> = gold value + making charge + tax. Making charges are not paid back when you sell.</li>
<li><strong>Premium over spot</strong> = (price ÷ spot value of the pure gold content − 1) × 100.</li>
</ul>
<p>The <a href="/tools/gold-value-calculator/">gold value calculator</a> and <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> apply these with today's price.</p>

<h2>Bullion standards</h2>
<ul>
<li><strong>LBMA Good Delivery gold bar:</strong> 350 to 430 fine troy ounces (about 12.4 kg), minimum fineness 995, made by a refiner on the LBMA Good Delivery list.</li>
<li><strong>Retail investment bars:</strong> usually 999.9 fine, from 1 g to 1 kg, and the 10 tola bar (116.638 g) in South Asia and the Gulf.</li>
</ul>
{tbl(["Coin", "Total weight", "Fineness", "Pure gold"], _coins, "Gold content of major bullion coins")}
<p>More in <a href="/guides/how-to-buy-gold-coins/">how to buy gold coins</a> and <a href="/guides/how-to-buy-gold-bars/">how to buy gold bars</a>.</p>

<h2>Physical properties</h2>
{tbl(["Property", "Value"], [["Chemical symbol", "Au"], ["Atomic number", "79"], ["Density", "19.32 g/cm³"], ["Melting point", "1,064 °C"], ["Tungsten density, for comparison", "19.25 g/cm³"]], "Physical properties of gold")}
<p>Tungsten's density is so close to gold's that it is used in fakes. See <a href="/guides/how-to-spot-fake-gold-bars/">how to spot fake gold bars</a>.</p>

<h2>Zakat on gold</h2>
<p>Two gold nisab figures are in common use, both from the classical 20 mithqal: 85 grams of pure gold (about 7.29 tola), used for example by the Zakat Foundation of America, and 87.48 grams (7.5 tola), used by Islamic Relief Worldwide and the National Zakat Foundation in the UK. Zakat due is 2.5% of the value of qualifying gold held for a full lunar year. Schools of thought differ on jewellery in regular use, so confirm with a scholar you trust. The <a href="/tools/zakat-on-gold-calculator/">zakat calculator</a> does the working, and our guide <a href="/guides/zakat-on-gold-explained/">zakat on gold explained</a> covers the rules.</p>''',
      faqs=[("How many grams are in a troy ounce of gold?", "31.1034768 grams. Gold is always priced per troy ounce, which is about 9.7% heavier than an ordinary ounce."),
            ("How many grams is 1 tola of gold?", "1 tola is 11.6638 grams."),
            ("How many grams is 1 vori (bhori) of gold?", "1 vori is 11.664 grams. It is divided into 16 ana, and each ana into 6 rati."),
            ("How pure is 22 karat gold?", "22K gold is 91.67% pure and is hallmarked 916."),
            ("What is the nisab for zakat on gold?", "Two figures are widely used: 85 grams of pure gold, or 87.48 grams (7.5 tola). Ask your scholar which to follow. Zakat due is 2.5% of the value of qualifying gold held for a lunar year.")],
      tools=[("/tools/gold-unit-converter/", "Unit Converter"), ("/tools/karat-purity-converter/", "Karat and Purity Converter"), ("/gold-price/", "Live gold price today")],
      keyfigs=[("1 troy ounce", "31.1035 g"), ("1 tola", "11.6638 g"), ("1 vori", "11.664 g")],
      sources=[('NIST Handbook 44 (2026), Appendix C: General Tables of Units of Measurement', 'https://www.nist.gov/document/2026-nist-handbook-44-appendix-c'), ('LBMA Good Delivery Rules: technical specifications for gold bars', 'https://www.lbma.org.uk/publications/good-delivery-rules/technical-specifications'), ('UK Hallmarking Act 1973, Schedule 2: standards of fineness', 'https://www.legislation.gov.uk/ukpga/1973/43/schedules'), ('Bureau of Indian Standards: hallmarking FAQ (IS 1417 grades)', 'https://www.bis.gov.in/hallmarking-overview/hallmarking-faqs/hallmarking-faq'), ('Coin specifications: the Royal Mint, Royal Canadian Mint, Rand Refinery, United States Mint and Austrian Mint', None), ('Bangladesh units and shop rates: Bangladesh Jewellers Association (BAJUS)', None), ('Islamic Relief Worldwide: Nisab (87.48 g gold)', 'https://islamic-relief.org/zakat/nisab/'), ('Zakat Foundation of America: How do you calculate zakat on gold (85 g gold nisab)', 'https://www.zakat.org/how-do-you-calculate-zakat-on-gold')],
      updated="2026-12-09", date="2026-12-06")
