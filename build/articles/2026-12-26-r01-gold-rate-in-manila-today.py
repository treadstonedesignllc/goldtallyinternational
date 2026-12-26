# Manila gold rate page (A44, 26 Dec 2026 UTC, expansion-plan A44 queue item 20). Every figure below was read in this run (26 Dec 2026 UTC) from the sources listed at the end.

# MeltValue Philippines page, "December 25, 2026 at 2:51 AM PHT": metal value per gram in pesos at spot, "before shop charges".
_mn_w = [("24 carat", "99.9%", 7484.27), ("22 carat", "91.6%", 6860.83), ("21 carat", "87.5%", 6548.74), ("18 carat", "75.0%", 5613.21), ("14 carat", "58.5%", 4378.30)]
_mn_w24, _mn_w18 = 7484.27, 5613.21
_mn_vat = 0.12
_mn_rows = [[k, p, f"PHP {v:,.2f}", f"PHP {v * (1 + _mn_vat):,.2f}"] for k, p, v in _mn_w]

# Four rate sites read on 26 Dec 2026 UTC, 24 carat per gram: (site, stamp shown, figure, how the site says it is worked out).
_mn_sites = [("MeltValue", "25 Dec 2026, 2:51 AM PHT", 7484.27, "Spot value \"before shop charges\""),
             ("TaxCalculator.com.ph", "25 Dec 2026, 5:46 PM (Manila)", 7511.71, "US$3,636.99 an ounce at the BSP reference rate of PHP 64.24 (23 Dec bulletin), \"before any jeweller or pawnshop margin\""),
             ("Policybazaar", "\"as on 26 December 2026\", no time", 7545.00, "Source given as Rapid API; same figure as the day before, and its 10 day table ends on 20 December"),
             ("MarketsHost", "26 Dec 2026, 1:30 PM PST", 7989.57, "Spot of PHP 7,495 plus 3% it calls import duty and 3.5% it calls retail premium")]
_mn_site_rows = [[s, d, f"PHP {v:,.2f}", f"{(v / _mn_w24 - 1) * 100:+.1f}%", h] for s, d, v, h in _mn_sites]
_mn_mh_gap = (7989.57 / _mn_w24 - 1) * 100

# Example: a 10 g 18 carat chain at the 25 Dec world value, with the 8% to 12% Binondo making charge MarketsHost reports.
_mn_chain_g = 10
_mn_chain = _mn_chain_g * _mn_w18
_mn_mk_lo, _mn_mk_hi = 0.08, 0.12

# Inquirer, 14 April 2013: reference prices on 27 March 2013 and a Southern Metro Manila "We Buy Gold" shop offer.
_mn_13 = [("18 carat", 1582.82, 1550), ("14 carat", 1231.81, 1100)]
_mn_13_rows = [[k, f"PHP {r:,.2f}", f"PHP {o:,.0f}", f"{o / r * 100:.1f}%"] for k, r, o in _mn_13]

guide("gold-rate-in-manila-today", "Gold Rate in Manila Today: Per Gram in Pesos, 24K to 14K", "Gold rate in Manila",
      "Gold rate in Manila today per gram in pesos: why rate sites differ by 7%, Ongpin and Binondo jewellers, Japan gold marks, selling gold and the BSP gold desk.",
      "bill", 8, live("PHP", "Manila") + featured("gold-rate-in-manila-today") + f'''
<p><strong>Manila has no jewellers' association that posts a daily gold rate. Shops price gold per gram for its karat, starting from the world price in pesos. On 25 December 2026 that world value was PHP {_mn_w24:,.2f} a gram for 24 carat and PHP {_mn_w18:,.2f} for 18 carat, before VAT, the making charge and the shop's margin.</strong> The live card above follows the world value. Rate sites that call themselves the Philippine or Manila gold rate showed 24 carat anywhere from PHP 7,484 to PHP 7,990 a gram on 25 and 26 December, so check which figure a seller is quoting before you compare.</p>

<h2>What a gram is worth in Manila, 25 December 2026</h2>
{tbl(["Karat", "Gold content", "World value per gram", "With 12% VAT"], _mn_rows, "Gold value per gram in Philippine pesos, 25 December 2026, 2:51 AM PHT")}
<p class="sm">World value from MeltValue (25 December 2026, 2:51 AM PHT), the metal value at spot before shop charges. The VAT column is our calculation at the standard 12% rate and is shown only for comparison: a jeweller's price also carries the making charge and margin, and a pawnshop or buyer pays below the world value.</p>

<h2>Why the "Manila gold rate" differs from site to site</h2>
<p>Search for the gold rate in Manila and you will see several figures for the same morning. We read four of them on 26 December 2026:</p>
{tbl(["Site", "Time it shows", "24 carat per gram", "Against MeltValue", "How it is worked out"], _mn_site_rows, "24 carat gold per gram in pesos on four Philippine rate sites, 25 and 26 December 2026")}
<p>The first three are close: they convert the world price at a dollar rate and differ mainly by the hour they were taken and the rate used. Policybazaar's figure had not changed from the day before. MarketsHost is {_mn_mh_gap:.1f}% higher because it adds charges of its own on top of spot, so it is an estimate of a shop price, not the gold value. None of the four is a Manila shop survey; MarketsHost itself says the rate is "essentially the same nationwide" and that city differences come from making charges. Use the world value to work out what the gold in a piece is worth, and compare each shop's price per gram with it.</p>

<h2>Ongpin and Binondo: Manila's gold street</h2>
<p>Binondo, Manila's Chinatown, is where the city's traditional gold trade is concentrated. A February 2026 buying guide from BitPinas calls Binondo's Ongpin Street "the epicenter of the traditional gold trade in the Philippines", with shops selling mostly 18, 21 and 24 carat jewellery and Chinese gold, priced on the current spot price plus a markup for craftsmanship. A Manila Bulletin column (22 May 2023) describes a "Gold Center" that has long been "a fixture on Ongpin-Plaza Sta. Cruz" and the 22 carat jewellery sold in Chinatown. A Manila blogger who visited the Ongpin Jewelry Center in early 2026 wrote that most stores there show their rates on screens "similar to airport flight boards" (Mommy Levy, 16 February 2026).</p>
<p>How much a Binondo jeweller adds for the work is not published by any association. One rate site, MarketsHost, puts making charges in Manila's Binondo and Ongpin shops at "typically 8 to 12%", against 10% to 15% in provincial cities, without naming its source (26 December 2026). Treat that as a starting point for comparing quotes, not a rule, and ask every shop for the price per gram and the making charge separately.</p>
{EX}
<p>A {_mn_chain_g} g 18 carat chain holds PHP {_mn_chain:,.0f} of gold at the 25 December world value. With a making charge of 8% to 12% on top, a price of PHP {_mn_chain * (1 + _mn_mk_lo):,.0f} to PHP {_mn_chain * (1 + _mn_mk_hi):,.0f} before VAT covers the gold and the work. A quote well above that is mostly margin; a quote below the gold value itself is a reason to test the piece before you pay.</p>

<h2>Mall jewellers and the Bulacan workshops behind them</h2>
<p>Outside Binondo, gold jewellery is sold in mall shops across Metro Manila. The Guild of Philippine Jewellers, whose members were 65 mall based jewellery shop owners in Metro Manila, told the Philippine Daily Inquirer in August 2020 that its members had started selling more 14 carat instead of 18 carat jewellery, and that they compete with smugglers and underground vendors who undercut their prices (Inquirer, 31 August 2020). A 14 carat piece holds 58.5% gold against 75% for 18 carat, so on 25 December a gram of 14 carat held PHP {_mn_w[4][2]:,.2f} of gold and a gram of 18 carat PHP {_mn_w18:,.2f}: compare price per gram only between pieces of the same karat.</p>
<p>Much of what Manila shops sell is made just north of the city, in Meycauayan, Bulacan. The Provincial Government of Bulacan calls Meycauayan "the center of fine jewelry production in the Philippines" and says almost all Bulacan jewellery makers sell in the local market, with Metro Manila and the neighbouring provinces as their market; its industry page counts about 2,000 registered and unregistered makers, from older survey data. The Meycauayan Jewelry Industry Association, formed in 1985, took six exhibitors to the Hong Kong International Jewellery Show in March 2025 (Philippine Consulate General in Hong Kong, 9 March 2025). In June 2023 the Department of Science and Technology in Bulacan warned that the industry was "approaching its sunset" without government help (Philippine News Agency, 7 June 2023). One Meycauayan maker that keeps a showroom in Quezon City told the Daily Tribune (November 2022) that it is commissioned mostly for 14 and 18 carat wedding and engagement rings.</p>

<h2>Japan gold, Italian gold and Chinese gold</h2>
<p>Manila shops often name jewellery after where it was made. The names describe style, not a purity standard:</p>
<ul><li><strong>Japan gold</strong> carries the Japanese stamp, K followed by the karat, so K18 means 750, the same gold content as 18K (MeltValue, 21 December 2026).</li>
<li><strong>Italian gold</strong> must carry a fineness number under Italian law, usually 750, and a maker's mark with a star, a number and a two letter province code such as AR for Arezzo or VI for Vicenza (MeltValue, 21 December 2026).</li>
<li><strong>Chinese gold</strong> is a style name too: Oro China, a jeweller with more than 50 branches, listed an "18K Chinese gold" necklace on 26 December 2026.</li></ul>
<p>Whatever the name, ask which karat the piece is, check the stamp, and pay per gram for that karat. Under Section 118(d) of the Customs Modernization and Tariff Act, gold goods whose mark does not show their real fineness may not be brought into the Philippines at all, and Article 187 of the Revised Penal Code punishes knowingly selling falsely marked gold; <a href="/guides/how-to-buy-gold-in-the-philippines/">how to buy gold in the Philippines</a> covers both rules and 12% VAT. For the Gulf karat many families bring home, see <a href="/guides/21k-gold-explained/">21K gold explained</a>.</p>

<h2>Selling gold in Manila</h2>
<p>In Manila you can sell to a pawnshop, a jeweller or a gold buying shop. Whoever buys will pay less than the world value of the gold content, because it must test, melt and refine the piece. Old reporting shows how wide the gap can be between karats. When the Philippine Daily Inquirer compared offers in March 2013, a neighbourhood "We Buy Gold" shop in southern Metro Manila offered these prices against the reference prices of that day:</p>
{tbl(["Karat", "Reference price per gram, 27 March 2013", "Shop offer per gram", "Offer as share of reference"], _mn_13_rows, "Gold buying offers in southern Metro Manila, March 2013 (Philippine Daily Inquirer)")}
<p>The same report followed a foreign buyer holding gold buying days in a five star hotel in Makati, who tested pieces with a touchstone and nitric acid and shipped what it bought to the United Kingdom (Inquirer, 14 April 2013). The gold price in pesos has more than tripled since, but the lesson holds: ask each buyer for its offer per gram, work out what share of the world value that is, and compare at least two. One Metro Manila gold buyer with branches at Starmall EDSA-Shaw in Mandaluyong and Ali Mall in Cubao says on its site that it does not quote online because "every piece needs testing", tests for free and pays in cash, GCash or by bank transfer (Brilliant Cut Jewelry Buyer, updated 5 November 2026). If you would rather borrow than sell, the pawnshop rules, including the minimum loan of 30% of the appraised value, are on our <a href="/gold-price/php/">gold price in the Philippines</a> page.</p>

<h2>The Bangko Sentral's gold desk in Quezon City</h2>
<p>The Bangko Sentral ng Pilipinas (BSP) runs its gold operations from Quezon City. According to a June 2017 Singapore Bullion Market Association report on the Philippine gold market, the BSP's Metro Manila gold buying station is at its Security Plant Complex on East Avenue, where it buys gold from small scale miners and traders after an assay, and it sells 24 carat gold grains of at least 99.5% purity, packed in 50 g and 100 g lots, through its Department of General Services on East Avenue, Diliman. These are channels for miners, traders and jewellers. We found no BSP window that sells gold to the public, so a Manila shopper still buys from jewellers, pawnshops and bar sellers.</p>

<h2>Gold through NAIA</h2>
<p>Gold bought abroad reaches Manila through Ninoy Aquino International Airport, where the Bureau of Customs checks it. On 17 November 2022 customs boarding inspectors found 24.4 kg of gold jewellery, worth about PHP 80 million, packed in eight bundles in the lavatory of Philippine Airlines flight PR 301 from Hong Kong at Terminal 2 (The Philippine Star, 19 November 2022; Bureau of Customs). If you bring gold home yourself, <a href="/guides/bringing-gold-to-the-philippines/">how much gold you can bring to the Philippines</a> explains the PHP 10,000 limit and when to declare.</p>''',
      faqs=[("What is the gold rate in Manila today?", f"No Manila body posts a daily rate. Shops start from the world price in pesos, which on 25 December 2026 was PHP {_mn_w24:,.2f} a gram for 24 carat and PHP {_mn_w18:,.2f} for 18 carat, and add VAT, the making charge and their margin. The live card on this page shows the current figure."),
            ("Where is the gold market in Manila?", "The traditional gold trade is on and around Ongpin Street in Binondo, Manila's Chinatown, near Plaza Santa Cruz. Mall jewellers across Metro Manila sell mostly 14 and 18 carat jewellery, much of it made in Meycauayan, Bulacan."),
            ("Why do gold rate sites show different prices for the Philippines?", "Most convert the world price at a dollar rate and differ by the time and rate used. Some add their own estimate of duty and shop premium: on 26 December 2026 one site was 6.8% above the world value for that reason."),
            ("What is Japan gold?", "Jewellery made in Japan, stamped with K and the karat. K18 means 750, the same gold content as 18K. Ask for the karat and pay per gram for that karat.")],
      tools=[("/gold-price/php/", "Gold price in the Philippines"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-value-calculator/", "Gold Value Calculator")],
      keyfigs=[("24K world value, 25 Dec 2026", f"PHP {_mn_w24:,.0f}/g"), ("Spread between rate sites", "6.8%"), ("Binondo making charge (one site)", "8% to 12%")],
      date="2026-12-26",
      sources=[("MeltValue: Gold price per gram in the Philippines (25 December 2026, 2:51 AM PHT)", "https://meltvalue.com/ph/gold-price"),
               ("MeltValue: 18K gold price per gram in the Philippines (21 December 2026; Japan and Italian gold marks)", "https://meltvalue.com/ph/18k-gold-price"),
               ("TaxCalculator.com.ph: Gold price in the Philippines today (25 December 2026, 5:46 PM)", "https://taxcalculator.com.ph/gold-price"),
               ("Policybazaar: Today's gold rate in the Philippines (26 December 2026)", "https://www.policybazaar.com/gold-rate/philippines/"),
               ("MarketsHost: Philippines gold price (26 December 2026; formula and making charges by city)", "https://www.marketshost.com/gold-price/ph/"),
               ("BitPinas: The ultimate guide on where to buy gold in the Philippines (1 February 2026)", "https://bitpinas.com/learn-how-to-guides/buy-gold-philippines/"),
               ("Manila Bulletin: Gold rush, Jullie Y. Daza (22 May 2023)", "https://mb.com.ph/2023/5/22/gold-rush-1"),
               ("Mommy Levy: Gold price in the Philippines today, Ongpin Jewelry Center insights (16 February 2026)", "https://mommylevy.com/2026/02/gold-price-in-the-philippines-today-ongpin-jewelry-center-insights.html"),
               ("Philippine Daily Inquirer: Jewelry losing luster in PH as luxury commodity (31 August 2020)", "https://newsinfo.inquirer.net/1329073/jewelry-losing-luster-in-ph-as-luxury-commodity"),
               ("Provincial Government of Bulacan: Major industries, jewelry", "https://bulacan.gov.ph/major-industries/"),
               ("Philippine Consulate General in Hong Kong: Traditional Filipino craftsmanship sparkles at the Hong Kong International Jewellery Show 2025 (9 March 2025)", "https://hongkongpcg.dfa.gov.ph/site-administrator/embassy-news/1608-traditional-filipino-craftsmanship-sparkles-at-the-hong-kong-international-jewellery-show-2025"),
               ("Philippine News Agency: DOST helps Bulacan's jewelry industry to shine anew (7 June 2023)", "https://alpha.pna.gov.ph/articles/1203058"),
               ("Daily Tribune: Upholding traditional jewelry making techniques (November 2022)", "https://tribune.net.ph/2022/11/10/upholding-traditional-jewelry-making-techniques"),
               ("Oro China Jewelry: home page and year end catalogue (26 December 2026)", "https://orochinajewelry.com/"),
               ("Philippine Daily Inquirer: In gold they trust, cold cash for scrap jewelry (14 April 2013)", "https://newsinfo.inquirer.net/390547/in-gold-they-trust-cold-cash-for-scrap-jewelry"),
               ("Brilliant Cut Jewelry Buyer: Where to sell gold for cash in Metro Manila (updated 5 November 2026, buyer's own page)", "https://brilliantcutjewelrybuyer.com/where-to-sell-gold/"),
               ("Singapore Bullion Market Association: Philippines gold market (June 2017)", "https://sbma.org.sg/news/philippines-gold-market/"),
               ("The Philippine Star: 24.4 kilos of gold jewelry stashed in plane lavatory (19 November 2022)", "https://www.philstar.com/nation/2022/11/19/2224800/244-kilos-gold-jewelry-stashed-plane-lavatory"),
               ("Bureau of Customs: BOC-NAIA seizes gold jewelry in aircraft PR 301", "https://customs.gov.ph/?p=24479")])
