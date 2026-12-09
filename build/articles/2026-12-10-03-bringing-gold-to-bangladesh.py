_bh = 11.664
_bd_g = g(24, "BDT")
_bd_rows = []
for _n in (1, 2, 5, 10):
    _w = _n * _bh
    _bd_rows.append([f"{_n} bhori ({_w:,.2f} g)", f"Tk {_n * 5000:,}", money(_w * _bd_g, "BDT", 0)])
_bd_rows.append(["117 g, the maximum", f"Tk {117 / _bh * 5000:,.0f}", money(117 * _bd_g, "BDT", 0)])

guide("bringing-gold-to-bangladesh", "Gold allowance at Bangladesh airports: 2025 rules", "Gold allowance Bangladesh",
      "Gold allowance at Bangladesh airports: 100 g of jewellery duty free once a year, one 117 g bar at Tk 5,000 duty per bhori, silver limits and how to declare.",
      "dubai", 7, EX + live("BDT", "Bangladesh") + f'''
<p><strong>A passenger arriving in Bangladesh can bring up to 100 grams of gold jewellery duty free once a year, with no more than 12 pieces of any one type. One gold bar of up to 117 grams (10 bhori) is also allowed once a year on payment of duty of Tk 5,000 per 11.664 grams, which comes to about Tk 50,155 for the full 117 grams.</strong> These limits come from the Baggage Rules for Non Tourist Passengers, 2025.</p>
<p>The National Board of Revenue (NBR) issued the rules as SRO No. 261-Act/2025/71/Customs in June 2025, replacing the Passenger (Non Tourist) Baggage (Import) Rules, 2016. They took effect on 2 July 2025. Rules can change, so confirm the current figures with NBR or airport customs before you travel.</p>

<h2>Gold and silver allowances in Bangladesh</h2>
{tbl(["Item", "Allowance", "How often", "Duty"], [
    ["Gold ornaments", "Up to 100 g, no more than 12 pieces of one type", "Once a year", "Duty free"],
    ["Silver ornaments", "Up to 200 g, no more than 12 pieces of one type", "Once a year", "Duty free"],
    ["Gold bar or ingot", "Up to 117 g (10 bhori)", "Once a year", "Tk 5,000 per 11.664 g"],
    ["Gold above 117 g", "Not allowed as baggage", "Not applicable", "Confiscated"],
], "Gold and silver allowances for passengers arriving in Bangladesh, Baggage Rules 2025")}
<p class="sm">Sources: Hazrat Shahjalal International Airport customs page, citing SRO No. 261-Act/2025/71/Customs; The Daily Star; bdnews24.com.</p>

<h2>What changed in 2025</h2>
<p>Under the 2016 rules, passengers could bring 100 g of gold ornaments and 200 g of silver ornaments duty free, with no once a year limit. A passenger could also bring a 117 g gold bar on every trip by paying duty. According to bdnews24.com, the 2025 rules limit the bar to once a year, and The Daily Star reports that duty rose from Tk 4,000 to Tk 5,000 per bhori. The duty free benefit on ornaments is now also limited to once a year. The Observer, reporting an NBR press release, said the yearly limit applies whether the gold arrives in one trip or across several.</p>

<h2>How much duty on a gold bar?</h2>
<p>Duty is a fixed amount per bhori, not a percentage, so it does not change with the gold price. The table shows the duty for common bar sizes, next to the bar's value at our <strong>example</strong> price of {money(_bd_g, "BDT", 0)} per gram of 24K gold.</p>
{tbl(["Bar weight", "Customs duty", "Example bar value"], _bd_rows, "Customs duty on gold bars brought into Bangladesh")}
<p>One bhori, also called a vori, is 11.664 grams, so 117 grams is just over 10 bhori. Convert weights with the <a href="/tools/gold-unit-converter/">gold unit converter</a>, and compare with local prices on the <a href="/gold-price/bdt/">gold price in Bangladesh</a> page or the <a href="/guides/gold-rate-in-dhaka-today/">gold rate in Dhaka</a>.</p>

<h2>How to declare gold at Dhaka, Chattogram and Sylhet airports</h2>
<ol>
<li><strong>Fill in the baggage declaration.</strong> The Hazrat Shahjalal airport customs page says the declaration form (Schedule 1) is handed out on the aircraft or at customs. The Observer reported that declarations can also be submitted online, but must be made before you leave the customs area.</li>
<li><strong>Declare any bar.</strong> A gold bar is never duty free, so it must be declared and the duty paid at customs.</li>
<li><strong>Late filing.</strong> If you cannot file before leaving the customs hall, the airport page says the declaration must be filed at the customs house within seven days.</li>
<li><strong>Foreign currency.</strong> The same page says foreign currency above US$10,000 must be declared on the FMJ form.</li>
</ol>
<p>Reports differ on whether a passenger carrying only jewellery within the 100 g limit must fill in the form. If you are unsure, declare: it costs nothing, and the declaration proves that you used your yearly allowance correctly.</p>

<h2>What happens to undeclared or excess gold?</h2>
<p>The airport customs page says gold carried without declaration is illegal, that gold above 117 g is confiscated, and that undeclared gold leads to detention and a criminal case. The limits are per passenger and per year, so plan purchases with that in mind.</p>

<h2>What about gold coins?</h2>
<p>The official summaries we read set limits for ornaments and for bars or ingots, but do not mention coins. Ask airport customs how a coin will be treated before you buy one abroad.</p>

<h2>Is it cheaper to bring gold from the Gulf?</h2>
<p>The answer depends on the price gap with the BAJUS rate, making charges and, for bars, the duty. The <a href="/tools/dubai-vs-home-gold-price/">Dubai vs home calculator</a> works out the total cost. On the UAE side, read <a href="/guides/dubai-gold-customs-allowance/">how much gold you can take from Dubai</a>. At home, <a href="/guides/how-to-buy-gold-in-bangladesh/">how to buy gold in Bangladesh</a> explains how shops price gold, and <a href="/guides/bajus-gold-price-history/">BAJUS gold price history</a> shows past rates. This page explains the rules; it is not advice to buy, and you should confirm the current rules with NBR before you travel.</p>''',
      faqs=[("How much gold can I bring to Bangladesh duty free?", "Up to 100 grams of gold ornaments once a year, with no more than 12 pieces of any one type, under the Baggage Rules for Non Tourist Passengers, 2025."),
            ("What is the duty on a gold bar in Bangladesh?", "Tk 5,000 per 11.664 grams (one bhori). One bar of up to 117 grams is allowed once a year, so the duty on the full 117 grams is about Tk 50,155."),
            ("Can I bring a gold bar to Bangladesh more than once a year?", "No. Since the 2025 rules, the 117 gram bar allowance can be used once a year. Before that, passengers could bring a bar on each trip by paying duty."),
            ("How much silver can I bring to Bangladesh?", "Up to 200 grams of silver ornaments duty free once a year, with no more than 12 pieces of one type."),
            ("What happens if I bring more than 117 grams of gold to Bangladesh?", "The airport customs page says gold above 117 grams is confiscated, and undeclared gold can lead to detention and a criminal case.")],
      tools=[("/tools/dubai-vs-home-gold-price/", "Dubai vs Home"), ("/gold-price/bdt/", "Gold price in Bangladesh"), ("/tools/gold-unit-converter/", "Gold Unit Converter")],
      keyfigs=[("Jewellery, duty free", "100 g a year"), ("Gold bar", "117 g a year"), ("Bar duty", "Tk 5,000 per bhori")],
      date="2026-12-10",
      sources=[("Hazrat Shahjalal International Airport: Customs, baggage rules", "https://www.hsia.gov.bd/content-details/10/Customs,-HSIA"),
               ("National Board of Revenue: Baggage rules", "https://nbr.gov.bd/information-library/baggage-rules/eng"),
               ("The Daily Star: Baggage rules for gold tightened, June 2025", "https://www.thedailystar.net/business/news/baggage-rules-gold-tightened-3911786"),
               ("bdnews24.com: gold bar allowance limited to once a year", "https://bdnews24.com/business/28bb0c31cd05"),
               ("bdnews24.com: new baggage rules take effect", "https://bdnews24.com/business/9bcb9cb3ffb1"),
               ("Daily Observer: NBR on the new baggage rules", "https://observerbd.com/news/532459")])
