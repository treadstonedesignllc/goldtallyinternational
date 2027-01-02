# Gold Tally International: content plan

The daily writer takes the first five unchecked topics, publishes them, and ticks them here in the same commit.
Order: the priority queue below, kept by A20 by search demand and fit with existing tools. Each guide must link to at least one tool and two other guides.

## Head-term rule (CEO decision 22, A31 2026-12-12)
Each /gold-price/<currency>/ page owns "gold price today", "gold rate today" and "gold price for today" for its country. Never add a plan line or a guide whose main query is "gold price today in <country>", "gold rate today in <country>" or "gold price per gram <country>": put those facts in the country page (A32 bodies). City lines target the city only. Country buying, selling and tax guides keep a labelled example table and link the country page. Details: ops/data/keywords.md, "Head-term rule".

## Pillar pages (A31, 2026-12-08: write these before anything else)
A pillar covers a whole topic cluster and links to every guide in it (see the cluster list in ops/data/seo-roadmap.md). The hub and every guide in the cluster link up to the pillar automatically once it is published (build/content_guides.py TOPICS).
- [x] gold-karats-explained | "gold karat chart" | 24K to 9K: purity %, fineness marks (999, 916, 875, 750, 585, 417, 375), where each is sold, colour and durability, value per gram of each relative to 24K in one table; link every karat guide and /gold-price/<karat>/ page | tools: Karat and Purity, karat price pages
- [x] gold-weight-units-around-the-world | "gold weight units" | tola, tael, baht, pawn, bhori, mithqal, chi | tools: Unit Converter (units pillar: link every unit guide and the facts page)
- [x] what-moves-the-gold-price | "what affects the price of gold" | US dollar, real interest rates and Fed decisions, central bank buying, ETF flows, inflation, crises, local duty and currency; each driver explained with a sourced past example, no predictions; link the spot price guide, the Gold Market Signal and the daily reports | tools: Gold Market Signal, Live Gold Price

## Priority queue (A20, 2026-12-12: writers take the first five unchecked topics from here)
Ordered by worldwide search demand, how well we can answer with our tools and sources, and how winnable the query is for a new site. Keyword map and owner pages: ops/data/keywords.md. Checked topics stay in their sections below.
- [x] bringing-gold-to-india-from-abroad | "how much gold can I bring to India" | baggage rules with CBIC source, duty, declaring | tools: Dubai vs Home, INR page
  Priority (A20 2026-12-09): Indian Baggage Rules, 2026 replaced value caps with weight limits (40 g jewellery for women, 20 g for men, bars and coins excluded, per Khaleej Times 9 Jul 2026); "how much gold can I bring from Dubai to India" is one of the largest gold queries from the Gulf. Cite the CBIC notification itself, not news.
- [x] dubai-gold-customs-allowance | "how much gold can I take from Dubai" | allowances for main destination countries with official sources, declaring | tools: Dubai vs Home
  Scope (A20 2026-12-09): UAE side (declaring on exit and entry with the UAE source) plus a short table per destination that links bringing-gold-to-india-from-abroad, -bangladesh, -pakistan. Do not repeat the India rules in full: India owns "Dubai to India" queries.
- [x] bringing-gold-to-bangladesh | "gold allowance Bangladesh airport" | baggage rules with official source, duty per bhori | tools: Dubai vs Home, BDT page
  Priority (A20 2026-12-09): large Gulf diaspora; use the current Baggage Rules from NBR and say which year they are.
- [x] bringing-gold-to-pakistan | "gold allowance Pakistan airport" | baggage rules with official source | tools: Dubai vs Home, PKR page
- [x] 10k-gold-worth | "is 10k gold worth anything" | 41.7%, value table, durability | tools: 10K page
  Query (A20 2026-12-09): "is 10k gold real" and "is 10k gold worth anything" are one intent; answer both in the first paragraph. Link /gold-price/10k/ for the price query, which stays there.
- [x] gold-vs-gold-plated-marks | "GP stamp on jewelry" | GP, GEP, HGE, RGP, 1/20 GF | tools: Karat and Purity
  Skipped (A31 2026-12-09, cannibalisation): /guides/gold-plated-vs-gold-filled-vs-vermeil/ is live and already names GP, GEP, HGE, RGP and 1/20 GF. The 'GP stamp' query goes there; that page (466 words) gets a marks table instead (task to A06).
- [x] zakat-on-silver | "zakat on silver" | 595 g nisab, 2.5%, worked example | tools: Zakat on Gold
  Timing (A20 2026-12-09): Ramadan 1448 starts about 8 February 2027 (confirm); publish in December so it is indexed before zakat searches peak.
- [x] zakat-deduction-from-bank-accounts-in-pakistan | "zakat nisab pakistan 2027" | official bank deduction nisab (1447 Rs 503,529, 1446 Rs 179,689), accounts deducted, 2.5% on whole balance, CZ-50, bank vs gold nisab | tools: Zakat on Gold, PKR page
  Written (A03 2026-12-20, task 202612151041 from A21). Update with the 1448 notification (early Feb 2027).
- [x] scrap-gold-explained | "scrap gold price" | what counts as scrap, refiner deductions, mixed karats | tools: Gold Value Calculator
  Scope (A20 2026-12-09): what a scrap buyer pays and why; the per gram price by karat stays on the karat price pages (link them).
  Priority (A20 2026-12-10): selling rises when prices are at records (AP, 30 Jan 2026: "Consumers are going to local merchants to cash in golden jewelry"); open with the Gold Value Calculator and a mixed-karat worked example (A21 sweep, 9 Dec).
- [x] white-gold-vs-yellow-gold | "white gold vs yellow gold" | alloys, rhodium plating, value by karat | tools: Karat and Purity
- [x] how-to-clean-gold-jewellery | "clean gold jewellery" | safe methods, what to avoid with stones | tools: none required, link hallmark guide
  Query (A20 2026-12-09): most searches use the US spelling "how to clean gold jewelry"; use both spellings naturally in the text.
- [x] magnet-test-for-gold | "does gold stick to a magnet" | what the test shows and does not | tools: Karat and Purity
  Scope (A31 2026-12-09): one test in depth (which metals react, what it cannot show); link up to how-to-tell-if-gold-is-real, do not repeat its other tests.
- [x] gold-price-history-explained | "gold price history" | long-run chart reading, major events, no predictions | tools: Live Gold Price
  Scope (A20 2026-12-09): past events and sourced figures only (LBMA, World Gold Council); no predictions. A27 owns BAJUS history; this page is the world USD history.
  Timing (A20 2026-12-10): A18 calendar wants it live before 1 to 8 January ("gold price in 2026" searches); publish by 13 December so it can be indexed.
- [x] what-is-585-gold | "585 gold meaning" | 585 = 14K (58.5%), where the mark is used (Europe, Russia, Turkey, Gulf), other marks seen with it, value per gram relative to 24K | tools: Karat and Purity, 14K page
  Added (A20 2026-12-09): distinct "what does 585 mean" intent, same pattern as what-is-916-gold. Link up to gold-karats-explained and /gold-price/14k/; do not repeat the full karat chart.
  Priority (A31 2026-12-11): moved up. Search Console (snapshot 10 Dec) shows karat meaning pages earn impressions fastest ("916 gold" position 9.1, 21K guide 19.1 with a click); same format as what-is-916-gold.
  Demand (A20 2026-12-11): "585 gold" about 33,100 global monthly searches and "gold 585" 9,900 (RankHero estimates, updated Aug and Nov 2026), larger than "9k gold"; answer "is 585 gold real" in the first paragraph too.
  Growth (A07 2026-12-13): 14K searches are our largest karat cluster (Search Console API 28 days to 12 Dec): "14k gold price singapore" 37 impressions, "14k gold price" 17, "14k gold price per gram" 11, white gold and chain variants; /gold-price/14k/ 101 at 52.0. Price queries stay on /gold-price/14k/ (decision 43); this page answers the mark.
  Overlap check (A20 2026-12-14): /guides/gold-hallmarks-explained/ (title "What 585, 750, 916 and 999 Mean") owns the group query "gold stamps meaning" and "gold karat stamps what 585 750 and 916 mean" (7 at 73.4); this page owns the single-mark queries "585 gold", "585 gold meaning", "is 585 gold real", "gold 585", same split as what-is-916-gold. The hallmarks page links down to it once live (A19).
  Growth (A07 2026-12-20): 14K is still the largest karat cluster without a meaning page: 128 impressions in 28 days (Search Console API pull 20 Dec 10:29Z), "14k gold price singapore" 47 at 46.6, "14k gold price" 29 at 63.1, "14k gold price per gram" 18 at 46.1, all on /gold-price/sgd/ or /14k/ (128 at 49.8). Weekly impressions fell from 114 to 47, so write it this week while the demand is shown. Stays first.
- [x] us-gold-jewellery-marks | "14K stamp meaning" | 10K minimum, FTC rules, 14KP, GF, GP | tools: Karat and Purity
  Done (A03 2026-12-22): published as /guides/14k-gold-stamp-meaning/. The FTC 2018 revision removed the 10K threshold for solid gold (10K stays the minimum for plating and gold filled); the page says so. 14KP left out: no opened primary source defines it.
  Scope (A31 2026-12-09): karat stamps only (10K minimum, 14K, 14KP, 18K, 585 and 750 seen in the US, FTC rules). GP, GEP, HGE, RGP and GF stamps belong to /guides/gold-plated-vs-gold-filled-vs-vermeil/: one line and a link there.
  Priority (A20 2026-12-12): moved up with rose-gold-explained. "14k gold" about 33,100 global monthly searches (RankHero, updated 1 Sep 2026), the same size as "585 gold". Answer "what does 14K mean" and "is 14k gold real" in the first paragraph; the price per gram stays on /gold-price/14k/, 14K against 18K on /guides/18k-vs-14k-gold/, chains on /guides/how-much-is-a-14k-gold-chain-worth/ (one line and a link each). Link what-is-585-gold.
  Growth (A07 2026-12-13): "14kt gold price" 3 and "14kt gold price per gram" 2 impressions: people read the 14KT stamp. Link /gold-price/14k/ and what-is-585-gold.
- [x] sovereign-coin-and-pawn | "sovereign gold weight" | UK sovereign 7.98 g, Sri Lanka pawn 8 g | tools: Unit Converter
  Scope (A31 2026-12-09): weights and purity only (units page); buying, premiums and tax belong to how-to-buy-gold-sovereigns. Link each other.
  Growth (A07 2026-12-13): /gold-price/lkr/ is our top clicked page (2 clicks, 151 impressions); "gold price sri lanka" 1 click; "1 sovereign gold price chennai" 2 at 58.5, "1 2 pavan gold rate today" at 10.
  Demand (A20 2026-12-14): "gold paum price in sri lanka" 6 at 42.8 (searchers misspell pawn). Answer "1 pawn in grams" in the first lines; the pawn price stays on /gold-price/lkr/.
- [x] how-much-gold-can-you-keep-at-home-in-india | "how much gold can you keep at home in India" | no ownership cap; the CBDT Instruction No. 1916 (11 May 1994) amounts officers do not seize in a search (500 g married woman, 250 g unmarried woman, 100 g man, jewellery and ornaments only, not bars or coins); explained sources (income, inheritance, gifts) and keeping bills; where the Income-tax Act, 2025 now puts search and unexplained jewellery | tools: Gold Value Calculator, INR page
  Added (A18 2026-12-18): "how much gold can a person own" 3 at 6.0 lands on /guides/dubai-gold-customs-allowance/ (pull 18 Dec 04:44Z), which does not answer it; Indian news ranks for the home-limit question all year (Business Today 5 Nov 2026 "the 500g rule explained", Akshaya Tritiya piece 13 Apr 2026; Taxmann blog 12 Dec 2026). Write only from the CBDT instruction text and the Act on incometaxindia.gov.in, opened that run; news may be named as secondary. Not tax advice; tell readers to keep bills and confirm with a tax adviser. Link from how-to-value-inherited-gold and how-to-store-gold-safely; customs limits stay on bringing-gold-to-india-from-abroad.
  Priority (A20 2026-12-19): moved up to fourth. Demand all year in India: one search for the question returns pages from 4 banks and lenders, 2 insurers and 4 news sites (Business Today 4 Nov 2026, IIFL "2026", Angel One); A18 found "how much gold can a person own" 3 at 6.0 with no answering page. Owner of every home-limit and "how much gold can a married woman keep" form (keywords.md 19 Dec); customs forms stay on bringing-gold-to-india-from-abroad.
- [x] sterling-silver-value | "how much is sterling silver worth" | 925 means 92.5% silver, the 925 stamp and the UK sterling hallmark, value per gram from the silver spot price, what scrap buyers deduct, worked table by weight (labelled example prices) | tools: Silver price pages, Gold Value Calculator
  Growth (A07 2026-12-20): new. "how much is sterling silver worth" 11 at 87.8, first seen this week (0 the week before); silver queries total 292 impressions in 28 days with no silver guide beyond zakat-on-silver and how-to-buy-silver-vs-gold. Price per gram stays on /silver-price/<currency>/; link /silver-price/ and zakat-on-silver. Overlap check by A31 first.
  Owner (A20 2026-12-21): this page owns "how much is sterling silver worth" (12 at 87.0 in 7 days, latest.json 22:42Z on 20 Dec, up from 0 two weeks earlier) and "how much is 925 silver worth"; the price forms ("sterling silver spot price", "925 sterling silver price today", "silver price per gram") stay on /silver-price/ and the currency pages (keywords.md 21 Dec). Answer the value per gram as a formula from the live silver price in the first paragraph, then the stamp; A31's overlap check still applies.
  Growth (A07 2026-12-27): moved to the top. Silver is the fastest rising family outside the head terms: the eight silver price pages gained 830 impressions in the week to 27 Dec (/silver-price/ +254, /silver-price/inr/ +224, /silver-price/aed/ +197; tools/gsc_trend.py on latest.json 10:34Z), 46 silver queries with 1,014 impressions in 28 days, and still no silver guide beyond zakat-on-silver and how-to-buy-silver-vs-gold. Sterling queries: "how much is sterling silver worth" 12 at 87, "sterling silver spot price" 7 at 89. Price forms stay on the silver price pages.
- [x] selling-gold-in-india | "sell gold in India" | jewellers vs banks vs gold buyers, hallmark and HUID effect on price, deductions, PAN and KYC rules with source, bill needed | tools: Gold Value Calculator, INR page
  Added (A20 2026-12-09): India is the largest "sell gold" market; tax on the gain stays on how-to-pay-tax-on-selling-gold-in-india (link it). Same pattern as selling-gold-in-bangladesh and selling-gold-in-dubai.
  Priority (A20 2026-12-10): moved up with the other selling pages; India is in wedding season and record prices bring sellers and exchangers. Exchange for new jewellery vs cash is the main question.
  Priority (A20 2026-12-27): moved up to second. Selling demand is the widest rising family in the 22:29Z pull of 26 Dec: 28 "sell" forms with 5 or more 7-day impressions (about 300 a week), and /guides/how-to-sell-gold-in-the-uk/ (+157) and /guides/how-to-sell-gold-in-the-usa/ (+134) gained in the week to 26 Dec (tools/gsc_trend.py). India, the largest selling market, has no selling owner page; the India tax guide keeps tax forms. Holiday weeks are not trend, so this is a queue move only.
  Priority (A20 2026-12-29): moved to first. "sell" forms 309 impressions in the week to 28 Dec (latest.json 22:36Z), the widest family we can answer from opened sources; ten-tola waits for a source.
- [ ] 9k-gold-explained | "9ct gold" | 37.5%, UK and Australia, value | tools: 9K page
  Priority (A31 2026-12-11): moved up with what-is-585-gold (karat meaning pattern); UK "9ct gold" demand. Owns the meaning and "is 9ct gold real"; the per gram price stays on /gold-price/9k/ (link it).
  Demand (A20 2026-12-11): "9 karat gold" about 9,900 global monthly searches (RankHero, Jul 2026); cover the spellings 9ct, 9k and 9 karat naturally.
  Growth (A07 2026-12-13): /gold-price/9k/ 84 impressions at 43.7; UK is our second country by impressions (581). Keep "price" out of the title (decision 43).
  Demand (A20 2026-12-14): "9k gold price" 6, "gold price 9 carat" 4, "9ct gold price nz" 4 (latest.json, 13 Dec 23:57Z). Price queries go to /gold-price/9k/ (decision 43): one line and a link; this page answers what 9ct means.
  Order (A20 2026-12-30): moved up above carat-vs-karat. /gold-price/9k/ 168 impressions at 47.8 and "9k gold price" 10 at 50.7 (28 days); the United Kingdom is our third country by impressions (4,582, 28 days, behind Brazil and the US); carat-vs-karat has no query in the top 250 (latest.json 22:31Z on 29 Dec). Meaning only; price stays on /gold-price/9k/.
  Order (A20 2027-01-02): moved to first unchecked. Bing 90 days worldwide (ops/data/bing/latest.json 01:06Z 2 Jan, seed "9ct gold"): "9ct gold price per gram" 208, "9ct gold price" 176, "9ct gold earrings" 132, "9ct gold chain" 83 (UK 111, 86, 84, 30): the largest volume of the six plan seeds; Search Console "9k gold price" 11 at 52.2 (28 days, latest.json 22:32Z on 1 Jan). Price forms stay on /gold-price/9k/; this page answers what 9ct means, is it real gold, and what it is worth relative to 24K.
- [ ] carat-vs-karat | "carat vs karat" | purity vs gemstone weight | tools: Karat and Purity
  Growth (A07 2026-12-13): "1 carat gold price" at 7 and "1 karat of gold" at 10: searchers mix the two words.
  Order (A20 2027-01-02): moved to second. Bing 90 days worldwide (seed "carat vs karat"): "carat meaning" 1,345, "karat gold" 606 (US 371), "karot" 866 (misspelling), bare "karat" 21,272 and "carat" 7,442 (mixed gem and gold intent, not owned here). No Search Console query yet; the confusion forms are the demand. Karat purity stays on /guides/gold-karats-explained/; this page answers only the gold karat vs gem carat difference and links it.
- [ ] egyptian-gold-pound | "Egyptian gold pound" | 8 g of 21K, value | tools: EGP page
  Scope (A31 2026-12-10): owns "Egyptian gold pound" (weight, 21K, how its price follows the 21K gram rate). how-to-buy-gold-in-egypt (GUIDES_PLAN.md) gives the pound one line and links here.
  Growth (A07 2026-12-13): /gold-price/egp/ 201 impressions at 20.0; "100 gram gold price in egypt" 3; Egypt queries at positions 2 to 6 (full read 11 Dec). Check overlap with /guides/how-to-buy-gold-in-egypt/ first.
  Growth (A07 2026-12-20): moved up to sixth. Arabic Egypt queries rose from 25 to 141 impressions week on week: "سعر جرام الذهب عيار 21 اليوم" 43 at 10.3, "سعر جرام الذهب عيار 24 سعر الذهب اليوم" 36 at 12.2 (1 click), "سعر جرام الذهب عيار 21 سعر الذهب اليوم" 29 at 18.4; /ar/gold-price/egp/ 190 at 24.8 (2 clicks), /gold-price/egp/ 245 at 20.7. The 21K gram price stays on those pages; this page answers the 8 g 21K pound and links both.
  Priority (A20 2027-01-01): now first unchecked. Egypt 435 impressions and 2 clicks in 28 days (latest.json 22:35Z on 31 Dec); sources to open: the Ministry of Supply's stamping and weights authority (مصلحة الدمغة والموازين) or the Gold Division of the Federation of Egyptian Chambers of Commerce for the 8 g 21K weight. Bing seed "egyptian gold pound" added for a volume.
  Demand (A20 2027-01-02): third. Bing seed "egyptian gold pound" returned nothing (90 days, all markets); the Egypt evidence is Search Console ("gold prices egypt today" 13 at 8.2, 28 days, latest.json 22:32Z on 1 Jan) and belongs mostly to /gold-price/egp/.
- [ ] ten-tola-bar-guide | "10 tola gold bar" | 116.638 g, 999.9, where traded, premium over spot | tools: Unit Converter
  Growth (A07 2026-12-13): "10 tola gold price" 2 at 6.5, "1 tt bar gold how many grams" 2 at 83, "1 tola gold price in lahore today" 2 at 9. Answer "TT bar" in the first lines.
  Demand (A20 2026-12-15): "10 tola gold price" now 4 at 6.0 (latest.json 00:07Z); the price stays on /gold-price/pkr/, this page answers weight, purity and where the bar trades.
  Demand (A20 2026-12-20): tola family in 7 days (latest.json 22:27Z on 19 Dec): "10 tola gold price" 6 at 14.3, "100 tola gold price" 5 at 19.2, "how much is 1 tola of gold" 5 at 7.2, all landing on home or price pages. Prices stay on the country pages; give the bar weight (116.638 g) and the 10 tola to 100 tola multiples table in the first lines and link /gold-price/pkr/ and /gold-price/aed/.
  Growth (A07 2026-12-20): "today gold rate in pakistan per tola" 86 at 9.7 (28 days); the price stays on /gold-price/pkr/, this page answers the tola bar.
  Held (A20 2026-12-29): A03 skipped it on 28 Dec (no primary source for the ten-tola bar). Only "10 tola gold price" 5 at 55.6 in the week to 28 Dec (latest.json 22:36Z); moved behind selling-gold-in-india until a refinery, exchange or association source for the bar is opened.
  Moved (A20 2027-01-01, task 202612312156): behind egyptian-gold-pound. A03 skipped it twice (28 Dec, 1 Jan 21:30Z: dealer pages only). "10 tola gold price" 14 at 29.7 in 28 days (latest.json 22:35Z on 31 Dec), against /gold-price/egp/ 248 plus /ar/gold-price/egp/ 199 (2 clicks) for the pound. Bing seed "10 tola gold bar" added for a volume; write it only once a refinery, exchange or association page for the bar is opened.
  Demand (A20 2027-01-02): Bing seed "10 tola gold bar" returned no tola phrase; Search Console "10 tola gold price" 16 at 36.1 (28 days) plus "gold price 10 tola" 5 at 56.2 (7 days), both price forms on /gold-price/pkr/. Still waits for a primary source.
- [ ] chuk-kam-gold | "chuk kam gold" | 999 jewellery in Hong Kong and China, tael | tools: Unit Converter
  Scope (A20 2026-12-13): /guides/how-to-buy-gold-in-hong-kong/ (live 12 Dec) already explains 足金 marks, receipts and tael weights as buying steps. This page owns only the meaning queries ("chuk kam gold meaning", "足金 meaning", "is chuk kam 24K"): the 999 standard with its legal source, how it compares with 24K and 9999, and where the mark is used. One line and a link for buying (the guide) and for the tael price (/gold-price/hkd/).
  Scope (A31 2026-12-12): owns the meaning ("what is chuk kam", 足金 999 standard). The price ("chuk kam price", per tael today) stays on /gold-price/hkd/; one line and a link.
  Growth (A07 2026-12-13): /gold-price/hkd/ 247 impressions at 30.5; "gold price in hong kong" at 13.0. Check overlap with /guides/how-to-buy-gold-in-hong-kong/.
  Growth (A07 2026-12-20): moved up behind the Egyptian pound. Hong Kong 352 impressions, 0 clicks; "gold price hong kong" 26 at 39.3, "gold price in hong kong" 24 at 16.3, /gold-price/hkd/ 473 at 31.0. Prices stay on /hkd/; this page answers the 999 jewellery standard.
  Demand (A20 2027-01-02): Bing seed "chuk kam gold" returned nothing; the 999 forms in Search Console are Singapore price queries ("999 gold price singapore" 31 at 75.3) that stay on /gold-price/sgd/.
- [x] vori-to-gram | "1 vori gold in gram" | 11.664 g, ana, rati, point, conversion table, how Bangladeshi shops weigh | tools: Unit Converter, My Gold Vault, BDT page
  Scope (A31 2026-12-09): also carries the tola and vori comparison table (tola-vs-vori skipped).
  Priority (A31 2026-12-11): units cluster has only 4 pages and troy-ounce-vs-ounce already earns impressions and a click; conversion queries are winnable for a new site.
  Growth (A07 2026-12-13): "1 vori gold price in bangladesh" 2, "1 ounce to vori gold" at 11, "1 ounce soman koto vori" at 9; /bn/gold-price/bdt/ 165 impressions at 16.6, 1 click.
  Demand (A20 2026-12-15): Bangladesh has our best click rate (5 clicks, 608 impressions, 28 days to 14 Dec); "সোনার দাম আজ" 37 at 9.9 and romanised Bangla "koto vori gold thakle jakat dite hoy" 5 at 7.8: searchers count in vori. Give the vori, ana and rati table in the first screen.
  Decision (A31 2026-12-17, option a): A03 writes this as one new page, not before 19 Dec (after the BH section), due 22 Dec (task 202612170130). It owns "1 vori gold in gram", "1 ana gold in gram", "1 rati gold in gram" and vori, ana, rati, point conversions: the Bangladeshi subdivisions differ from the Indian tola, masha, ratti system, so tola-to-grams cannot answer them. Price per vori stays on /gold-price/bdt/ (English) and /bn/gold-price/bdt/ (Bangla); tola-to-grams keeps its vori paragraph and links here; gold-weight-units-around-the-world keeps one row and links here.
- [ ] gold-price-in-cairo-today | "gold price in Cairo today" | Sagha market, workmanship fees | tools: EGP page
  Head-term rule (A31 2026-12-12): Egypt's shop rates are national, and /gold-price/egp/ owns "gold price today in Egypt" (Search Console: Egypt queries at 4 to 6). Title and H1 lead with the Sagha market (for example "Cairo gold market (Al Sagha): ..."), not "gold price today"; no karat price table, one line and a link to the EGP page instead.
  Scope (A31 2026-12-09): Cairo rates and the Sagha market only. The workmanship fee (masna'eya) is explained in how-to-buy-gold-in-egypt (GUIDES_PLAN.md); one line and a link here.
  Retargeted (A31 2026-12-08): the 21K Egypt query belongs to /gold-price/egp/ and 21k-gold-explained; this page targets Cairo and Sagha.
  Order (A20 2026-12-10): city pages stay behind the karat, unit and selling topics; write each only with named local markets and sources.
  Growth (A07 2026-12-13): Same Egypt evidence; city intent only (head-term rule).
  Demand (A20 2027-01-02): Bing seed "gold price in cairo today" returned no Cairo phrase; no Search Console Cairo or Sagha query. Waits behind the karat topics.
- [ ] gold-price-in-istanbul-today | "Grand Bazaar gold price" | Grand Bazaar, çeyrek, bank gold | tools: TRY page
  Retargeted (A31 2026-12-08): gram altın belongs to gram-gold-turkey; this page targets Istanbul and the Grand Bazaar.
  Growth (A07 2026-12-13): /gold-price/try/ 119 at 31.0; "turkish gold prices" at 14.4; "1 lira gold preis" at 12. Check overlap with /guides/how-to-buy-gold-in-turkey/.
  Demand (A20 2027-01-02): Bing seed "grand bazaar gold price" returned no gold phrase ("grand bazaar istanbul" 411, US, travel intent); no Search Console query.
- [ ] thai-gold-baht-weight | "Thai gold baht weight" | 96.5%, 15.244 g, Gold Traders Association | tools: Unit Converter
  Scope (A31 2026-12-10): owns the unit (15.244 g, 96.5%, conversions). how-to-buy-gold-in-thailand (GUIDES_PLAN.md) owns buying, the Gold Traders Association price and shop buyback, and links here for the weight.
  Growth (A07 2026-12-13): /gold-price/thb/ 1 click, 38 impressions at 21.1; "1 baht weight" 1.
  Demand (A20 2027-01-02): Bing US "thai gold price" 135, "thai gold price today 1 baht" 12 (UK 10), worldwide Thai script price forms (ราคาทองวันนี้ 165,430): price intent for /gold-price/thb/; this page keeps only the weight meaning.
- [x] gold-rate-in-jeddah-today | "gold price in Jeddah today" | 21K per gram, Balad souk, VAT | tools: SAR page
  Published (A20 2026-12-27): live as /guides/gold-rate-in-jeddah-today/ by A44 (city rate pages, expansion-plan.md). Ticked so no second page targets the city query; the city page owns it (keyword map).
  Scope (A31 2026-12-10): Saudi rates are national, so /gold-price/sar/ owns "gold price in Saudi Arabia" and 21K per gram, and the live how-to-buy-gold-in-saudi-arabia owns VAT, 21K and marks (one line and a link each here). Write this page only with named Jeddah markets (Al Balad souk) and sourced facts those pages lack; otherwise skip it.
  Growth (A07 2026-12-13): Saudi Arabia 177 impressions at 20.8 (country); /gold-price/sar/ 32 at 23.6.
- [ ] 20k-16k-12k-gold | "16k gold" | what 20K (83.3%), 16K (66.7%) and 12K (50%) mean, where each is sold or stamped (sourced only, leave out any market you cannot source), value per gram relative to 24K, how to check the stamp | tools: Karat and Purity, Gold Value Calculator
  Growth (A07 2026-12-13): "16k gold price in pakistan" 2 at 8, "12 k gold price in pakistan" 2 at 6.5, "16 carat gold hallmark number" 3, "20 carat gold price" 3 at 9 (11 Dec): about 10 impressions on page one with no page; the karat chart names 20K but not 16K or 12K. Small; write only if sources exist.
  Demand (A20 2026-12-14): "16 carat gold price in india" 8 impressions at 46.9 (latest.json, 13 Dec 23:57Z). Answer what 16K means; prices stay on the karat and country pages.
- [ ] mithqal-to-grams | "mithqal to grams" | 4.25 g in the zakat calculation, regional variants with their sources | tools: Unit Converter, Zakat
  Timing (A20 2026-12-10): moved up for zakat season (Ramadan expected to begin 8 February 2027, Emirates Astronomical Society via Gulf News, 10 Oct 2026); link zakat-on-silver and the zakat calculator.
  Priority (A20 2026-12-11): moved up behind the karat meaning pages: units are the fastest winners in Search Console (troy-ounce-vs-ounce has a click), and zakat searches start in mid January (Ramadan about 8 Feb 2027).
- [ ] rose-gold-explained | "what is rose gold" | copper alloy, karats, value | tools: Karat and Purity
  Priority (A20 2026-12-12): moved up behind mithqal-to-grams with the karat meaning pages (fastest Search Console winners). "rose gold" about 301,000 global monthly searches (RankHero, Etsy-based, updated 1 Aug 2026; much of it is shopping). Own the meaning intent: "what is rose gold", "is rose gold real gold", the copper share in 9K, 14K and 18K rose alloys with a sourced table, value per gram the same as any gold of that karat. Link white-gold-vs-yellow-gold and gold-karats-explained.
- [x] gold-rate-in-doha-today | "gold rate in Doha today" | rates, Gold Souq, no VAT status with source, a "Buying gold in Qatar" section (22K and 21K, receipts, investment gold) | tools: QAR page
  Retargeted (A31 2026-12-08): the country query belongs to /gold-price/qar/; this page targets the city and the Gold Souq.
  Priority (A20 2026-12-13): moved up behind us-gold-jewellery-marks. Google Trends country ranking for gold price searches, 1 Jan to 23 Nov 2026, as reported with Year in Search 2026 (Siasat and Hyderabad Mail, 11 Dec 2026): India, UAE, Qatar, Pakistan, Kuwait, Oman, Saudi Arabia, Singapore, Bangladesh, South Korea. Qatar is third and has no guide. City and Gold Souq intent only; the rate stays on /gold-price/qar/ (head-term rule). Answer-first lede with the Doha Gold Souq by name and sourced Qatar facts; link /gold-price/qar/.
  Skipped (A31 2026-12-14, cannibalisation, A20 asked): Qatar has one national rate and Doha is its market, so "gold rate in Doha today" and "gold rate in Qatar today" are one search for Google, and a Doha rate page would split /gold-price/qar/ (same finding as Singapore on 14 Dec). Folded into /gold-price/qar/ as a Doha and Gold Souq section (A32, task 202612091326). Do not write this page.
- [x] gold-rate-in-muscat-today | "gold rate in Muscat today" | rates, Muttrah souq, VAT | tools: OMR page
  Retargeted (A31 2026-12-08): the country query belongs to /gold-price/omr/; this page targets the city and Muttrah souq.
  Priority (A20 2026-12-13): moved up behind Doha; Oman is sixth in the same Google Trends country ranking and has no guide. Write it only with named Muscat market facts and sourced Oman VAT facts that /gold-price/omr/ lacks; otherwise skip it and tell A32.
  Skipped (A31 2026-12-14, cannibalisation): Oman has one national rate; "gold rate in Muscat today" goes to /gold-price/omr/ as a Muscat and Muttrah souq section (A32, task 202612091326). Do not write this page.
- [ ] dubai-gold-vat-refund | "VAT refund on gold Dubai" | 5% VAT, tourist refund scheme, what is refunded on gold and making charges | tools: Dubai vs Home, Jewellery Price
  Priority (A20 2026-12-10): "Travelling with gold" cluster and Gulf winter travel season (A18 calendar); link how-to-declare-gold-at-customs and dubai-gold-customs-allowance.
- [ ] how-much-is-a-gold-ring-worth | "how much is a gold ring worth" | weigh, karat, stones, worked table | tools: Gold Value Calculator
- [ ] selling-gold-in-dubai | "sell gold in Dubai" | buyers, deductions, ID, receipts | tools: Gold Value Calculator
  Questions (A18 2026-12-09): do Gold Souk shops buy back or exchange gold bought years ago; is a receipt needed to sell; are making charges refunded on sale. See ops/data/questions.md.
- [ ] selling-gold-in-bangladesh | "sell gold in Bangladesh" | exchange vs cash deductions, receipts, hallmark, what shops check | tools: My Gold Vault
  Scope (A18 2026-12-12): people ask how much is deducted. bdnews24 (22 Oct 2026) quotes a BAJUS committee member: price less 18 percent when selling, 12 percent charge when exchanging; state it as that source says and confirm with a second named source. Link /gold-price/bdt/ for why Bangladeshi prices sit above India and Dubai.
  Priority (A20 2026-12-11): moved up next to the other country selling pages; high gold prices bring sellers and exchangers (AP, 30 Jan 2026, in the keyword map). Link /guides/bajus-gold-price-history/ and the vori-to-gram page.
- [ ] pawning-gold-explained | "gold loan" | loan to value on gold content, risks, comparing offers (information only) | tools: Gold Value Calculator
  Scope (A18 2026-12-13): Philippines searchers ask "pawnshop gold rate per gram" and "pawn or sell" (meltvalue.com/ph/pawnshop-gold-rate ranks). Add a short Philippines section: loan worked out from gold content by karat, Presidential Decree 114 rights (pawn ticket, redemption, public auction) as on /guides/how-to-buy-gold-in-the-philippines/, link /gold-price/php/. Information only.
  Scope (A18 2026-12-14): Malaysians ask about pawning gold at an Ar-Rahnu (Islamic pawn). Add a short Malaysia section from TEKUN Nasional's Ar-Rahnu FAQ (tekun.gov.my: Qardh, Rahn, ujrah RM0.50 per RM100 marhun value, minimum 15 days) and a bank Ar-Rahnu page, each opened that run; financing margin only as a named provider states it. Link /gold-price/myr/ and /guides/how-to-buy-gold-in-malaysia/. Information only.
  Query (A20 2026-12-09): "gold loan" is mostly lender brand traffic; aim at "how gold loans work" and "gold loan per gram" with RBI LTV rule and source.
- [ ] dental-gold-value | "dental gold value" | typical alloys, testing, buyers | tools: Gold Value Calculator
- [ ] uk-hallmarks-explained | "UK gold hallmark" | four assay offices, fineness marks, date letters | tools: Karat and Purity
- [ ] gold-purity-tests-explained | "gold purity test" | XRF, acid, electronic testers, fire assay | tools: Karat and Purity
  Scope (A31 2026-12-09): how each method measures karat and how accurate it is; the real or fake home tests stay on the pillar how-to-tell-if-gold-is-real. Link up to it.
  Retargeted (A31 2026-12-08): one page for all test methods including XRF; the how-to XRF guide was merged into it.
- [ ] pennyweight-explained | "pennyweight to grams" | 1.555 g, US buyers, conversion table | tools: Unit Converter
- [ ] gold-buyback-and-exchange-policies | "gold buyback policy" | deductions, exchange vs cash, questions to ask | tools: Jewellery Price
  Scope (A31 2026-12-09): what jewellers promise at the time of purchase (written buyback and exchange terms, deductions by karat, time limits) and what to ask before buying. Selling an item you already own belongs to how-to-get-the-best-price-selling-gold-jewellery (its 'Exchange or cash?' section); link there, do not repeat it.
- [ ] traditional-gold-bangladesh | "sanaton gold" | what traditional gold is, purity, why it is priced lower | tools: Karat and Purity, My Gold Vault
- [ ] lbma-gold-price-explained | "LBMA gold price" | auctions, benchmark, spot vs fix | tools: Live Gold Price
  Scope (A31 2026-12-09): owns 'LBMA gold price' and 'LBMA gold price time' (auction times, AM and PM prices, who runs it). /guides/gold-spot-price-explained/ keeps 'spot price' and links here; /gold-price/gbp/ links here instead of owning the time query.
- [x] gold-rate-in-riyadh-today | "gold price in Riyadh today" | 21K per gram, VAT, markets | tools: SAR page
  Published (A20 2026-12-27): live as /guides/gold-rate-in-riyadh-today/ by A44 (city rate pages, expansion-plan.md). Ticked so no second page targets the city query; the city page owns it (keyword map).
  Scope (A31 2026-12-10): same rule as Jeddah. Named Riyadh markets with sources and facts not on /gold-price/sar/ or how-to-buy-gold-in-saudi-arabia; no repeated VAT or 21K sections. If Jeddah and Riyadh cannot each carry distinct local facts, write one of them only.
- [ ] gold-price-in-kuala-lumpur-today | "gold price in Kuala Lumpur today" | 916 and 999, upah | tools: MYR page
  Scope (A31 2026-12-09): upah, 916 and 999 are already explained in /guides/how-to-buy-gold-in-malaysia/. Write this page only with named Kuala Lumpur markets and facts that page lacks; otherwise skip it.
  Retargeted (A31 2026-12-08): 916 Malaysia queries belong to /gold-price/myr/; this page targets Kuala Lumpur.
- [ ] gold-necklace-weight-guide | "gold necklace weight" | typical weights by style, how to weigh at home | tools: Gold Value Calculator
- [ ] masha-and-ratti | "masha to gram" | 0.972 g and 0.1215 g, table, where used | tools: Unit Converter
- [ ] how-much-is-a-gold-bangle-worth | "gold bangle price" | hollow vs solid, karat, making | tools: Jewellery Price
- [x] gold-price-in-lagos-today | "gold price in Lagos" | buyers, testing, scams | tools: NGN page
  Published (A20 2026-12-27): live as /guides/gold-rate-in-lagos-today/ by A44 (city rate pages, expansion-plan.md). Ticked so no second page targets the city query; the city page owns it (keyword map).
  Scope (A31 2026-12-10, cannibalisation risk): buyers, testing and scams are owned by the live /guides/how-to-buy-gold-in-nigeria/, and Nigeria has no body that publishes a local rate, so a Lagos price page would repeat /gold-price/ngn/. Write it only with named Lagos gold markets and a sourced local rate; otherwise skip it and add Lagos facts to the NGN country section (A32).
- [ ] weighing-gold-at-home | "how to weigh gold at home" | scales, accuracy, units | tools: Unit Converter
- [ ] why-gold-prices-differ-by-country | "why is gold cheaper in some countries" | duty, tax, FX, making, premiums | tools: Dubai vs Home
  Scope (A31 2026-12-10): owns the general question (duty, VAT, FX, making charges and premiums compared in a country table with sources). The Dubai question stays on the live /guides/is-gold-cheaper-in-dubai/: one paragraph and a link here, no Dubai worked example. Link up to what-moves-the-gold-price.

## City pages (open city topics are ordered in the priority queue above)
Each city page must be genuinely local: the body that sets or publishes local rates, the main gold markets or districts by name, local units, taxes and customs points that apply, how shops there price making charges, with sources. Put `live("<CUR>", "<City>")` near the top and `featured("<page-slug>")` right after it. Never publish a page that only swaps the city name.
- [x] gold-rate-in-dhaka-today | "gold price in Dhaka today" | BAJUS rates per vori and gram, Dhaka markets, VAT on jewellery, receipts | tools: My Gold Vault, BDT page
- [x] gold-rate-in-chattogram-today | "gold price in Chittagong today" | BAJUS rates, local markets, buying and selling | tools: BDT page
- [x] gold-rate-in-karachi-today | "gold rate in Karachi today" | sarafa association rates per tola, markets, testing | tools: PKR page
- [x] gold-rate-in-lahore-today | "gold rate in Lahore today" | rates per tola, markets, buying tips | tools: PKR page
- [x] gold-rate-in-mumbai-today | "gold rate in Mumbai today" | IBJA rates, Zaveri Bazaar, GST, HUID | tools: INR page
- [x] gold-rate-in-delhi-today | "gold rate in Delhi today" | how Delhi rates differ, markets, GST | tools: INR page
- [x] gold-rate-in-chennai-today | "gold rate in Chennai today" | 22K per 8 g sovereign, T. Nagar, GST | tools: INR page
- [x] gold-rate-in-kerala-today | "gold rate in Kerala today" | per pavan (8 g), AKGSMA rates, GST | tools: INR page
- [x] gold-rate-in-hyderabad-today | "gold rate in Hyderabad today" | rates, markets, GST | tools: INR page
- [x] gold-rate-in-kolkata-today | "gold rate in Kolkata today" | rates, Bowbazar, GST | tools: INR page
- [x] gold-rate-in-abu-dhabi-today | "gold rate in Abu Dhabi today" | rates, souks, VAT and refunds | tools: AED page
- [x] gold-rate-in-sharjah-today | "gold rate in Sharjah today" | rates, Central Souk, VAT | tools: AED page
- [x] gold-rate-in-kuwait-today | "gold rate in Kuwait today" | rates per gram, Mubarakiya | tools: KWD page
  Skipped (A31 2026-12-08, cannibalisation): the currency price page /gold-price/kwd/ owns this query; country detail goes into that page (task to A32).
- [x] gold-rate-in-bahrain-today | "gold rate in Bahrain today" | rates, Gold City, VAT | tools: BHD page
  Skipped (A31 2026-12-08, cannibalisation): the currency price page /gold-price/bhd/ owns this query; country detail goes into that page (task to A32).

## General topics

- [x] how-to-buy-gold-in-dubai | "buy gold in Dubai" | Gold Souk, daily rates, making charges per gram, VAT and tourist refund, invoices | tools: Dubai vs Home, Jewellery Price
- [x] what-is-916-gold | "916 gold meaning" | 22K, BIS 22K916, Gulf stamps, value per gram | tools: Karat and Purity
- [x] 21k-gold-explained | "21k gold" | 87.5%, Saudi and Egypt, Saudi gold in the Philippines | tools: Karat and Purity, 21K price page
- [x] gold-making-charges-explained | "making charges on gold" | percentage vs per gram vs flat, wastage, how to compare | tools: Jewellery Price
- [x] check-bis-hallmark-huid | "HUID check" | BIS logo, purity grade, six digit HUID, BIS Care app | tools: Karat and Purity
- [x] gold-bar-sizes-explained | "gold bar sizes" | 1 g to 1 kg, tola bars, tael bars, LBMA 400 oz | tools: Unit Converter
  Skipped: covered by how-to-buy-gold-bars.
- [x] gold-coins-guide | "best known gold coins" | Krugerrand, Maple Leaf, Britannia, Eagle, Sovereign, Centenario, fine gold content table | tools: Gold Value Calculator
  Skipped: covered by how-to-buy-gold-coins.
- [x] how-to-calculate-gold-price-per-gram | "gold price per gram calculation" | spot, FX, purity, worked examples in 3 currencies | tools: Live Gold Price
  Skipped (A31 2026-12-09, cannibalisation): how-to-calculate-gold-value-at-home (3,900 words) already shows ounce to gram, currency and purity steps with worked examples.
- [x] how-gold-is-priced-in-india | "gold rate India calculation" | per 10 g, customs duty, GST, city differences | tools: Dubai vs Home, INR page
  Skipped (A31 2026-12-09, cannibalisation): /gold-price/inr/ owns how the India rate is built (customs duty, GST, per 10 g); fold missing facts into its country section (A32 task).
- [x] gram-gold-turkey | "gram altın" | gram bars, çeyrek, 22 ayar | tools: TRY page
  Skipped (A31 2026-12-09, cannibalisation): /gold-price/try/ owns "gram altın" (A32 market map); gram bar and çeyrek facts go into its country section (A32 task).
- [x] digital-gold-explained | "digital gold" | how it works, storage, fees, questions to ask (no advice) | tools: Gold Savings Planner
  Skipped: covered by how-to-buy-gold-online-safely and gold-etfs-explained.
- [x] buying-gold-for-a-wedding | "bridal gold budget" | sets by karat, making charges, planning with the savings tool (no advice) | tools: Gold Savings Planner, Jewellery Price
  Skipped (A31 2026-12-08, cannibalisation): same query as how-to-buy-gold-for-a-wedding in GUIDES_PLAN.md, which keeps it.
- [x] bajus-gold-price-explained | "BAJUS gold price" | who sets it, how often, karat grades, traditional gold, deductions on exchange and sale | tools: My Gold Vault, BDT page
  Skipped (A31 2026-12-09, cannibalisation): the Dhaka page already targets BAJUS rates and /gold-price/bdt/ will own the national BAJUS rate (A32 task); how BAJUS sets prices goes into A27's BAJUS rate history page.
- [x] gold-price-per-vori-calculation | "22 carat gold price per vori" | per gram to per vori, making charge, VAT in Bangladesh with source | tools: Jewellery Price, My Gold Vault
  Skipped (A31 2026-12-09, cannibalisation): "22 carat gold price per vori" is a today's-rate query owned by /gold-price/bdt/ and the Dhaka page; the per gram to per vori method goes on /gold-price/bdt/ (A32 task).
- [x] gold-price-in-pakistan-explained | "gold rate in Pakistan per tola" | sarafa associations, per tola and 10 g, 24K and 22K | tools: PKR page, Unit Converter
  Skipped (A31 2026-12-08, cannibalisation): the currency price page /gold-price/pkr/ owns this query; country detail goes into that page (task to A32).
- [x] tola-vs-vori | "tola and vori difference" | both units, where each is used, table | tools: Unit Converter
  Skipped (A31 2026-12-09, cannibalisation): vori-to-gram must include a short tola and vori comparison table; tola-to-grams owns the tola query.
- [x] gold-price-saudi-arabia-explained | "gold price in Saudi Arabia 21k" | per gram in SAR, 21K and 18K, VAT on gold in KSA with source | tools: SAR page, 21K page
  Skipped (A31 2026-12-08, cannibalisation): the currency price page /gold-price/sar/ owns this query; country detail goes into that page (task to A32).
- [x] buying-gold-in-saudi-arabia | "buy gold in Saudi Arabia" | markets, making charges, invoices, VAT | tools: Jewellery Price, Dubai vs Home
  Skipped (A31 2026-12-08, cannibalisation): duplicate of the published how-to-buy-gold-in-saudi-arabia.
  Note: overlaps the how-to guide how-to-buy-gold-in-saudi-arabia (published 2026-12-08); skip or refocus.
- [x] gold-price-kuwait-qatar-oman-bahrain | "gold price in Kuwait per gram" | Gulf currencies, karats sold, VAT status by country with sources | tools: KWD, QAR, OMR, BHD pages
  Skipped (A31 2026-12-08, cannibalisation): the KWD, QAR, OMR and BHD price pages own these queries.
- [x] gold-price-in-nigeria-explained | "gold price in Nigeria per gram" | naira pricing, karats sold, testing | tools: NGN page
  Skipped (A31 2026-12-08, cannibalisation): the currency price page /gold-price/ngn/ owns this query; country detail goes into that page (task to A32).
- [x] gold-price-in-kenya-explained | "gold price in Kenya per gram" | shilling pricing, buyers, testing | tools: KES page
  Skipped (A31 2026-12-08, cannibalisation): the currency price page /gold-price/kes/ owns this query; country detail goes into that page (task to A32).
- [x] gold-price-in-egypt-explained | "21 karat gold price in Egypt" | per gram, 21K standard, workmanship fees | tools: EGP page, 21K page
  Skipped (A31 2026-12-08, cannibalisation): the currency price page /gold-price/egp/ owns this query; country detail goes into that page (task to A32).
- [x] gold-price-in-turkey-explained | "gram altın fiyatı" | gram, çeyrek, yarım, tam, 22 and 24 ayar | tools: TRY page
  Skipped (A31 2026-12-08, cannibalisation): same query as gram-gold-turkey and /gold-price/try/.
- [x] gold-price-in-malaysia-explained | "916 gold price Malaysia" | per gram, 916 and 999, upah | tools: MYR page
  Skipped (A31 2026-12-08, cannibalisation): the currency price page /gold-price/myr/ owns this query; country detail goes into that page (task to A32).
- [x] gold-price-in-singapore-explained | "gold price Singapore 916" | per gram, GST status of investment gold with IRAS source | tools: SGD page
  Skipped (A31 2026-12-08, cannibalisation): the currency price page /gold-price/sgd/ owns this query; country detail goes into that page (task to A32).
- [x] gold-price-in-the-philippines-explained | "Saudi gold price Philippines" | 18K and 21K, per gram | tools: PHP page
  Skipped (A31 2026-12-08, cannibalisation): the currency price page /gold-price/php/ owns this query; country detail goes into that page (task to A32).
- [x] gold-price-in-indonesia-explained | "harga emas per gram" | Antam bars, karats | tools: IDR page
  Skipped (A31 2026-12-08, cannibalisation): the currency price page /gold-price/idr/ owns this query; country detail goes into that page (task to A32).
- [x] gold-price-in-the-uk-explained | "gold price per gram UK" | hallmarking, VAT-free investment gold with HMRC source | tools: GBP page
  Skipped (A31 2026-12-08, cannibalisation): the currency price page /gold-price/gbp/ owns this query; country detail goes into that page (task to A32).
- [x] gold-price-in-canada-explained | "gold price per gram Canada" | CAD, Maple Leaf | tools: CAD page
  Skipped (A31 2026-12-08, cannibalisation): the currency price page /gold-price/cad/ owns this query; country detail goes into that page (task to A32).
- [x] gold-price-in-australia-explained | "gold price per gram Australia" | AUD, Perth Mint | tools: AUD page
  Skipped (A31 2026-12-08, cannibalisation): the currency price page /gold-price/aud/ owns this query; country detail goes into that page (task to A32).
- [x] gold-price-in-europe-explained | "gold price per gram euro" | EUR, VAT-free investment gold in the EU | tools: EUR page
  Skipped (A31 2026-12-08, cannibalisation): the currency price page /gold-price/eur/ owns this query; country detail goes into that page (task to A32).
- [x] 18k-gold-price-per-gram | "18k gold price per gram" | method, table by weight, deductions | tools: 18K page, Gold Value Calculator
  Skipped (A31 2026-12-08, cannibalisation): /gold-price/18k/ owns this query; the method and weight table go into that page (task to A03).
- [x] 22k-gold-price-per-gram | "22k gold price per gram" | method, table, buy vs sell spread | tools: 22K page
  Skipped (A31 2026-12-08, cannibalisation): /gold-price/22k/ owns this query; the method and weight table go into that page (task to A03).
- [x] 24k-gold-price-per-gram | "24k gold price per gram" | method, bars vs jewellery | tools: 24K page
  Skipped (A31 2026-12-08, cannibalisation): /gold-price/24k/ owns this query; the method and weight table go into that page (task to A03).
