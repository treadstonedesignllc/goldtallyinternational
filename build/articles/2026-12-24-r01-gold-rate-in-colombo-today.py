# Colombo gold rate page (A44, 24 Dec 2026 UTC, expansion-plan A44 queue item 17). Every figure below was read in this run (24 Dec 2026 UTC) from the sources listed at the end.

# Shop board rates per 8 g sovereign (pawn) in December 2026, Sujani Jewellers daily rate page (indicative rates, last updated 19 Dec 2026).
_cb_board = [("5 December 2026", 324000, 352000), ("12 December 2026", 318000, 347000), ("18 December 2026", 318504, 347000), ("19 December 2026", 318304, 346000)]
_cb_22, _cb_24 = 318304, 346000
_cb_ratio = _cb_22 / _cb_24 * 100
_cb_board_rows = [[d, f"Rs {a:,}", f"Rs {b:,}", f"Rs {a / 8:,.0f}", f"{a / b * 100:.1f}%"] for d, a, b in _cb_board]

# World value per gram, MeltValue Sri Lanka page, 24 Dec 2026 12:15 am Sri Lanka time.
_cb_w24, _cb_w22 = 38652, 35432
_cb_ws24, _cb_ws22 = _cb_w24 * 8, _cb_w22 * 8
_cb_p24 = (_cb_24 / _cb_ws24 - 1) * 100
_cb_p22 = (_cb_22 / _cb_ws22 - 1) * 100

# SDB bank maximum pawning advance per 8 g sovereign, with effect from 11 Dec 2026.
_cb_sdb22, _cb_sdb24 = 218000, 238000
_cb_cmp_rows = [["Shop board rate (19 Dec 2026)", f"Rs {_cb_22:,}", f"Rs {_cb_24:,}", "Price a Colombo jeweller quotes before making charges"],
                ["World value (24 Dec 2026, 12:15 am)", f"Rs {_cb_ws22:,}", f"Rs {_cb_ws24:,}", "Spot gold in rupees, no tax or margin"],
                ["Bank pawning advance (SDB, from 11 Dec 2026)", f"Rs {_cb_sdb22:,}", f"Rs {_cb_sdb24:,}", "Most the bank lends on one sovereign for 12 months"],
                ["Advance as a share of the shop rate", f"{_cb_sdb22 / _cb_22 * 100:.1f}%", f"{_cb_sdb24 / _cb_24 * 100:.1f}%", "Our calculation"],
                ["Advance as a share of the world value", f"{_cb_sdb22 / _cb_ws22 * 100:.1f}%", f"{_cb_sdb24 / _cb_ws24 * 100:.1f}%", "Our calculation"]]

# Rates reported in the Sri Lankan press during 2026, per sovereign: (date, 22K, 24K, who gave the figure, publication).
_cb_hist = [("29 January 2026", "Rs 397,000 (peak, late January)", "Rs 420,000 (peak)", "Sri Lanka Gem and Jewellery Association", "Daily Mirror, 31 Jan"),
            ("17 March 2026", "Rs 375,300", "Rs 408,000", "Sri Lanka Gem and Jewellery Association", "Daily Mirror, 25 Mar"),
            ("24 March 2026", "Rs 340,400", "Rs 370,000", "Sri Lanka Gem and Jewellery Association", "Daily Mirror, 25 Mar"),
            ("15 June 2026", "Rs 360,600", "Rs 392,000 (13 June)", "Traders, Colombo Sea Street", "Daily Mirror, 15 Jun"),
            ("26 June 2026", "Rs 348,700", "Rs 379,000", "All Ceylon Jewellery Merchants Association", "Hiru News, 26 Jun"),
            ("9 July 2026", "Rs 344,100", "Rs 374,000", "All Ceylon Jewellers' Association", "Hiru News, 9 Jul"),
            ("19 December 2026", f"Rs {_cb_22:,}", f"Rs {_cb_24:,}", "Shop board (Sujani Jewellers)", "Rate page, 19 Dec")]

guide("gold-rate-in-colombo-today", "Gold Rate in Colombo Today: Sea Street Sovereign Rate", "Gold rate in Colombo",
      "Gold rate in Colombo today per sovereign (8 g) and gram: December 2026 Sea Street board rates, the gap to world gold, pawning advances and the assay office.",
      "bill", 8, live("LKR", "Colombo") + featured("gold-rate-in-colombo-today") + f'''
<p><strong>Colombo prices gold by the sovereign, or pawn, of 8 g, and the day's 22 carat and 24 carat rates come from the jewellers of Sea Street in Pettah. On 19 December 2026 Colombo shop boards showed Rs {_cb_22:,} for a 22 carat sovereign (Rs {_cb_22 / 8:,.0f} a gram) and Rs {_cb_24:,} for 24 carat, before making charges.</strong> The live card above follows world gold in rupees, which sits about 12% below the shop rate for the reasons set out below. Ask any shop which day's rate it is using, because the board moves every morning.</p>

<h2>The Colombo sovereign rate in December 2026</h2>
<p>Jewellers publish their own board rate each day. Sujani Jewellers' rate page, an indicative daily rate that it says is set by the market and derived from the world price in rupees, gave these figures, and V Jewellers' page showed the same 19 December rate per gram (Rs 39,787.5 for 22 carat, Rs 43,250 for 24 carat):</p>
{tbl(["Date", "22 carat per sovereign", "24 carat per sovereign", "22 carat per gram", "22K as a share of 24K"], _cb_board_rows, "Colombo shop board gold rates in December 2026")}
<p class="sm">Per gram and share columns are our calculation. A sovereign is 8 g, so the per gram figure is the sovereign rate divided by 8.</p>
<p>Two things stand out. First, the 22 carat board rate ran between 91.6% and 92.0% of the 24 carat rate through December ({_cb_ratio:.1f}% on 19 December), so it tracks the 91.7% gold content of 916 gold but often sits a little above it. Second, not every rate list agrees: IdeaBeam, a listings site that does not name its source, showed Rs 311,550 for a 22 carat sovereign and Rs 339,800 for 24 carat on 22 December, about 2% below the shop boards. When two Colombo quotes differ by a few thousand rupees, check whose list each one uses before you compare shops.</p>

<h2>How 2026 moved the Sea Street rate</h2>
<p>Colombo's trade bodies give the rate to the press when it moves sharply, and the daily reports name the body behind each figure:</p>
{tbl(["Date", "22 carat", "24 carat", "Figure from", "Reported by"], _cb_hist, "Colombo gold rates per sovereign reported during 2026")}
<p>The 24 carat sovereign peaked at Rs 420,000 on 29 January, up from Rs 368,425 at the start of the month, according to Sellakumar Kandasamy, head of the jewellery segment of the Sri Lanka Gem and Jewellery Association (Daily Mirror, 31 January 2026). By 19 December it was about Rs 74,000 lower. The rate fell Rs 38,000 in one week in March, which Kandasamy linked to weak stock markets and forced selling to meet margin calls (Daily Mirror, 25 March 2026). Four bodies speak for the trade in these reports: the Sri Lanka Gem and Jewellery Association, the All Ceylon Jewellers' Association (named as the All Ceylon Jewellery Merchants Association in one Hiru report), the All-Island Gem and Jewellery Association, and the Ceylon Gem and Jewellery Traders Association, whose chairman Rizwan Nayeem led the call for a duty cut (Sunday Times, 19 October 2025).</p>

<h2>Why Colombo shop rates sit above world gold</h2>
<p>MeltValue's Sri Lanka page put world gold at Rs {_cb_w24:,} a gram for 24 carat at 12:15 am on 24 December 2026, or Rs {_cb_ws24:,} a sovereign. The 19 December board rate of Rs {_cb_24:,} was {_cb_p24:.0f}% higher, and for 22 carat the gap was {_cb_p22:.0f}% (our calculation; the two readings are five days apart). Taxes explain most of that gap:</p>
<ul><li><strong>Import duty of 15% on gold</strong>, introduced in April 2018 to slow imports and smuggling to India; the trade has asked for 5% (Sunday Times, 19 October 2025; Daily Mirror, 31 January 2026). The chairman of the National Gem and Jewellery Authority, Dr S.P. Chaminda, said import and related levies exceed 45% and are held in place by IMF programme commitments (Daily FT, 21 January 2026).</li>
<li><strong>VAT of 18%</strong>, which Pettah traders say applies to both the gold value and the labour charge, plus the 2.5% Social Security Contribution Levy. They told the Daily Mirror (6 June 2026) that taxes made up about Rs 82,000 of the price of a sovereign, that the local industry had shrunk by nearly 75%, and that they had asked the Ministry of Finance to charge VAT on labour only.</li></ul>
<p>The duty also changed where Colombo's gold comes from. Gold imports were about US$649 million in 2017 and effectively stopped after the 2018 taxes (Daily FT, 21 January 2026). Kandasamy said the market now runs largely on bank and finance company auctions of pawned jewellery (Daily Mirror, 31 January 2026). The authority plans a domestic refinery to process imported less refined gold, possibly from South Africa, for local jewellers and the Central Bank (Sunday Times, 25 January 2026); no site or date has been announced.</p>

<h2>Sea Street: where Colombo buys gold</h2>
<p><strong>Sea Street</strong> (Colombo 11), at the edge of the Pettah bazaar, is the island's gold street. It once ran along the shore, which gave it its name, and locals call it Chettiar Street after the Chettiar traders from Tamil Nadu who arrived in the 19th century (iDiscover Pettah walk). Dozens of goldsmiths' workshops work behind and above its shops. The street has two Hindu kovils; the new Kathiresan Kovil is where the Vel procession starts in the Aadi Vel festival each August, and Sellakumar Kandasamy, whose family has run Lalitha Jewellers on the street for three generations, told the walk's authors that as many as 7,000 coconuts can be broken during the festivals.</p>
<p>The street feels price swings at once. When the 22 carat sovereign reached Rs 379,200 in October 2025, against Rs 211,500 a year earlier, Sea Street shopkeepers described days without buyers, and one said they were lucky to sell a ring a week (Sunday Times, 19 October 2025, quoting Raman Balasubramaniam of the All-Island Gem and Jewellery Association). The same report put sector employment at about 300,000 people. For buying steps, which shops must charge VAT and how to check it on the bill, see <a href="/guides/how-to-buy-gold-in-sri-lanka/">how to buy gold in Sri Lanka</a>, and for comparing quotes, <a href="/guides/gold-making-charges-explained/">gold making charges explained</a>; for the 916 standard most Colombo jewellery uses, see <a href="/guides/what-is-916-gold/">what 916 gold means</a>.</p>

<h2>Pawning gold in Colombo</h2>
<p>For many Colombo families the sovereign is first a source of credit. Pawning loans at licensed commercial banks reached Rs 1.11 trillion at the end of June 2026, up 23.6% in six months and 9.9% of all bank loans, according to Central Bank data reported by the Daily FT (29 September 2026). Central Bank Governor Nandalal Weerasinghe said a borrower can walk into a bank and take a gold loan within 15 minutes, and that the 70% loan to value cap was the right measure (EconomyNext, 23 November 2026). Banks publish the most they lend per sovereign:</p>
{tbl(["Per 8 g sovereign", "22 carat", "24 carat", "What it means"], _cb_cmp_rows, "Colombo shop rate, world value and bank pawning advance per sovereign")}
<p>Under the 70% cap, SDB's Rs {_cb_sdb22:,} advance on 22 carat implies the bank values a 22 carat sovereign at no less than Rs {_cb_sdb22 / 0.7:,.0f} (our calculation), between the world value and the shop board. Union Bank of Colombo's pawning page lists a 24 carat advance of Rs 220,000 for 12 months at 14.5%, Rs 238,000 at 15%, and a 1 to 6 month gold loan of Rs 205,000 at 16% to 18%; the page does not state the unit. Advances change with the gold price, so check the bank's page on the day. The 70% rule itself is explained on our <a href="/gold-price/lkr/">gold price in Sri Lanka</a> page.</p>

<h2>Hallmarks and the Colombo assay office</h2>
<p>Hallmarking in Sri Lanka is voluntary. The National Gem and Jewellery Authority Act of 1993 lets the authority stamp a hallmark on locally made jewellery at the manufacturer's request (section 14(1)(k)), and requires every jewellery business to register its premises with the authority (section 17). The only assay office listed by the Hallmarking Convention is the Sri Lankan Assay Office at No. 260 Lake Drive Mawatha, Colombo 05 (profile updated 2025). In 2012 the authority said clients could get gold test services only in Colombo and planned laboratories in Galle, Kandy and Jaffna (Daily FT, 17 December 2012). If a Colombo shop says a piece is hallmarked, ask for the 916 mark and check our guide on <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a>.</p>
<p>Flying in with jewellery bought abroad? Sri Lanka sets no gram limit but refuses gold biscuits: see <a href="/guides/bringing-gold-to-sri-lanka/">how much gold you can bring to Sri Lanka</a>. For the sovereign as a unit and the Central Bank's daily price, see <a href="/guides/sovereign-gold-weight/">how much a sovereign weighs</a>.</p>''',
      faqs=[("What is the gold rate in Colombo today?", f"Colombo jewellers quote per sovereign of 8 g. On 19 December 2026 shop boards showed Rs {_cb_22:,} for 22 carat and Rs {_cb_24:,} for 24 carat, before making charges. The live card on this page follows world gold in rupees, which was about 12% lower."),
            ("Where is the gold market in Colombo?", "Sea Street in Pettah, Colombo 11, has the city's main group of jewellers and goldsmiths' workshops. Its traders give the daily sovereign rate that the press reports."),
            ("How much can I get for pawning one sovereign in Colombo?", f"It depends on the bank and the day. SDB bank's maximum advance from 11 December 2026 was Rs {_cb_sdb22:,} for a 22 carat sovereign and Rs {_cb_sdb24:,} for 24 carat, for 12 months. The Central Bank caps gold loans at 70% of the lender's value."),
            ("Is hallmarking compulsory in Sri Lanka?", "No. The National Gem and Jewellery Authority hallmarks jewellery at the manufacturer's request, at the Sri Lankan Assay Office, 260 Lake Drive Mawatha, Colombo 05.")],
      tools=[("/gold-price/lkr/", "Gold price in Sri Lanka"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-unit-converter/", "Unit Converter")],
      keyfigs=[("22K sovereign, 19 Dec 2026", f"Rs {_cb_22:,}"), ("Board above world gold", f"about {_cb_p22:.0f}%"), ("SDB advance, 22K", f"Rs {_cb_sdb22:,}")],
      date="2026-12-24",
      sources=[("Sujani Jewellers: Daily gold rate in Sri Lanka (last updated 19 December 2026, history from 5 December)", "https://www.sujanijewellers.com/daily-gold-rate-sri-lanka/"),
               ("V Jewellers: Today gold rate in Sri Lanka (19 December 2026)", "https://www.vjewellers.lk/gold-rate"),
               ("IdeaBeam: Gold price in Sri Lanka (22 December 2026 row)", "https://www.ideabeam.com/finance/rates/goldprice.php"),
               ("MeltValue: Gold price in Sri Lanka (world value in rupees, 24 December 2026, 12:15 am Sri Lanka time)", "https://meltvalue.com/lk/gold-price"),
               ("Daily Mirror: Gold becomes less affordable as imports remain limited (31 January 2026)", "https://www.dailymirror.lk/main_image/Gold-becomes-less-affordable-as-imports-remain-limited/346-331742"),
               ("Daily Mirror: Gold prices dip in Sri Lanka (25 March 2026)", "https://www.dailymirror.lk/front-page/Gold-prices-dip-in-Sri-Lanka/238-336294"),
               ("Daily Mirror: Gold prices surge in Sri Lanka (15 June 2026)", "https://www.dailymirror.lk/breaking-news/Gold-prices-surge-in-Sri-Lanka/108-342963"),
               ("Hiru News: Gold prices record sharp hike (26 June 2026)", "https://hirunews.lk/english/business/474236/gold-prices-record-sharp-hike"),
               ("Hiru News: Local gold prices decline further (9 July 2026)", "https://hirunews.lk/goldfmnews/476577/local-gold-prices-decline-further"),
               ("Daily Mirror: Pettah jewellers urge VAT overhaul, warn industry is on the brink of collapse (6 June 2026)", "https://www.dailymirror.lk/opinion/Pettah-jewellers-urge-VAT-overhaul-warn-industry-is-on-the-brink-of-collapse/172-342143"),
               ("The Sunday Times (Sri Lanka): Gold prices surge cripples Sri Lanka's jewellery industry (19 October 2025)", "https://www.sundaytimes.lk/251019/business-times/gold-prices-surge-cripples-sri-lankas-jewellery-industry-616030.html"),
               ("The Sunday Times (Sri Lanka): As gold reaches sky-high, traders push for tax cut to ease price (19 October 2025)", "https://www.sundaytimes.lk/251019/news/as-gold-reaches-sky-high-traders-push-for-tax-cut-to-ease-price-616597.html"),
               ("Daily FT: Sri Lanka plans gold refinery as high import taxes disrupt formal trade (21 January 2026)", "https://www.ft.lk/front-page/Sri-Lanka-plans-gold-refinery-as-high-import-taxes-disrupt-formal-trade/44-787191"),
               ("The Sunday Times (Sri Lanka): Soon a new gold refinery for economic renewal (25 January 2026)", "https://www.sundaytimes.lk/260125/business-times/soon-a-new-gold-refinery-for-economic-renewal-629006.html"),
               ("iDiscover: Pettah walk, Sea Street", "https://i-discoverasia.com/walks/pettah/locations/sea-street"),
               ("Daily FT: Gold-backed bank lending tops Rs. 200 b in 1H (29 September 2026, Central Bank data)", "https://www.ft.lk/top-story/Gold-backed-bank-lending-tops-Rs-200-b-in-1H/26-797903"),
               ("EconomyNext: Central Bank says 70-pct gold loan cap limits risks as pawning grows (23 November 2026)", "https://economynext.com/central-bank-says-70-pct-gold-loan-cap-limits-risks-as-pawning-grows-290903/"),
               ("SDB bank: Pawning, maximum advance per sovereign (with effect from 11 December 2026)", "https://sdb.lk/personal/pawning/pawning"),
               ("Union Bank of Colombo: Pawning advances", "https://www.unionb.com/interest-rates/pawning-advances/"),
               ("Hallmarking Convention: Sri Lanka country profile (Sri Lankan Assay Office, National Gem and Jewellery Authority)", "https://www.hallmarkingconvention.org/en/country-profile/sri-lanka"),
               ("National Gem and Jewellery Authority Act, 1993 (sections 14 and 17)", "https://www.srilankalaw.lk/national-gem-and-jewellery-authority-act/"),
               ("Daily FT: Laboratories for certification of gold jewellery (17 December 2012)", "https://www.ft.lk/Business/laboratories-for-certification-of-gold-jewellery/34-125746")])
