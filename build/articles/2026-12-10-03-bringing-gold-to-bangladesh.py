_bh = 11.664
_bd_g = g(24, "BDT")
_bd_rows = []
for _n in (1, 2, 5, 10):
    _w = _n * _bh
    _bd_rows.append([f"{_n} bhori ({_w:,.2f} g)", f"Tk {_n * 5000:,}", money(_w * _bd_g, "BDT", 0)])
_bd_rows.append(["117 g, the maximum", f"Tk {117 / _bh * 5000:,.0f}", money(117 * _bd_g, "BDT", 0)])

guide("bringing-gold-to-bangladesh", "Gold Allowance in Bangladesh: 100 g Duty Free, 117 g Bar", "Gold allowance Bangladesh",
      "Bangladesh gold law for travellers: the Baggage Rules 2025 allow 100 g of jewellery duty free a year and one 117 g bar a year, taxed at Tk 5,000 per bhori.",
      "dubai", 7, EX + live("BDT", "Bangladesh") + f'''
<p><strong>A passenger arriving in Bangladesh can bring up to 100 grams of gold jewellery duty free once a year, with no more than 12 pieces of any one type. One gold bar of up to 117 grams (10 bhori) is also allowed once a year on payment of duty of Tk 5,000 per 11.664 grams, which comes to about Tk 50,154 for the full 117 grams.</strong> These limits come from the Baggage Rules for Non Tourist Passengers, 2025. The once a year limit on the bar is stated on the Hazrat Shahjalal airport customs page; the once a year limit on jewellery is as reported by Prothom Alo, the Daily Sun, The Daily Star and BSS, because the airport page's list of duty free items does not repeat it.</p>
<p>The National Board of Revenue (NBR) issued the rules on 2 June 2025, replacing the earlier baggage rules, and amended them by SRO No. 312-Law/2025/102/Customs dated 2 July 2025, according to The Financial Express and BSS. Rules can change, so confirm the current figures with NBR or airport customs before you travel.</p>
<p>The limits were still in force in late 2026: on 27 November 2026 The Daily Star reported that passengers can bring one bar a year and 100 g of jewellery a year, with duty at Tk 5,000 per bhori. It also reported that gold declared at Customs House Dhaka fell from about 43,000 kg in FY2022-23 to under 200 kg in FY2025-26 once repeat trips were stopped.</p>

<h2>Gold and silver allowances in Bangladesh</h2>
{tbl(["Item", "Allowance", "How often", "Duty"], [
    ["Gold ornaments", "Up to 100 g, no more than 12 pieces of one type", "Once a year (as reported)", "Duty free"],
    ["Silver ornaments", "Up to 200 g, no more than 12 pieces of one type", "Once a year (as reported)", "Duty free"],
    ["Gold bar or ingot", "Up to 117 g (10 bhori)", "Once a year", "Tk 5,000 per 11.664 g"],
    ["Gold above 117 g", "Not allowed as baggage", "Not applicable", "Confiscated"],
], "Gold and silver allowances for passengers arriving in Bangladesh, Baggage Rules 2025")}
<p class="sm">Sources: Hazrat Shahjalal International Airport customs page, The Financial Express; BSS; Prothom Alo; The Daily Star; Daily Sun; bdnews24.com. "As reported": the yearly limit on ornaments comes from these news reports of the 2025 rules, not from the airport page. Confirm with airport customs if you plan two trips in a year.</p>

<h2>What changed in 2025</h2>
<p>Under the previous rules, passengers could bring 100 g of gold ornaments and 200 g of silver ornaments duty free, with no once a year limit. A passenger could also bring a 117 g gold bar on every trip by paying duty (the 117 g cap and Tk 4,000 duty date from the 2023 budget; before that the limit was 234 g at Tk 2,000, Prothom Alo reported). According to bdnews24.com, the 2025 rules limit the bar to once a year, and The Daily Star reports that duty rose from Tk 4,000 to Tk 5,000 per bhori. The duty free benefit on ornaments is now also limited to once a year. BSS, reporting the NBR, said the yearly limit applies whether the gold arrives in one trip or across several.</p>

<h2>How much duty on a gold bar?</h2>
<p>Duty is a fixed amount per bhori, not a percentage, so it does not change with the gold price. The table shows the duty for common bar sizes, next to the bar's value at our <strong>example</strong> price of {money(_bd_g, "BDT", 0)} per gram of 24K gold.</p>
{tbl(["Bar weight", "Customs duty", "Example bar value"], _bd_rows, "Customs duty on gold bars brought into Bangladesh")}
<p>One bhori, also called a vori, is 11.664 grams, so 117 grams is just over 10 bhori. Convert weights with the <a href="/tools/gold-unit-converter/">gold unit converter</a>, and compare with local prices on the <a href="/gold-price/bdt/">gold price in Bangladesh</a> page or the <a href="/guides/gold-rate-in-dhaka-today/">gold rate in Dhaka</a>.</p>

<h2>How to declare gold at Dhaka, Chattogram and Sylhet airports</h2>
<ol>
<li><strong>Fill in the baggage declaration.</strong> The Hazrat Shahjalal airport customs page says the declaration form (Schedule 1) is handed out on the aircraft or at customs. The Financial Express reported that the July 2025 amendment allows declarations to be submitted online, but must be made before you leave the customs area.</li>
<li><strong>Declare any bar.</strong> A gold bar is never duty free, so it must be declared and the duty paid at customs.</li>
<li><strong>Late filing.</strong> The sources give two deadlines. The Hazrat Shahjalal airport customs page, which cites SRO 261 of 2 June 2025, says in its section on unaccompanied baggage that if the declaration cannot be made before leaving the customs hall, it must be made at the customs house next to the airport within seven days of arrival (checked 18 December 2026). The Daily Star reported on 4 June 2025 that the new baggage rules extend the declaration deadline from seven to 30 days. Until the airport page shows 30 days, declaring within seven days is the safe course.</li>
<li><strong>Foreign currency.</strong> The same page says foreign currency above US$10,000 must be declared on the FMJ form.</li>
</ol>
<p>Reports differ on whether a passenger carrying only jewellery within the 100 g limit must fill in the form. If you are unsure, declare: it costs nothing, and the declaration proves that you used your yearly allowance correctly. For the red and green channels and the receipts to keep, see <a href="/guides/how-to-declare-gold-at-customs/">how to declare gold at customs</a>.</p>

<h2>What happens to undeclared or excess gold?</h2>
<p>The airport customs page says gold carried without declaration is illegal, that gold above 117 g is confiscated, and that undeclared gold leads to detention and a criminal case. The limits are per passenger and per year, so plan purchases with that in mind. For a recent case at Sylhet, where the duty collected matched Tk 5,000 per vori, see our <a href="/guides/gold-rate-in-sylhet-today/">gold price in Sylhet</a> page.</p>

<h2>What is the tax on gold in Bangladesh?</h2>
<p><strong>At the airport, gold jewellery within the 100 g yearly allowance pays no duty, and a gold bar pays a fixed Tk 5,000 per bhori. At a jewellery shop in Bangladesh, VAT on gold is a fixed Tk 2,500 per bhori under the Finance Act, 2026, already included in the BAJUS price.</strong> The two are separate: customs duty is paid on gold brought in from abroad, VAT on gold bought in the country.</p>
{tbl(["Where", "Tax on gold", "Amount"], [
    ["Airport, jewellery", "Customs duty", "None within 100 g a year"],
    ["Airport, bar up to 117 g", "Customs duty", "Tk 5,000 per bhori, about Tk 50,154 for 117 g"],
    ["Shop in Bangladesh", "VAT", "Tk 2,500 per bhori, inside the BAJUS price"],
    ["Selling gold later", "Capital gains tax", "5% as reported for the Finance Act, 2026; keep the purchase receipt"],
], "Taxes on gold in Bangladesh for travellers and buyers")}
<p class="sm">The airport rows come from the Baggage Rules sources on this page. The VAT and capital gains rows, with their sources (The Daily Star, PwC Bangladesh and UNB), are explained in our guide on <a href="/guides/how-to-buy-gold-in-bangladesh/">how to buy gold in Bangladesh</a>. Tax rules change with each budget, so confirm with the National Board of Revenue.</p>

<h2>What about gold coins?</h2>
<p>The official summaries we read set limits for ornaments and for bars or ingots, but do not mention coins. Ask airport customs how a coin will be treated before you buy one abroad.</p>

<h2>Is it cheaper to bring gold from the Gulf?</h2>
<p>The answer depends on the price gap with the BAJUS rate, making charges and, for bars, the duty. The <a href="/tools/dubai-vs-home-gold-price/">Dubai vs home calculator</a> works out the total cost. On the UAE side, read <a href="/guides/dubai-gold-customs-allowance/">how much gold you can take from Dubai</a>; flying from Muscat, gold, gemstones and cash worth OMR 6,000 or more in total must be declared, as our guide to <a href="/guides/leaving-oman-with-gold/">leaving Oman with gold</a> explains; flying from Doha, precious metals, precious stones and cash worth QAR 50,000 or more in total must be declared (<a href="/guides/leaving-qatar-with-gold/">leaving Qatar with gold</a>). At home, <a href="/guides/how-to-buy-gold-in-bangladesh/">how to buy gold in Bangladesh</a> explains how shops price gold, and <a href="/guides/bajus-gold-price-history/">BAJUS gold price history</a> shows past rates. This page explains the rules; it is not advice to buy, and you should confirm the current rules with NBR before you travel.</p>''',
      faqs=[("What is the law on bringing gold into Bangladesh, and what is the tax?", "The Baggage Rules for Non Tourist Passengers, 2025, issued by the National Board of Revenue on 2 June 2025 and amended in July 2025, set the limits. Up to 100 grams of gold ornaments come in duty free (once a year, as national newspapers report). One gold bar of up to 117 grams is allowed once a year, and its duty is Tk 5,000 per bhori (11.664 grams), about Tk 50,154 for the full 117 grams. Gold above 117 grams is confiscated, and undeclared gold can lead to detention and a criminal case. Gold bought in Bangladesh carries a fixed VAT of Tk 2,500 per bhori instead, already included in the BAJUS price. Confirm the current rules with NBR before you travel."),
            ("How much gold can I bring to Bangladesh duty free?", "Up to 100 grams of gold ornaments, with no more than 12 pieces of any one type, under the Baggage Rules for Non Tourist Passengers, 2025. National newspapers report this as a once a year allowance; confirm with airport customs if you travel more than once a year."),
            ("What is the duty on a gold bar in Bangladesh?", "Tk 5,000 per 11.664 grams (one bhori). One bar of up to 117 grams is allowed once a year, so the duty on the full 117 grams is about Tk 50,154."),
            ("Can I bring a gold bar to Bangladesh more than once a year?", "No. Since the 2025 rules, the 117 gram bar allowance can be used once a year. Before that, passengers could bring a bar on each trip by paying duty."),
            ("How much silver can I bring to Bangladesh?", "Up to 200 grams of silver ornaments duty free once a year, with no more than 12 pieces of one type."),
            ("What happens if I bring more than 117 grams of gold to Bangladesh?", "The airport customs page says gold above 117 grams is confiscated, and undeclared gold can lead to detention and a criminal case.")],
      tools=[("/tools/dubai-vs-home-gold-price/", "Dubai vs Home"), ("/gold-price/bdt/", "Gold price in Bangladesh"), ("/tools/gold-unit-converter/", "Gold Unit Converter")],
      keyfigs=[("Jewellery, duty free", "100 g a year"), ("Gold bar", "117 g a year"), ("Bar duty", "Tk 5,000 per bhori")],
      date="2026-12-10", updated="2026-12-27",
      sources=[("Hazrat Shahjalal International Airport: Customs, baggage rules", "https://www.hsia.gov.bd/content-details/10/Customs,-HSIA"),
               ("National Board of Revenue: Baggage rules", "https://nbr.gov.bd/information-library/baggage-rules/eng"),
               ("The Daily Star: Baggage rules for gold tightened, June 2025", "https://www.thedailystar.net/business/news/baggage-rules-gold-tightened-3911786"),
               ("The Daily Star: Gold imports through Dhaka customs plunge over 99% in 3 years, 27 November 2026", "https://www.thedailystar.net/business/economy/news/gold-imports-thru-dhaka-customs-plunge-over-99-3-years-4334166"),
               ("bdnews24.com: gold bar allowance limited to once a year", "https://bdnews24.com/business/28bb0c31cd05"),
               ("bdnews24.com: new baggage rules take effect", "https://bdnews24.com/business/9bcb9cb3ffb1"),
               ("Prothom Alo: duty on gold bars rises to Tk 5,000 per bhori", "https://en.prothomalo.com/business/5sad4wqjdi"),
               ("Prothom Alo: 100 g jewellery, 12 pieces, once a year", "https://en.prothomalo.com/business/local/vt85dphhsy"),
               ("The Financial Express: NBR amends baggage rules, SRO 312-Law/2025/102/Customs", "https://thefinancialexpress.com.bd/national/nbr-amends-baggage-rules-to-facilitate-expatriates"),
               ("BSS: yearly gold limit applies regardless of the number of trips", "https://b.bssnews.net/others/288568"),
               ("Daily Sun, 21 October 2025: amount of gold jewellery that can be brought from abroad duty free", "https://www.daily-sun.com/post/834600")],
      corrections=[("2026-12-10", "Corrected the duty on 117 g from Tk 50,155 to Tk 50,154, removed an unconfirmed SRO number, and named the July 2025 amending SRO."),
                   ("2026-12-15", "The once a year limit on jewellery is now marked as reported by national newspapers: the airport customs page states it for the bar but not in its list of duty free ornaments.")])
