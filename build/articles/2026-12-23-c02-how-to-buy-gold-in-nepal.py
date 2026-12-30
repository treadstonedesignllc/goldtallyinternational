# A43, 23 Dec 2026 (expansion-plan A43 queue item 14). Every figure below is dated and sourced in the text.
_np_rate = 248200          # FENEGOSIDA fine (hallmark) gold, Rs per tola, 20 Dec 2026 (ShareSansar)
_np_tejabi = 247500        # FENEGOSIDA tejabi gold, Rs per tola, same day
_np_tola = 11.664
_np_make = 0.07            # example making charge: top of the 5.99% to 7% range reported by Kantipur, 2 Dec 2024
_np_fee = 0.005            # skill promotion fee, FY 2083/84

_np_g = _np_rate * 1
_np_m = round(_np_g * _np_make)
_np_sub = _np_g + _np_m
_np_f = round(_np_sub * _np_fee)
_np_tot = _np_sub + _np_f
_np_old_f = round(_np_sub * 0.02)   # the 2% luxury fee of FY 2082/83 on the same bill, for comparison

_np_4 = 4 * _np_rate
_np_4m = round(_np_4 * _np_make)
_np_4tot = round((_np_4 + _np_4m) * (1 + _np_fee))

_np_steps = [
    ("Check the day's federation rate", "The Federation of Nepal Gold and Silver Dealers' Association (FENEGOSIDA) sets a rate per tola each trading day for fine (hallmark) gold and tejabi gold. National newspapers report it every morning."),
    ("Choose jewellery, not a bar", "Shops sell gold to the public as jewellery. Bars come from commercial banks and go only to registered bullion traders."),
    ("Ask for the weight and the making charge as separate lines", "The bill should show the weight in tola or grams, the rate used, the making charge and the 0.5% skill promotion fee."),
    ("Pay from your own bank account for Rs 1 million or more", "Since a November 2025 Inland Revenue Department directive, a sale of Rs 1 million or more must be paid from the buyer's or a family member's bank account."),
    ("Keep the bill in your real name", "Dealers may not bill an anonymous or fictitious buyer. Keep the bill for resale, exchange and any purity dispute."),
]

guide("how-to-buy-gold-in-nepal", "How to Buy Gold in Nepal: Tola Rate, 0.5% Fee, Rs 1M Rule", "How to buy gold in Nepal",
      "How to buy gold in Nepal: the FENEGOSIDA tola rate, why shops sell only jewellery, the 0.5% fee that replaced the 2% luxury fee, and the Rs 1M bank rule.",
      "bill", 8, live("NPR", "Nepal") + f'''
<p><strong>In Nepal you buy gold as jewellery from a jeweller, priced by the tola (11.664 g) at the day's rate set by the Federation of Nepal Gold and Silver Dealers' Association (FENEGOSIDA), plus a making charge and, since fiscal year 2083/84 (from mid-July 2026), a 0.5% skill promotion fee in place of the old 2% luxury fee.</strong> Shops do not sell gold bars to the public: bars come from commercial banks and go only to registered bullion traders. For any purchase of Rs 1 million or more, the Inland Revenue Department requires payment from your own or a family member's bank account, never in cash.</p>
<p>On 20 December 2026 the federation's rate was Rs {_np_rate:,} per tola for fine (hallmark) gold and Rs {_np_tejabi:,} for tejabi gold, as reported by ShareSansar. That is about Rs {_np_rate / _np_tola:,.0f} a gram. Today's rate is on the <a href="/gold-price/npr/">gold price in Nepal</a> page. This guide covers what you pay on top of the rate and the rules on how you pay.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _np_steps)}</ol>

<h2>Why you cannot buy a gold bar in a Nepali shop</h2>
<p>Gold enters Nepal through commercial banks, which Nepal Rastra Bank allows to import a set amount each day. According to the Kathmandu Post (9 October 2025), only PAN registered bullion traders can buy from the banks, one kilogram at a time, and retailers may sell only jewellery, not bars. FENEGOSIDA's president, Arjun Rasaili, put it plainly: "People are allowed to buy gold jewellery but not bar gold."</p>
<p>So the choice in Nepal is between pieces of jewellery, not between bars, bullion coins such as the <a href="/guides/how-to-buy-krugerrands/">Krugerrand</a> and jewellery as in most countries. A plain chain, bangle or ring has the lowest making charge for its weight. Supply can also run short: in November 2026 Onlinekhabar reported (20 November 2026) that commercial banks had stopped supplying gold and the Nepal Bankers' Association said only about 5.5 kg remained, with a 100 kg shipment expected. Republica reported demand of around 40 kg a day in the same month.</p>

<h2>Fine gold and tejabi gold</h2>
<p>The federation quotes two rates. Fine gold is also called hallmark gold. Tejabi gold is quoted a little lower: Rs 700 a tola less on 20 December 2026. The federation's rate notices do not state a purity for tejabi gold, so ask the jeweller which rate the bill uses and what purity the piece is. When Nepal's Department of Commerce drafted jewellery standards in 2016, FENEGOSIDA described 24 carat gold as 99.9% pure and 22 carat as 91.6% (ShareSansar, 16 February 2016).</p>

<h2>What you pay on top of the rate</h2>
{tbl(["Charge", "Rate", "Since", "Source"], [
    ["Gold", "FENEGOSIDA rate per tola, by weight", "Set each trading day", "Federation rate, reported daily"],
    ["Making charge (jyala)", "Set by the shop; 5.99% to 7% of the gold value was typical before December 2024", "Not regulated", "Kantipur, 2 December 2024"],
    ["Skill promotion fee", "0.5% on sales of gold, silver and their jewellery to final consumers", "Fiscal year 2083/84 (from mid-July 2026)", "Finance Bill 2083, reported by Onlinekhabar 30 May 2026"],
    ["Luxury fee", "Removed (was 2% on all gold jewellery sales in 2082/83)", "Removed from 2083/84", "Finance Bill 2083; Republica 31 May 2026"],
    ["VAT", "Gold and silver are exempt goods", "VAT Act 2052, Schedule 1", "Inland Revenue Department"],
], "Charges on a gold jewellery purchase in Nepal")}
<ul>
<li><strong>The luxury fee came and went.</strong> Before July 2025, a 2% luxury fee applied only to gold jewellery purchases above Rs 1 million. The budget for 2025/26 extended it to all sales from 17 July 2025 (Kathmandu Post, 30 May and 12 June 2025), and the government said in September 2025 it would be charged only on the sale to the consumer (Kantipur, 1 September 2025). The Finance Bill for 2083/84, presented on 29 May 2026, removed it and added the 0.5% skill promotion fee, now charged on silver and silver jewellery as well (Onlinekhabar, 30 May 2026). The Nepal Law Commission lists the Finance Act, 2083 with the date 19 Shrawan 2083.</li>
<li><strong>VAT.</strong> Section 5(3) of the VAT Act, 2052 says no tax is charged on goods in Schedule 1, and the Inland Revenue Department's own taxpayer booklet lists gold and silver among those exempt goods. A budget summary by the accounting firm NBSM and Associates says the 2083/84 Finance Act also put the labour charge for gold and silver ornaments on the exempt list, and Onlinekhabar reported that unpaid VAT on making and repairing jewellery for 2082/83 and earlier is waived. Diamond and gemstone jewellery is treated differently: Kantipur reported 13% VAT on it from the 2025/26 budget (1 June 2025).</li>
<li><strong>Customs duty is already in the rate.</strong> Banks pay customs duty when they import gold, and the federation's rate includes it. The budget for 2083/84 raised the duty from 10% to 20%, and the rate rose Rs 20,500 a tola on 31 May 2026 (Republica). The <a href="/gold-price/npr/">Nepal price page</a> tracks how duty changes have moved the rate.</li>
</ul>

<h2>Worked example: a one tola chain</h2>
<p>These are <strong>example</strong> figures: the federation's fine gold rate of 20 December 2026 and a making charge of 7%, the top of the range Kantipur reported. Your shop's making charge and the day's rate will differ.</p>
{tbl(["Line on the bill", "Amount"], [
    ["Gold: 1 tola (11.664 g) at Rs " + f"{_np_rate:,}", f"Rs {_np_g:,}"],
    ["Making charge, 7% (example)", f"Rs {_np_m:,}"],
    ["Subtotal", f"Rs {_np_sub:,}"],
    ["Skill promotion fee, 0.5%", f"Rs {_np_f:,}"],
    ["Total", f"Rs {_np_tot:,}"],
], "Worked example: price of a one tola gold chain in Nepal, December 2026 rate")}
<p>The total is {(_np_tot / _np_g - 1) * 100:.1f}% above the federation's rate. Under the 2% luxury fee of 2082/83 the same bill would have carried Rs {_np_old_f:,} in fee instead of Rs {_np_f:,}. For comparison, the Kathmandu Post (9 October 2025) priced a simple one tola chain at about Rs 269,400 including tax and labour on a day the rate was Rs 239,200, about {(269400 / 239200 - 1) * 100:.1f}% above the rate. The fee base used here is the gold plus making charge; ask the jeweller how the fee is worked out on your bill. Our guide to <a href="/guides/gold-making-charges-explained/">gold making charges</a> shows how to compare quotes.</p>

<h2>Paying for gold: the Rs 1 million rule</h2>
<p>Gold dealers in Nepal are reporting entities under the anti money laundering law. A directive of the Inland Revenue Department in November 2025 set these rules, as reported by New Business Age (14 November 2025), NEPSE Trading (8 December 2025) and Republica:</p>
<ul>
<li>A sale of Rs 1 million or more must be paid from the bank or financial institution account of the buyer or a member of the buyer's family.</li>
<li>Dealers must take payments only into the business's own bank account, not personal, employee or family accounts. Serious breaches can be fined up to Rs 10 million.</li>
<li>Dealers record the buyer's identity and report transactions above Rs 1 million in a day to the Financial Information Unit of Nepal Rastra Bank within 15 days.</li>
<li>Bills may not be issued in fictitious or anonymous names, with fines of Rs 100,000 to Rs 10 million.</li>
</ul>
<p>The department's guideline on targeted financial sanctions for these dealers (11 November 2025) also requires them to screen every customer before a transaction. In practice: four tola of plain jewellery at the 20 December rate is Rs {_np_4:,} of gold alone and about Rs {_np_4tot:,} with a 7% making charge and the fee, over the Rs 1 million line, so pay by bank transfer, cheque, QR or mobile banking from your own or a family account, and expect to show identity.</p>

<h2>Where people buy, and hallmarks</h2>
<p>In Kathmandu, New Road is the best known gold street: the Kathmandu Post (24 November 2021) and Setopati (26 November 2024) both describe buyers crowding its jewellery shops when prices moved. Prices in every shop start from the same federation rate, so what differs between shops is the making charge, the purity of the piece and the bill. Our page on the <a href="/guides/gold-rate-in-kathmandu-today/">gold rate in Kathmandu</a> sets the December 2026 federation rates against the world price and compares making charges of 7% and 15% on the same piece.</p>
<p>Nepal has no working national hallmarking scheme. The Nepal Standard Council approved hallmarking by the Nepal Bureau of Standards and Metrology in November 2014, voluntary at first (ShareSansar, 11 November 2014), but it was not put in place. New Business Age reported on 27 January 2026 that no concrete policy had been implemented and that the Indian BIS standard is applied in practice. A piece hallmarked in India carries the BIS logo, a grade such as 22K916 and a six character HUID that can be checked in the BIS CARE app; <a href="/guides/check-bis-hallmark-huid/">how to check a BIS hallmark and HUID</a> shows the steps, and the guide is also <a href="/hi/guides/check-bis-hallmark-huid/" hreflang="hi">in Hindi</a>. Ask for the purity in writing on the bill, and read <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> before buying from a seller you do not know.</p>

<h2>Common mistakes</h2>
<ul>
<li><strong>Reading the rate as the price.</strong> The federation's rate is for the gold only. The shop adds its making charge and the 0.5% fee.</li>
<li><strong>Still expecting the 2% luxury fee.</strong> It was removed from fiscal year 2083/84. A bill dated after mid-July 2026 should show the 0.5% skill promotion fee instead.</li>
<li><strong>Paying cash for a large purchase.</strong> From Rs 1 million the payment must come from your or your family's bank account.</li>
<li><strong>Confusing tola and 10 grams.</strong> A tola is 11.664 g, so the price per 10 g is the tola rate divided by 1.1664. Use the <a href="/guides/tola-to-grams/">tola to grams</a> table.</li>
<li><strong>Buying gold abroad to avoid the duty without checking the allowance.</strong> Returning Nepalis may bring 25 g of jewellery duty free (50 g for a woman); see <a href="/guides/bringing-gold-to-nepal/">how much gold you can bring to Nepal</a>.</li>
</ul>
<p>This guide explains how buying gold works in Nepal. It is not tax, legal or investment advice and does not recommend any product or shop. Fees and duties change with each budget, so confirm them with the Inland Revenue Department before a large purchase.</p>''',
      faqs=[("Can I buy a gold bar or biscuit in Nepal?", "Not from a shop. Gold is imported by commercial banks, which sell it only to PAN registered bullion traders, and retailers may sell only jewellery, according to the Kathmandu Post (9 October 2025)."),
            ("Is there a luxury tax on gold in Nepal?", "Not since fiscal year 2083/84 (from mid-July 2026). The Finance Bill 2083 removed the 2% luxury fee on gold and added a 0.5% skill promotion fee on sales of gold, silver and their jewellery to final consumers."),
            ("Is there VAT on gold in Nepal?", "Gold and silver are VAT exempt goods under Schedule 1 of the VAT Act, 2052. Diamond and gemstone jewellery carries 13% VAT."),
            ("Can I pay cash for gold in Nepal?", "Only below Rs 1 million. Since a November 2025 Inland Revenue Department directive, a sale of Rs 1 million or more must be paid from the buyer's or a family member's bank account.")],
      tools=[("/gold-price/npr/", "Gold price in Nepal"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-unit-converter/", "Gold Unit Converter")],
      keyfigs=[("Unit", "Tola (11.664 g)"), ("Fee", "0.5% skill promotion"), ("Bank payment from", "Rs 1 million")],
      howto=_np_steps, date="2026-12-23", cat="howto",
      sources=[("Inland Revenue Department, Nepal: Value Added Tax Act, 2052 (amended to Finance Act 2082), section 5(3) and Schedule 1", "https://ird.gov.np/public/pdf/74269693.pdf"),
               ("Inland Revenue Department, Nepal: taxpayer guidance booklet (VAT exempt goods include gold and silver)", "https://www.ird.gov.np/public/pdf/1109123461.pdf"),
               ("Inland Revenue Department, Nepal: Guideline on Targeted Financial Sanctions for Reporting Entities (DPMS), 11 November 2025", "https://ird.gov.np/public/pdf/1396613502.pdf"),
               ("Inland Revenue Department, Nepal: Guidelines related to monitoring of DPMS 2025 (posted 27 Chaitra 2082)", "https://ird.gov.np/content/13477/guidelines-related-to-monitoring-of-dpms-2025/"),
               ("Nepal Law Commission: Finance Act, 2083 (dated 19 Shrawan 2083)", "https://lawcommission.gov.np/content/13588/economic-ann--2083/"),
               ("Onlinekhabar: what changed in tax (Finance Bill 2083: luxury fee on gold removed, 0.5% skill promotion fee added), 30 May 2026", "https://www.onlinekhabar.com/2026/05/1942970/has-karma-changed"),
               ("NBSM and Associates: Nepal Budget Highlights 2083/84 (luxury and sector fees table)", "https://nbsm.com.np/uploads/large/1783587724623203.pdf"),
               ("Republica: gold price jumps Rs 20,500 per tola as government doubles customs rate to 20%, 31 May 2026", "https://myrepublica.nagariknetwork.com/index.php/news/gold-price-jumps-by-rs-20500-per-tola-as-govt-doubles-customs-rate-to-20-pc-41-57.html"),
               ("ShareSansar: gold price falls by a thousand per tola, silver rises, 20 December 2026", "https://www.sharesansar.com/newsdetail/gold-price-falls-by-thousand-in-tola-silver-rises-2026-12-20"),
               ("The Kathmandu Post: Gold fever grips Nepal as economy stalls and fears mount, 9 October 2025", "https://kathmandupost.com/money/2025/10/09/gold-fever-grips-nepal-as-economy-stalls-and-fears-mount"),
               ("The Kathmandu Post: Budget 2025-26 raises duties on luxury goods (2% luxury tax on all gold jewellery sales), 30 May 2025", "https://kathmandupost.com/money/2025/05/30/budget-2025-26-introduces-sweeping-tax-incentives-for-tech-exports-startups-and-green-hydrogen-firms-while-raising-duties-on-alcohol-tobacco-and-luxury-goods"),
               ("The Kathmandu Post: Nepal's gold jewellery demand sustains despite record prices, 12 June 2025", "https://kathmandupost.com/money/2025/06/12/nepal-s-gold-jewellery-demand-sustains-despite-record-prices"),
               ("Kantipur: the luxury charge on gold now only from the consumer, 1 September 2025", "https://ekantipur.com/business/2025/09/01/en/the-luxury-charge-in-gold-is-now-only-from-the-consumer-52-00.html"),
               ("Kantipur: 2% luxury tax on gold and 13% VAT on diamonds, 1 June 2025", "https://ekantipur.com/business/2025/06/01/en/2-per-cent-luxury-tax-on-gold-and-13-per-cent-vat-on-diamonds-will-further-increase-prices-42-22.html"),
               ("Kantipur: as gold customs fell, businessmen increased labour charges (5.99% to 7%), 2 December 2024", "https://ekantipur.com/business/2024/12/02/en/as-the-gold-customs-fell-the-businessmen-increased-the-wages-and-labor-charges-34-42.html"),
               ("New Business Age: Government tightens regulation on traders dealing in precious metals and stones, 14 November 2025", "https://newbusinessage.com/news/46187/government-tightens-regulation-on-traders-dealing-in-precious-metals-and-stones"),
               ("NEPSE Trading: IR Department directs gold and silver traders not to use personal bank accounts, 8 December 2025", "https://nepsetrading.com/news/ir-department-directs-gold-silver-traders-not-to-use-personal-bank-accounts-for-business-transactions-penalty-up-to-rs-10-million-for-violation"),
               ("Republica: government tightens rules on selling gold and gems to hidden identities", "https://myrepublica.nagariknetwork.com/news/govt-tightens-rules-on-selling-gold-gems-to-hidden-identities-44-28.html"),
               ("Onlinekhabar: gold prices plunge but Nepal's market faces a shortage, 20 November 2026", "https://english.onlinekhabar.com/gold-prices-plunge-but-nepal-has-none.html"),
               ("Republica: demand for gold jumps tenfold as prices retreat from record high, November 2026", "https://myrepublica.nagariknetwork.com/news/gold-demand-soars-to-40-kg-a-day-as-price-drops-rs-81700-per-tola-from-hist-21-92.html"),
               ("ShareSansar (Republica): hallmark certification for gold and silver introduced, 11 November 2014", "https://www.sharesansar.com/newsdetail/hallmark-certification-for-gold-silver-introduced"),
               ("ShareSansar (Kantipur): guidelines and quality standards for gold jewellery prepared, 16 February 2016", "https://www.sharesansar.com/newsdetail/guidelines-quality-standards-prepared"),
               ("New Business Age: Skyrocketing gold prices in Nepal highlight need for hallmarking, 27 January 2026", "https://newbusinessage.com/story/47173"),
               ("The Kathmandu Post: Gold sales soar on pent-up purchases for weddings (New Road), 24 November 2021", "https://kathmandupost.com/money/2021/11/24/gold-sales-soar-on-pent-up-purchases-for-weddings"),
               ("Setopati: Consumers flock to New Road shops as gold price plummets, 26 November 2024", "https://en.setopati.com/market/economy/164005")])
