_wu = [
    ("Gram (g)", 1.0, "Most of the world", "Metric base unit for jewellery and retail prices"),
    ("Troy ounce (oz t)", 31.1034768, "Worldwide bullion market", "Spot price and coin weights"),
    ("Tola", 11.6638, "India, Pakistan, Nepal, the Gulf", "180 grains; 10 tola bars"),
    ("Vori or bhori", 11.664, "Bangladesh", "16 ana; BAJUS quotes per vori"),
    ("Hong Kong tael", 37.429, "Hong Kong, southern China", "Tael bars of 990 and 999.9"),
    ("Lượng or cây (Vietnamese tael)", 37.5, "Vietnam", "10 chỉ; SJC bar size"),
    ("Chỉ", 3.75, "Vietnam", "One tenth of a lượng"),
    ("Baht (weight)", 15.244, "Thailand", "Gold of 96.5% purity"),
    ("Sovereign or pawn (pawuma)", 8.0, "Sri Lanka, southern India", "Jewellery gold, usually 22K"),
    ("Mithqal", 4.25, "Arab and Islamic usage", "Used for gold, including in zakat"),
    ("Iranian mesghal (mithqal)", 4.608, "Iran", "Quoted for 18K gold"),
    ("Pennyweight (dwt)", 1.55517384, "United States jewellery trade", "1/20 of a troy ounce"),
    ("Grain (gr)", 0.06479891, "Historic coin and bullion weights", "1/480 of a troy ounce"),
]
_wu_rows = [[n, (f"{x:.8f}".rstrip("0").rstrip(".") + " g"), where, note] for n, x, where, note in _wu]
_wu_val = [[n, money(SPOT / OZT * x)] for n, x, _w, _n in _wu if n.split(" ")[0] in ("Gram", "Troy", "Tola", "Vori", "Hong", "Lượng", "Baht", "Sovereign", "Mithqal")]

guide("gold-weight-units-around-the-world", "Gold Weight Units in Grams: Tola, Tael, Baht, Mithqal", "Gold weight units",
      "Gold weight units in grams: tola 11.6638 g, vori 11.664 g, tael 37.429 g, baht 15.244 g, mithqal 4.25 g, troy ounce 31.1035 g, and where each is used.",
      "tola", 9, EX + f'''
<p><strong>Gold is weighed in grams and troy ounces almost everywhere, but many markets still price it in their own units: a tola is 11.6638 g, a Bangladeshi vori is 11.664 g, a Hong Kong tael is 37.429 g, a Vietnamese lượng is 37.5 g, a Thai baht is 15.244 g and a Sri Lankan pawn is 8 g.</strong> A troy ounce, the unit of the world price, is 31.1034768 g. To compare any two prices, convert both to the same unit and the same purity first.</p>

<h2>Gold weight units in grams</h2>
{tbl(["Unit", "In grams", "Where it is used", "Notes"], _wu_rows, "Gold weight units around the world, in grams")}
<p>Convert between any of these with the <a href="/tools/gold-unit-converter/">gold unit converter</a>. Every figure, with its source, is also on our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page.</p>

<h2>Troy ounce and gram</h2>
<p>The world gold price is quoted in US dollars per troy ounce. The troy ounce is defined as 31.1034768 g in the US National Institute of Standards and Technology's Handbook 44, and it is about 9.7% heavier than the ordinary ounce used for food. Retail prices in most countries are per gram, so the first step in any calculation is to divide the ounce price by 31.1034768. Our guide to the <a href="/guides/troy-ounce-vs-ounce/">troy ounce vs ounce</a> explains the history.</p>

<h2>Tola and vori in South Asia and the Gulf</h2>
<p>The tola is 180 grains, which works out at 11.6638 g. It is the trading unit in India, Pakistan and Nepal, and the 10 tola bar of 116.638 g is a standard bullion size in South Asia and the Gulf. In Nepal the gold dealers' federation sets one rate per tola each trading day, as our page on the <a href="/guides/gold-rate-in-kathmandu-today/">gold rate in Kathmandu</a> shows, and our guide on <a href="/guides/how-to-buy-gold-in-nepal/">how to buy gold in Nepal</a> adds the 0.5% fee and the bank payment rule. Bangladesh uses the vori or bhori of 11.664 g, divided into 16 ana, with each ana divided into 6 rati, and BAJUS announces the <a href="/gold-price/bdt/">gold price in Bangladesh</a> per vori. The two are so close that a price per tola and a price per vori differ by less than 0.01%. Read <a href="/guides/tola-to-grams/">tola to grams</a> for a full conversion table, and <a href="/guides/vori-to-gram/">vori to gram</a> for vori, ana and rati.</p>

<h2>Tael, lượng and chỉ in East Asia</h2>
<p>Gold in Hong Kong is traditionally priced per tael. One Hong Kong gold tael is 37.429 g, divided into 10 mace or 100 candareens, and jewellers and banks quote Hong Kong dollars per tael for 990 and 999.9 gold, according to BullionStar. Do not confuse it with the tael on Hong Kong's general table of Chinese units, which the Customs and Excise Department defines as 1/16 of a catty, or with the mainland liang, which was set at 50 g when China adopted the metric system. For today's figure, see the <a href="/gold-price/hkd/">gold price in Hong Kong</a> per tael, and our guide to <a href="/guides/how-to-buy-gold-in-hong-kong/">buying gold in Hong Kong</a> for the 足金 mark and what a receipt must show.</p>
<p>Vietnam quotes gold in millions of dong per lượng, also called cây. One lượng is 37.5 g and is divided into 10 chỉ of 3.75 g each. The standard SJC bar weighs one lượng, with smaller bars of 5 chỉ, 2 chỉ and 1 chỉ. Travellers must declare gold jewellery of 300 g (8 lượng) or more, and may not carry gold bars in or out of Vietnam: see <a href="/guides/bringing-gold-to-vietnam/">bringing gold to Vietnam</a>.</p>

<h2>Baht weight in Thailand</h2>
<p>Thailand prices gold per baht weight, not per gram. One baht weight is 15.244 g of gold at 96.5% purity, which the Thai market calls 23 karat, and it divides into 4 saleung. The Gold Traders Association, founded in 1983, publishes the daily baht prices for 96.5% and 99.99% gold; see the <a href="/gold-price/thb/">gold price in Thailand</a> per baht. Because the purity is part of the unit, a Thai baht price already reflects 96.5% gold, not pure gold. For how VAT applies to bars and ornaments bought in baht weight, see <a href="/guides/how-to-buy-gold-in-thailand/">how to buy gold in Thailand</a>.</p>

<h2>Sovereign, pawn and mithqal</h2>
<ul>
<li><strong>Sovereign or pawn.</strong> In Sri Lanka a sovereign, commonly called a pawuma, means 8 g of gold, and the gold usually traded and pawned is 22 carat, according to The Sunday Times (Sri Lanka). The name comes from the British sovereign coin, which weighs 7.988 g; our page on <a href="/guides/sovereign-gold-weight/">sovereign gold weight</a> compares the coin with the 8 g unit. The <a href="/gold-price/lkr/">gold price in Sri Lanka</a> page shows today's rate per pawn, and <a href="/guides/how-to-buy-gold-in-sri-lanka/">buying gold in Sri Lanka</a> explains how a jeweller's bill is built on it.</li>
<li><strong>Mithqal.</strong> The mithqal used for gold in Arab and Islamic usage is 4.25 g. It is the basis of the gold dinar and appears in zakat calculations, where 20 mithqal is commonly converted to 85 g. Read <a href="/guides/zakat-on-gold-explained/">zakat on gold explained</a> for how schools differ, and <a href="/guides/how-to-pay-zakat-on-gold-step-by-step/">how to pay zakat on gold step by step</a> for the working.</li>
<li><strong>Iranian mesghal.</strong> Iran's gold market uses a different mithqal, the mesghal of about 4.608 g, and quotes it for 18 karat gold, according to the Tehran price site Alanchand.</li>
</ul>

<h2>Pennyweight and grain</h2>
<p>American jewellers and scrap buyers often weigh gold in pennyweight (dwt). One pennyweight is 1/20 of a troy ounce, or 1.55517384 g, and 24 grains. A buyer who quotes per pennyweight is quoting for about one and a half grams, so convert before comparing with a per gram offer. Our guide to <a href="/guides/how-to-sell-gold-in-the-usa/">selling gold in the USA</a> shows how buyers quote.</p>

<h2>What one unit of pure gold is worth</h2>
<p>A price per unit is the price per gram times the grams in the unit. The table uses our <strong>example</strong> price of {money(g())} per gram of pure gold. Where the local unit is normally quoted for a lower purity, such as the Thai baht or the Sri Lankan sovereign, multiply again by that purity.</p>
{tbl(["Unit of pure gold", "Value (example)"], _wu_val, "Example value of one unit of pure gold")}
<p>For live prices per gram, tola and ounce in 36 currencies, see the <a href="/gold-price/">live gold price</a>. To compare karats as well as units, use the <a href="/tools/karat-purity-converter/">karat and purity converter</a> or read our <a href="/guides/gold-karats-explained/">gold karat chart</a>. For buying by the tael and chi in Vietnam, see <a href="/guides/how-to-buy-gold-in-vietnam/">how to buy gold in Vietnam</a>.</p>''',
      faqs=[("How many grams is 1 tola of gold?", "1 tola is 11.6638 grams, which is 180 grains."),
            ("How many grams is 1 vori (bhori) of gold?", "1 vori or bhori is 11.664 grams, divided into 16 ana. It is the unit BAJUS uses for gold prices in Bangladesh."),
            ("How many grams is 1 tael of gold?", "A Hong Kong gold tael is 37.429 grams. A Vietnamese lượng, also called a tael, is 37.5 grams."),
            ("How many grams is 1 baht of gold in Thailand?", "One baht weight is 15.244 grams of 96.5% gold."),
            ("How many grams is a pawn of gold?", "In Sri Lanka a sovereign or pawn means 8 grams of gold, usually 22 carat."),
            ("How many grams is a mithqal of gold?", "The mithqal used for gold is 4.25 grams. In Iran the mesghal used in the gold market is about 4.608 grams."),
            ("How many grams is a pennyweight of gold?", "One pennyweight (dwt) is 1.55517384 grams, which is 1/20 of a troy ounce or 24 grains.")],
      tools=[("/tools/gold-unit-converter/", "Unit Converter"), ("/gold-price/", "Live gold price"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[("1 troy ounce", "31.1035 g"), ("1 tola", "11.6638 g"), ("1 Hong Kong tael", "37.429 g")],
      sources=[('NIST Handbook 44 (2026), Appendix C: General Tables of Units of Measurement', 'https://www.nist.gov/document/2026-nist-handbook-44-appendix-c'), ('BullionStar: Hong Kong gold market (tael, mace, candareen)', 'https://bullionstar.com/gold-university/hong-kong-gold-market'), ('Hong Kong Customs and Excise Department: weights and measures (Chinese units table)', 'https://customs.gov.hk/en/service-enforcement-information/consumer-protection/weights-measures/index.html'), ('BullionStar: Vietnam gold market (lượng and chỉ)', 'https://www.bullionstar.com/gold-university/vietnam-gold-market'), ('LBMA and Metals Focus: Spotlight on Vietnam', None), ('BullionStar: Thailand gold market', 'https://www.bullionstar.com/gold-university/thailand-gold-market'), ('Sri Lankan sovereign: The Sunday Times (Sri Lanka), 14 September 2025', None), ('Iranian mesghal: Alanchand', None), ('Islamweb fatwa 86363: Gold and silver values then and now (gold dinar 4.25 g; 20 dinars = 85 g)', 'https://www.islamweb.net/en/fatwa/86363/Gold-and-silver-values-then-and-now'), ('Hishamuddin Mohd Kassim, Malaysian Journal of Syariah and Law 12(1), 2024: Revisiting the gold and silver nisab for zakat (dinar about 4.25 g)', 'https://mjsl.usim.edu.my/index.php/jurnalmjsl/article/download/569/339')],
      date="2026-12-09", updated="2026-12-14")
