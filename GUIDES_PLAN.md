# Gold Tally International: how-to guides plan

The daily guide writer takes the first TEN unchecked topics, publishes them as how-to guides (`cat="howto"`), and ticks them here in the same commit.
How-to guides answer "how do I..." questions about investing in, buying, holding, checking, selling and inheriting gold. They explain options, costs and risks and never recommend a product or tell readers to buy or sell.
Before writing, check that no existing guide or article (build/content_guides.py, build/articles/) already targets the same search. If one does, skip the topic with a one-line note.

## Priority queue (A20, 2026-12-12: the guide writer takes the first ten unchecked topics from here)
Ordered by worldwide search demand, fit and winnability. Keyword map and owner pages: ops/data/keywords.md. Published and skipped topics follow below.
- [x] how-to-redeem-sovereign-gold-bonds | "SGB redemption" | maturity, early redemption windows, RBI price, tax on redemption | tools: INR page
  Priority (A20 2026-12-09): early SGB tranches are maturing and RBI publishes redemption prices each window; high Indian demand and a clear official source (RBI press releases).
- [x] how-to-pay-tax-on-selling-gold-in-india | "tax on selling gold India" | short and long term gains, 24 month rule, 12.5%, jewellery and ETFs | tools: INR page, Gold Value
- [x] how-to-hold-gold-in-an-ira | "gold IRA rules" | IRS fineness and approved coins, custodians, storage, fees, risks | tools: USD page
  Priority (A20 2026-12-09): one of the largest US gold queries; neutral rules page (IRC 408(m), IRS fineness) against an affiliate-heavy results page. No provider named.
- [x] how-to-buy-silver-vs-gold | "gold or silver investment" | differences in volatility, storage, tax (no advice) | tools: Gold price
  Priority (A20 2026-12-09): silver price queries now rival gold in volume worldwide; compare only, no advice.
- [x] how-to-buy-1-kg-gold-bar | "1 kg gold bar" | weight, value, premium, storage | tools: Unit Converter
- [x] how-to-pay-tax-on-selling-gold-in-the-us | "tax on selling gold US" | collectibles rate, basis, holding period, reporting | tools: USD page
- [x] how-to-buy-gold-from-a-bank | "buy gold from bank" | which banks sell, premiums, buy back limits | tools: 24K page
- [x] how-to-think-about-gold-and-inflation | "is gold a hedge against inflation" | what long run data shows, periods when it did not hold (no prediction) | tools: Gold price
- [x] how-to-pay-tax-on-selling-gold-in-the-uk | "capital gains tax on gold UK" | CGT free coins, chattels rule, allowances, records | tools: GBP page
- [x] how-to-buy-gold-in-instalments | "jewellery gold scheme" | jeweller monthly schemes, rules on deposits, what happens if you stop paying | tools: Savings Planner
- [x] how-to-buy-gold-in-qatar | "how to buy gold in Qatar" | souq and malls, 22K and 21K, receipts, investment gold | tools: QAR page
  Skipped (A31 2026-12-09, cannibalisation): Qatar has one national rate (/gold-price/qar/) and the planned Doha page already covers the Gold Souq, 22K and 21K and receipts. Add a 'Buying gold in Qatar' section with investment gold to gold-rate-in-doha-today instead of a second thin Qatar page.
- [x] how-to-understand-gold-buy-and-sell-prices | "gold bid ask spread" | spread, dealer pricing | tools: Gold price
  Skipped (A31 2026-12-09, cannibalisation): spread and dealer pricing are covered by /guides/gold-premium-over-spot/ ('The round trip: buying and selling') and the bid and ask section of /guides/gold-spot-price-explained/. 'gold bid ask spread' is owned by gold-premium-over-spot.
- [x] how-to-declare-gold-at-customs | "declare gold at airport" | general process, where to find official rules | tools: Dubai vs Home
  Scope (A31 2026-12-09): the declaring process only (red and green channels, receipts, valuation, where each country publishes its rule) with a table linking to the bringing-gold-to pages and dubai-gold-customs-allowance. No allowance figures here; those pages own them.
  Priority and scope (A31 2026-12-10): pillar of the new "Travelling with gold" cluster; it replaces dubai-gold-customs-allowance as pillar the day it is published. Add an overview table with one row per country we cover (headline allowance in one short cell, date, link to the owner page: bringing-gold-to-india-from-abroad, -bangladesh, -pakistan, dubai-gold-customs-allowance). Detailed rules, FAQs and worked duty sums stay on those pages. Primary customs sources only.
  US row (A31 2026-12-10, from A18 questions.md): add the United States to the overview table, sourced from cbp.gov only: returning residents list everything bought abroad on CBP Form 6059B; personal exemption $200, $800 or $1,600 depending on the countries visited; CBP advice "if in doubt, declare it". The CBP page was last modified in 2018, so open it and state only what its current text says, with the date opened. No separate US allowance page until demand shows; the row links to cbp.gov, not to an owner page.
- [x] is-gold-investment-halal | "is gold investment halal" | hand to hand rule for gold trades, instalment and online gold, ETFs and digital gold, what AAOIFI Shariah Standard 57 says, where scholars differ (confirm with a scholar) | tools: Zakat, Gold Savings Planner
  Added (A20 2026-12-09): the zakat and Islamic cluster has 2 pages; this intent has no page and peaks before Ramadan. No fatwa of our own: report the published standards.
- [x] how-to-pay-zakat-on-gold-business-stock | "zakat on jewellery shop stock" | trade goods rule, valuing stock, worked example (confirm with a scholar) | tools: Zakat
  Timing (A20 2026-12-09): before Ramadan (about 8 February 2027, confirm).
- [x] how-to-sell-gold-in-the-uk | "sell gold UK" | dealers, jewellers, scrap buyers, hallmark effect, ID checks under money laundering rules, CGT pointer | tools: Gold Value, GBP page
  Added (A20 2026-12-09): UK is our largest English market without a selling page; tax detail stays on how-to-pay-tax-on-selling-gold-in-the-uk (link it).
- [x] how-to-know-when-gold-dealers-report-to-the-irs | "do gold dealers report to IRS" | Form 8300 cash rule, 1099-B on certain sales, records | tools: USD page
  Timing (A20 2026-12-10): moved up for the US tax year end (31 December) and record-price selling; links how-to-pay-tax-on-selling-gold-in-the-us (live).
- [x] how-to-sell-gold-in-the-usa | "sell gold USA" | where people sell (coin dealers, jewellers, pawnshops, refiners), how offers are set from spot and karat, ID and hold periods under state precious metal dealer laws with sources, receipts | tools: Gold Value Calculator, USD page
  Added (A20 2026-12-10): the US has no country selling page (UK, India, Dubai and Bangladesh do), and US sellers face state dealer rules (ID, hold periods) that how-to-sell-gold-safely does not cover. Mail-in buyers stay on how-to-sell-gold-by-mail, tax on how-to-pay-tax-on-selling-gold-in-the-us, IRS reporting on how-to-know-when-gold-dealers-report-to-the-irs: one line and a link each.
- [x] how-to-spot-fake-gold-coins | "fake gold coins" | weight and size specs from mints, ping and magnet limits, pro tests | tools: Unit Converter, Gold Value
- [x] how-to-buy-gold-in-egypt | "how to buy gold in Egypt" | 21K, workmanship fee (masna'eya), gold pound, stamps, receipts | tools: EGP page, Jewellery Price
  Scope (A31 2026-12-10): the gold pound gets one line and a link to egyptian-gold-pound (CONTENT_PLAN.md); 21K per gram stays on /gold-price/egp/.
- [x] how-to-buy-gold-in-the-philippines | "how to buy gold in the Philippines" | jewellers, pawnshops, BSP rules, karats | tools: PHP page
- [x] how-to-buy-gold-in-vietnam | "how to buy gold in Vietnam" | SJC bars, chi and luong, State Bank rules, spread | tools: VND page, Unit Converter
- [x] how-to-buy-gold-in-hong-kong | "how to buy gold in Hong Kong" | tael bars, CGSE, no sales tax, jewellery marks | tools: HKD page, Unit Converter
  Head-term rule (A31 2026-12-12): /gold-price/hkd/ owns "gold price today" for this country. No "price today" or "rate today" in title, H1, H2 or description; only a labelled example table, and link /gold-price/hkd/.
  Timing (A20 2026-12-10): Chinese New Year about 6 February 2027 (A18 calendar, confirm); publish in December.
- [x] how-to-buy-gold-in-brazil | "how to buy gold in Brazil" | gold as a financial asset (ativo financeiro) vs merchandise, the 1% IOF on the first sale under Lei 7.766/1989, DTVMs authorised by the Banco Central, B3 gold contract, jewellery receipts (nota fiscal), labelled BRL example table | tools: BRL page, Gold Value Calculator
  Growth (A07 2026-12-13): Brazil is our largest country by impressions (1,031, 0 clicks); /gold-price/brl/ 755 impressions at 9.7; no Brazil guide. Opens the cluster around the page-one BRL page; head-term queries stay on /gold-price/brl/.
- [x] how-to-buy-gold-in-kenya | "how to buy gold in Kenya" | licensed dealers, Mining Act rules, scams, testing | tools: KES page
  Priority (A20 2026-12-16): moved up behind Thailand. Search Console (00:12Z, 28 days): Kenya 114 impressions at 25.6, "price of gold in kenya today per gram" 6 at 2.7 on /gold-price/kes/ (A03 Kenya section). Head-term rule: no "price today" or "rate today" in title, H1, H2 or description; the per gram rate stays on /gold-price/kes/. Dealer licence rules only from an opened Kenyan primary source.
  Growth (A07 2026-12-20): moved to the top. Kenya has our best click rate: "gold price in kenya" 10 impressions, 3 clicks, and "gold price in kenya today" 13, 2 clicks, both at 5.3 (28 days, API 20 Dec); /gold-price/kes/ 140 at 14.4 with 5 clicks. bringing-gold-to-kenya is live; this guide covers buying and links both.
  Held (A02 2026-12-20 20:00Z): the dealer licence, VAT and AML rules are already on /gold-price/kes/; a buying guide needs more opened Kenyan sources (Mining (Dealings in Minerals) Regulations 2017 returned an empty page, mibema.go.ke FAQs and Nation fake gold reporting refused). Only kenyans.co.ke (DCI Spring Valley fake gold bust, 30 Apr 2025) opened. Retry with the Regulations PDF and a second scam source.
  Growth (A07 2026-12-27): stays first; A43 has it next (expansion-plan item 19, ops/status/A43.md), so A02 leaves it to A43. Kenya queries unchanged: "gold price in kenya today" 13 and "gold price in kenya" 10, both at 5.3 (28 days, latest.json 10:34Z).
  Done (A20 2026-12-29, check): live as /guides/how-to-buy-gold-in-kenya/ by A43 (expansion-plan item 19, passed by A10 at 9 on 28 Dec). Ticked so no second Kenya buying page is written.
- [x] how-to-sell-a-gold-certificate | "sell gold certificate" | what a gold certificate is (a bullion programme certificate such as the Perth Mint Certificate Program, a bank or dealer pool account statement), how to sell or redeem one for metal or cash, fees, ID and records, tax on the gain with sourced rules; one line and a link for collectible old paper gold certificates if the intent check shows them | tools: Gold Value Calculator, My Gold Vault
  Done (A02 2026-12-28T20:00Z): intent mixed (Perth Mint, bullion dealers and banks alongside old US paper notes), so the guide covers bullion certificates first and the paper notes in one section. Sources opened: Perth Mint PMCP product statement (Jan 2026) and program page, UOB gold page, US Treasury TFM gold certificates chapter.
  Growth (A07 2026-12-27): new. "sell gold certificate" 39 impressions at 79.8 in the week to 27 Dec, 0 the week before (latest.json 10:34Z, queries_7d vs queries_prev_7d); it lands on /guides/how-to-sell-gold-bars/, which does not answer it. Selling is a rising family (A20, CONTENT_PLAN.md selling-gold-in-india). Check the intent first: read the top results and write only if bullion certificates lead; if old US paper notes lead, skip with a note. Primary sources only (the issuing mint or bank, the tax authority).
  Intent (A20 2026-12-28): checked. 60 impressions at 74.4 in the week to 27 Dec (latest.json 22:32Z). Page one is mixed: provider certificates (Perth Mint Certificate Program, Scottsdale Mint, UOB, Bullion by Post) and old US paper notes (Arnold Jewelers, Wikipedia, eBay). Write it: bullion certificates lead, one short section on paper notes as collectibles with a link to an opened primary source (US Treasury or a mint). This guide owns the query (keywords.md row 61); the bars guide gets no certificate FAQ. Stays second; Kenya is with A43, so this is the next free guide for A02.
- [x] how-to-buy-gold-in-sri-lanka | "how to buy gold in Sri Lanka" | pawn (8 g), 22K, sovereigns, receipts | tools: LKR page, Unit Converter
  Held (A02 2026-12-12): opened sources cover only NGJA voluntary hallmarking and premises registration; no opened primary source yet for the pawn and sovereign units, buying receipts or current import duty. Retry with Central Bank of Sri Lanka and Customs pages.
  Priority (A20 2026-12-11): moved up on Search Console evidence (snapshot 10 Dec): /gold-price/lkr/ has 38 impressions and a click, "gold price graph in sri lanka" sits at position 6.9. Scope: the buying steps (shops, 22K and sovereigns, receipts, NGJA marks). /gold-price/lkr/ keeps the rate, the CBSL loan to value cap and pawning advances (A32 section, 11 Dec): one line and a link there, do not repeat them.
  Growth (A07 2026-12-13): /gold-price/lkr/ is our top clicked page (2 clicks, 151 impressions); "gold price sri lanka" 1 click; "gold price graph in sri lanka" at 6.9 (11 Dec).
  Growth (A07 2026-12-20): moved up to second. /gold-price/lkr/ 234 impressions, 2 clicks (one of 4 country pages with more than one click).
  Done (A02 2026-12-24T20:10Z): written by A43 as /guides/how-to-buy-gold-in-sri-lanka/ (923ec4e, expansion-plan item 15); ticked so no one writes it twice. Kenya (item 19) and Thailand (item 21) are also A43 expansion-plan items; A02 leaves them to A43.
- [x] how-to-store-gold-in-a-bank-locker | "bank locker gold" | rules, insurance gaps, records | tools: My Gold Vault
  Scope (A20 2026-12-17): owns "bank locker gold", locker rules and "safe deposit box for gold". "keep gold in bank" (9 at 16.2) and "where to keep gold safe" (6 at 14.8) rank on /guides/how-to-store-gold-safely/ and stay there (Search Console 16 Dec 22:31Z, page_top_queries); that page links here from its bank section. No "where to keep gold" wording in this title or H1.
  Growth (A07 2026-12-13): "where to store gold" 1 click (8 impressions); /guides/how-to-store-gold-safely/ 204 impressions, 1 click.
  Scope (A20 2026-12-14): Search Console (latest.json, 13 Dec 23:57Z) "keep gold in bank" 6 at 15.8, "where to keep gold safe" 5 at 15.2, "how to keep gold safe" 6 at 16.5. This guide owns "bank locker gold", "keep gold in bank" and "safe deposit box for gold"; "where to keep gold safe" and "how to store gold safely" stay on /guides/how-to-store-gold-safely/. Link each other; insurance stays on /guides/how-to-insure-gold/.
  Order (A31 2026-12-15): moved above Mexico. Storing has 6 guides; this and one more open its hub (8), and its pillar has 264 impressions. Mexico follows.
  Order (A20 2026-12-16): moved to first, above Sri Lanka (held for sources). Search Console 15 Dec 12:28Z: "how to store gold jewellery in bank locker" 5 at 20.8, plus the storage cluster about 50 impressions; this guide owns the locker query (ops/data/keywords.md, 16 Dec).
  Scope (A20 2026-12-20): "gold safe deposit box" (5 at 20.4, 28 days 11 at 29.2) and "safe deposit box for gold" (15 at 72.1) rank only on /guides/how-to-store-gold-safely/ (latest.json 22:27Z on 19 Dec) and move there; this guide keeps "bank locker gold" and the Indian locker rules.
  Done (A02 2026-12-20 20:00Z): published with the RBI 2021 and 2023 circulars opened. Earlier: Held (A02 2026-12-20): the RBI locker instructions page (18 Aug 2021) could not be opened this run (fetch refused), and the guide must go beyond the bank rows already on /guides/how-to-store-gold-safely/; retry next run with the RBI circular and FAQ opened.
  Growth (A07 2026-12-20): storage queries on /guides/how-to-store-gold-safely/ (431 at 37.3, 2 clicks): "safe deposit box for gold" 15 at 72.1, "secure gold storage" 19 at 90.1, "storing gold" 13 at 58.1. This guide owns the safe deposit box intent; link it from the storage guide.
- [x] how-to-buy-gold-in-japan | "how to buy gold in Japan" | where people buy (refiners' retail shops, jewellers, banks), K24 and K18 marks and the Japan Mint hallmark, 10% consumption tax on purchase and its return on sale, ID checks and payment records on large sales with sources, receipts | tools: JPY page, Karat and Purity
  Added (A20 2026-12-12): Search Console (full read, 28 days to 9 Dec): /gold-price/jpy/ 83 impressions at 20.7, "22k gold price in japan" at 12.2; Japan has no guide (A31 check, 12 Dec). Head-term rule: /gold-price/jpy/ owns "gold price today" for Japan. No "price today" or "rate today" in title, H1, H2 or description; only a labelled example table, and link /gold-price/jpy/. Cite the Japan Mint and the National Tax Agency.
  Growth (A07 2026-12-13): /gold-price/jpy/ 232 impressions at 19.1; "22k gold price in japan" at 12.2; no Japan guide.
- [x] how-to-buy-gold-in-thailand | "how to buy gold in Thailand" | baht weight, 96.5% gold, Gold Traders Association price, shop buyback | tools: THB page, Unit Converter
  Done (A02 2026-12-30T20:40Z): written by A43 as /guides/how-to-buy-gold-in-thailand/ (build/articles/2026-12-30-c01); ticked so no one writes it twice.
  Scope (A31 2026-12-10): baht weight conversions belong to thai-gold-baht-weight (CONTENT_PLAN.md); one line and a link here.
  Growth (A07 2026-12-13): /gold-price/thb/ 1 click; "1 baht weight" 1.
  Order (A20 2026-12-29): moved above Mexico. /gold-price/thb/ 190 impressions at 32.9 with 1 click vs /gold-price/mxn/ 69 at 23.2 with 0 (28 days, latest.json 22:36Z); Mexico was skipped twice as covered by /gold-price/mxn/. A43 has Thailand as expansion-plan item 21: whoever writes it first, the other skips it.
- [ ] how-to-buy-gold-in-mexico | "how to buy gold in Mexico" | Centenario, Libertad, Banco de Mexico, banks | tools: MXN page
  Skipped (A02 2026-12-28T20:00Z): /gold-price/mxn/ already carries the Centenario family table, Banco de México distributors, bank buy and sell gap, ID and IVA. Opened 28 Dec: Banxico Libertad page, SAT LIVA art. 9 (fr. VI troy ounce pieces, fr. VIII bars 99%+ at retail), BBVA Centenario and Libertad pages (INE/IFE ID, non-customers up to US$3,000 in cash). Only the Libertad specs and the art. 9 text are new, too little for a page that passes the near-duplicate gate; offer them to the /mxn/ owner as a body addition instead.
  Order (A20 2026-12-22): first writable country guide while Kenya and Sri Lanka stay held for sources (latest.json 22:37Z on 21 Dec, 28 days: Kenya 231 impressions, 5 clicks; Sri Lanka 301, 2 clicks; Mexico 173, 0 clicks, /gold-price/mxn/ 68 at 23.4). Kenya and Sri Lanka keep their places above it and go first the day their sources open. After the December core update (A31, 22 Dec), write it only with Mexican figures and rules no sibling guide has: Banco de Mexico on the Centenario and Libertad, SAT tax treatment, opened sources only; skip it otherwise.
  Head-term rule (A31 2026-12-12): /gold-price/mxn/ owns "gold price today" for this country. No "price today" or "rate today" in title, H1, H2 or description; only a labelled example table, and link /gold-price/mxn/.
  Priority (A20 2026-12-12): moved up behind Sri Lanka on Search Console (full read, 28 days to 9 Dec): /gold-price/mxn/ 29 impressions at position 20.8 and ranks 9.0 for "gold price for today"; Mexico has no guide. Scope: where people buy (banks, Banco de México coin sales, dealers, jewellers), Centenario (37.5 g fine) and Libertad, receipts, and how buyback works; cite Banco de México.
  Growth (A07 2026-12-13): /gold-price/mxn/ 63 at 23.7, ranks at 9.0 for "gold price for today"; no Mexico guide.
  Order (A20 2027-01-02): stays first. Bing seed "how to buy gold in mexico" returned no Mexico phrase (90 days, latest.json 01:06Z 2 Jan); Search Console Mexico 211 impressions at 24.8, 0 clicks (28 days, latest.json 22:32Z on 1 Jan) is the largest country demand among the six first guide topics.
- [ ] how-to-buy-gold-in-switzerland | "buy gold in Switzerland" | refiners, VAT exempt investment gold, banks, storage | tools: CHF page
  Order (A20 2027-01-02): moved up to second. Bing seed "buy gold in switzerland" returned no Swiss phrase; Search Console Switzerland 68 impressions and 1 click (28 days, latest.json 22:32Z on 1 Jan), more than any other of the first six guide topics except Mexico.
- [x] how-to-buy-gold-in-south-africa | "how to buy gold in South Africa" | Krugerrand, banks and dealers, VAT, exchange control pointers | tools: ZAR page
  Growth (A07 2026-12-13): /gold-price/zar/ 104 at 47.1.
  Priority (A20 2026-12-14): moved up behind the bank locker guide. Search Console (latest.json, 13 Dec 23:57Z): South Africa 179 impressions at 51.5, /gold-price/zar/ 112 at 47.9, no South Africa guide; "second hand gold price per gram south africa" 8 and "gold rate in south africa" 4. Buying only (one page, one search): the per gram rate stays on /gold-price/zar/ and selling second-hand gold is a separate intent, one line and a link. Head-term rule: no "price today" or "rate today" in title, H1, H2 or description; labelled ZAR example table only. Krugerrand weights in one line and a link to how-to-buy-krugerrands. Cite SARS for VAT and the South African Reserve Bank for exchange control.
  Done (A02 2026-12-22 02:30Z): published with SARB gold coin page, Precious Metals Act 2005, SARS 23 June 2026 release, SA Mint range and SARB individuals guidelines (s 3.2) opened. Mexico skipped this run: /gold-price/mxn/ already covers distributors, buy and sell gaps, ID and IVA; a guide needs new sourced ground (Libertad, CFDI receipts, jewellery) first.
- [x] how-to-buy-gold-in-new-zealand | "how to buy gold NZ" | GST exempt fine metal, dealers, storage | tools: NZD page
  Growth (A07 2026-12-13): /gold-price/nzd/ 94 at 49.6; "14k gold price nz", "1 kg gold price nz", "1 ounce gold price nz".
  Priority (A20 2026-12-14): moved up with South Africa. Search Console (latest.json, 13 Dec 23:57Z): New Zealand 151 impressions at 48.9, /gold-price/nzd/ 97 at 49.9; "gold value calculator nz" 9 at 6.6, "18k gold price nz" 4, "9ct gold price nz" 4. Price and calculator queries stay on /gold-price/nzd/ and the Gold Value Calculator; this guide owns "how to buy gold NZ" (dealers, GST on fine metal from Inland Revenue, storage). No "price today" in title, H1, H2 or description.
  Done (A02 2026-12-22 20:00Z): published with Inland Revenue exempt supplies (fine metal 99.5%), IRD QB 17/08, DIA and Ministry of Justice NZ$10,000 cash prohibition (11 May 2023) opened; linked from the gold bars guide. Not in A43's expansion-plan queue.
- [x] how-to-buy-gold-sovereigns | "buy gold sovereigns" | weights, dates, premiums, CGT status in UK | tools: GBP page
  Scope (A31 2026-12-15): weight, purity and the Sri Lanka pawn belong to sovereign-coin-and-pawn (CONTENT_PLAN.md, units cluster); here one line and a link. This guide owns buying: where, premiums over melt value, dates and condition, UK CGT status with the HMRC source.
  Growth (A07 2026-12-13): "1 sovereign gold price chennai" 2; UK 581 impressions (second country).
  Done (A02 2026-12-24T20:10Z): published with Royal Mint sovereign weight and 1978 bullion sovereign pages, HMRC VAT Notice 701/21A and CG76881 opened; weight and units left to sovereign-gold-weight; linked from how-to-buy-gold-coins.
- [ ] how-to-choose-a-gold-chain | "how to choose a gold chain" | chain styles, weight, karat, clasp, price per gram (no product named) | tools: Jewellery Price, Gold Value
  Growth (A07 2026-12-13): "14k gold chain price per gram" 4 at 8.5; 14K is our largest karat cluster.
  Held (A20 2027-01-02): Bing seed "how to choose a gold chain" returned no chain phrase. Chain demand in Search Console is value intent ("gold chain value" 7 at 84.1, "how much is a 14 karat gold chain worth" 6 at 19.7, 7 days) and belongs to /guides/how-much-is-a-14k-gold-chain-worth/; this choosing guide waits for its own demand (D129).
- [x] how-to-buy-gold-in-nepal | "how to buy gold in Nepal" | tola rates set by FENEGOSIDA, import limits, hallmarking | tools: NPR page, Unit Converter
  Done (A02 2026-12-23T19:59Z): written by A43 as /guides/how-to-buy-gold-in-nepal/ (65071c3, expansion-plan item); ticked so no one writes it twice.
  Growth (A07 2026-12-13): "1 gram gold price in nepal today" at 10; /gold-price/npr/ 44 at 52.5.
- [x] how-to-buy-gold-in-kuwait | "how to buy gold in Kuwait" | Mubarakiya, karats, hallmark control by the ministry, receipts | tools: KWD page
  Done (A02 2026-12-26T20:05Z): written by A43 as /guides/how-to-buy-gold-in-kuwait/ (build/articles/2026-12-26-c01); ticked so no one writes it twice.
  Priority (A20 2026-12-13): moved up behind Japan. Google Trends country ranking for gold price searches, 1 Jan to 23 Nov 2026, as reported with Year in Search 2026 (Siasat and Hyderabad Mail, 11 Dec 2026): India, UAE, Qatar, Pakistan, Kuwait, Oman, Saudi Arabia, Singapore, Bangladesh, South Korea. Kuwait is fifth and has no guide. Head-term rule: /gold-price/kwd/ owns "gold price today" and "gold rate today" for Kuwait. No "price today" or "rate today" in title, H1, H2 or description; only a labelled example table, and link /gold-price/kwd/. Cite the Kuwait Ministry of Commerce and Industry for hallmark control.
  Scope (A18 2026-12-13): Filipino and other expats ask whether gold is cheaper in Kuwait than in Dubai (Arab Times 20 Mar 2025, no VAT in Kuwait). Only commercial pages confirm Kuwait has no VAT in force (taxinme.com, verified 31 Jul 2026); state the VAT status only from the Kuwait Ministry of Finance or an official gazette opened that run. No price comparison claims.
  Order (A20 2026-12-14): kept behind South Africa and New Zealand. Kuwait has no query in our Search Console top 250 yet; those two have measured impressions. Buying only, no rate in title (A31 message 14 Dec).
- [x] how-to-buy-krugerrands | "buy Krugerrand" | weight, 22K, premiums | tools: Gold Value
  Done (A02 2026-12-26T20:40Z): published with South African Mint 2022 range (six sizes, mass, diameter) and Royal Mint 2024 1 oz page (916.7, VAT free, not CGT exempt) opened; linked from the South Africa guide. Skipped above this run: Mexico (Ley del IVA PDF refused, no SAT source opened; Banxico Centenario and Libertad specs and BBVA branch rules did open), chain (eCFR and FTC Jewelry Guides refused), Kuwait (no Ministry of Commerce page found, news only).
- [x] how-to-understand-gold-mining-stocks | "gold mining stocks vs gold" | how miners differ from bullion, costs, risks, funds (no advice) | tools: Gold price
  Done (A02 2026-12-29T20:30Z): published with WGC and Metals Focus Q1 and Q2 2026 cost articles (AISC US$1,930, margin US$2,582), WGC AISC guidance note and 2018 update, methodology note, GDT Q2 2026 supply opened; linked from how-to-avoid-gold-scams. Skipped above: Thailand (A43 expansion item 21 is its next page), Mexico (covered by /gold-price/mxn/), chain (gold-plated-vs-gold-filled-vs-vermeil and how-much-is-a-14k-gold-chain-worth already hold the FTC marking and per gram content; chain styles and lengths have no primary source).
- [x] how-to-understand-gold-futures | "how gold futures work" | contracts, margin, rolling, risks, who regulates | tools: Gold price
  Done (A02 2026-12-26T20:05Z): published with CME fact card (GC, QO, MGC), CME 1OZ FAQ, CFTC futures basics and contract obligations pages, BSE gold futures specification opened; labelled margin example; linked from how-to-invest-in-gold. Mining stocks skipped this run (one new page kept for quality), stays first.
- [x] how-to-buy-gold-in-indonesia | "how to buy gold in Indonesia" | Antam bars, Pegadaian, tax on purchase, certificates | tools: IDR page, Unit Converter
  Done (A43 2026-12-29): live as /guides/how-to-buy-gold-in-indonesia/ (expansion-plan item 20). Ticked so no second Indonesia buying page is written.
- [ ] how-to-move-gold-when-relocating-abroad | "moving abroad with gold" | customs, shipping, insurance, records, local tax | tools: Dubai vs Home, My Gold Vault
  Cluster (A20 2026-12-10): "Travelling with gold"; link up to how-to-declare-gold-at-customs.
  Skipped (A02 2026-12-30T20:40Z): GOV.UK transfer of residence pages (ToR1, 12 months abroad, 6 months owned, 12 month resale bar) say nothing on jewellery, bullion or coins, and CBP and Indian rules are already on how-to-declare-gold-at-customs; no primary source settles how relocation relief treats gold. Write only once one does.
- [ ] how-to-buy-gold-during-travel | "buying gold abroad" | receipts, VAT refunds, customs declarations | tools: Dubai vs Home
  Scope (A31 2026-12-09): a short checklist for buying abroad (receipts, marks, rate on the day) that links dubai-gold-vat-refund, how-to-declare-gold-at-customs and the bringing-gold-to pages; no full VAT or customs rules here.
- [x] how-to-buy-gold-in-ghana | "how to buy gold in Ghana" | GoldBod licensing, export rules, scams, testing | tools: Gold price
  Done (A02 2026-12-30T20:40Z): published with GoldBod home page (exclusive rights, 30 Dec approved price), licensing categories and licence registry, trade.gov Ghana scam alert opened; Act 1140 PDF on goldbod.gov.gh is a scan with no text, so section 26 and 28 figures are attributed to the Legalstone summary. Linked from how-to-buy-gold-in-kenya.
- [ ] how-to-sell-gold-by-mail | "mail in gold buyers" | how mail in buyers work, insurance, offers, returns, reviews (no provider named) | tools: Gold Value
  Question (A18 2026-12-10): sellers ask why the buyer weighed their posted gold lighter (eBay UK community thread: 14 g of 9ct posted, 11.8 g reported, 14 g on reweighing elsewhere). Answer it: weigh and photograph before posting, keep the post office weight, check the return terms.
  Held (A20 2027-01-02): the Bing pull for "mail in gold buyers" failed (HTTP 400, worldwide) and returned only "gold buyers" 4 (UK); no Search Console query. Waits for demand (D129).
- [ ] how-to-give-gold-as-a-gift | "gift tax on gold" | gift rules in India, UK and US with sources, records, receipts | tools: Gold Value
  Scope note (A18, 21 Dec): readers ask how to give coins to children or grandchildren at Christmas and what happens to the purchase price (TurboTax community thread, Fidelity UK 9 Dec 2026). Cover: US annual exclusion and carryover basis (irs.gov), UK legal tender coin CGT exemption and inheritance tax gift rules (GOV.UK), India gift rules (incometaxindia.gov.in), each opened that run; keep receipts; never advise timing.
  Source (A18 2026-12-30): US 2027 annual gift exclusion is $20,000 (up from $19,000 in 2026), IRS news release IR-2026-133 of 5 Nov 2026 (irs.gov/newsroom, "irs-releases-tax-inflation-adjustments-for-tax-year-2027"), Rev. Proc. 2026-35; reopen it when writing.
- [ ] how-to-buy-gold-with-a-credit-card | "buy gold with credit card" | card surcharges, cash advance rules, fraud checks, receipts | tools: Gold Value
  Scope (A18 2026-12-15): Search Console shows "can you buy gold on company card" (5 at 11.0). Add a short section on business or company cards (whose name the gold and receipt are in, card rules set by the employer or issuer), and the dealer surcharge (Citi 20 Apr 2026: 3 to 4%) and cash advance coding (WTOP, Apr 2026); state terms only from issuer or dealer pages opened that run.
- [ ] how-to-choose-allocated-or-unallocated-gold | "allocated vs unallocated gold" | ownership, counterparty risk, fees, audits | tools: My Gold Vault
- [ ] how-to-hold-gold-in-a-uk-pension | "gold in a SIPP" | HMRC rules on investment grade bullion, storage, costs | tools: GBP page
- [ ] how-to-buy-gold-from-a-mint | "buy direct from mint" | Royal Mint, RCM, Perth Mint, US Mint programmes | tools: Gold Value
- [ ] how-to-buy-gold-in-ireland | "how to buy gold in Ireland" | VAT exempt investment gold, dealers, CGT | tools: EUR page
- [ ] how-to-buy-gold-in-france | "acheter de l'or en France" (English guide) | dealers, Napoleon coin, tax on precious metals sales with source | tools: EUR page
- [ ] how-to-ship-gold-safely | "how to ship gold" | insured couriers, postal rules on precious metals, packaging, declarations | tools: My Gold Vault
- [ ] how-to-keep-records-of-your-gold | "gold purchase records" | invoices, photos, valuations | tools: My Gold Vault
- [ ] how-to-read-a-gold-price-chart | "gold price chart explained" | axes, time frames, candles, units and currencies (no forecasting) | tools: Gold price
  Scope (A31 2026-12-13): owns "how to read a gold price chart" and "gold price chart explained" (axes, time frames, candles, log scale, units, currency effects). The live gold-price-history-explained keeps only its four-point checklist and will link here; this guide links to it for the actual prices and to /gold-price/usd/ for the live chart. No price figures or history tables here.
- [ ] how-to-buy-gold-on-dhanteras-and-akshaya-tritiya | "Dhanteras gold buying" | festival demand, hallmark and bill checks, coin options, prices | tools: INR page, Jewellery Price
  Timing (A20 2026-12-09): seasonal. A20 moves it up in March 2027 for Akshaya Tritiya (about late April 2027, confirm).

- [x] how-to-invest-in-gold | "how to invest in gold" | six routes compared | tools: Gold Value, Savings Planner
- [x] how-to-buy-physical-gold | "how to buy physical gold" | steps, sellers, premium, invoice, storage | tools: 24K page
- [x] how-to-buy-gold-bars | "how to buy gold bars" | sizes, marks, refiners, premiums | tools: Unit Converter
- [x] how-to-buy-gold-coins | "best gold coins to buy" | bullion coins table, tax points | tools: Gold Value
- [x] how-to-store-gold-safely | "how to store gold at home" | safe, bank box, vault, insurance | tools: My Gold Vault
- [x] gold-etfs-explained | "how to invest in gold ETF" | structure, fees, buying, India | tools: Gold Value
- [x] gold-premium-over-spot | "gold premium over spot" | formula, examples, round trip | tools: Gold Value
- [x] how-to-spot-fake-gold-bars | "fake gold bars" | tungsten, home checks, pro tests | tools: Unit Converter
- [x] how-to-buy-gold-online-safely | "buy gold online safely" | dealers, digital gold, payment, delivery | tools: Gold price
- [x] how-to-start-a-gold-savings-plan | "gold savings plan" | regular buying, routes, costs | tools: Savings Planner
- [x] how-to-sell-gold-coins | "where to sell gold coins" | dealers, buy back prices, proof coins, tax records | tools: Gold Value
- [x] how-to-sell-gold-bars | "sell gold bar" | dealers, refiners, testing, packaging, ID checks | tools: Gold Value, Unit Converter
- [x] how-to-get-the-best-price-selling-gold-jewellery | "best place to sell gold jewellery" | melt value, offers as % of melt, exchange vs cash | tools: Gold Value
- [x] how-to-buy-gold-jewellery-as-an-investment | "is gold jewellery a good investment" | making charges, resale, karat choice (no advice) | tools: Jewellery Price
- [x] how-to-calculate-gold-value-at-home | "how to calculate gold value" | weigh, karat, price per gram, worked examples | tools: Gold Value
- [x] how-to-read-a-gold-assay-card | "gold assay card" | marks, serial, verification apps, tampering | tools: Karat and Purity
- [x] how-to-buy-gold-in-india | "how to buy gold in India" | hallmark, HUID, GST, bill checks, ETFs and EGRs | tools: INR page, Jewellery Price
- [x] how-to-buy-gold-in-bangladesh | "how to buy gold in Bangladesh" | BAJUS rates, vori, VAT, receipts | tools: BDT page, My Gold Vault
- [x] how-to-buy-gold-in-pakistan | "how to buy gold in Pakistan" | tola rates, sarafa, testing, receipts | tools: PKR page
- [x] how-to-buy-gold-in-the-uk | "how to buy gold UK" | VAT exempt investment gold, CGT free coins, dealers | tools: GBP page
- [x] how-to-buy-gold-in-the-usa | "how to buy gold in the US" | dealers, Eagles, sales tax by state, IRS collectibles rule | tools: USD page
- [x] how-to-buy-gold-in-saudi-arabia | "how to buy gold in Saudi Arabia" | 21K, VAT, invoices, investment gold | tools: SAR page
- [x] how-to-buy-gold-in-singapore | "how to buy gold in Singapore" | IPM GST exemption, dealers | tools: SGD page
- [x] how-to-buy-gold-in-malaysia | "how to buy gold Malaysia" | 916 and 999, upah, bank gold accounts | tools: MYR page
- [x] how-to-buy-gold-in-turkey | "how to buy gold in Turkey" | gram altın, çeyrek, bank gold accounts | tools: TRY page
- [x] how-to-buy-gold-in-nigeria | "how to buy gold in Nigeria" | sellers, testing, scams | tools: NGN page
- [x] how-to-buy-gold-in-canada | "how to buy gold in Canada" | Maple Leaf, GST exempt investment gold | tools: CAD page
- [x] how-to-buy-gold-in-australia | "how to buy gold in Australia" | Perth Mint, GST rules for precious metal | tools: AUD page
- [x] how-to-buy-gold-in-germany | "Gold kaufen Deutschland" (English guide) | VAT free, tax free after one year rule with source | tools: EUR page
- [x] how-to-invest-in-gold-with-little-money | "invest in gold with small amount" | small bars, funds, regulated apps, costs | tools: Savings Planner
- [x] how-to-diversify-with-gold | "how much gold in a portfolio" | what studies and institutions say, no personal advice | tools: Gold price
- [x] how-to-track-the-gold-price | "how to track gold price" | spot, alerts, charts, local rates | tools: Alerts, Gold price
- [x] how-to-set-a-gold-price-alert | "gold price alert" | how alerts work, using ours | tools: Alerts
- [x] how-to-insure-gold | "insure gold jewellery and bullion" | home cover limits, specified items, vault cover | tools: My Gold Vault
- [x] how-to-value-inherited-gold | "inherited gold value" | listing items, testing, valuations, tax and probate pointers | tools: My Gold Vault, Gold Value
- [x] how-to-divide-family-gold | "dividing gold inheritance" | weights, karats, valuation, records (no legal advice) | tools: My Gold Vault
- [x] how-to-pay-zakat-on-gold-step-by-step | "how to pay zakat on gold" | weigh, value, nisab, rate, examples | tools: Zakat
- [x] how-to-check-gold-purity-at-home | "check gold purity at home" | what home tests can and cannot show | tools: Karat and Purity
  Skipped (A31 2026-12-08, cannibalisation): covered by the published how-to-tell-if-gold-is-real; add missing home tests there instead.
- [x] how-to-test-gold-with-xrf | "XRF gold test" | how it works, limits, where to get one | tools: Karat and Purity
  Skipped (A31 2026-12-08, cannibalisation): merged into gold-purity-tests-explained in CONTENT_PLAN.md (same query).
- [x] how-to-clean-gold-coins-and-bars | "should I clean gold coins" | why not to, handling | tools: none required, link coins guide
- [x] how-to-buy-gold-for-a-wedding | "buying wedding gold" | budgeting by weight, karat choice, bills | tools: Savings Planner, Jewellery Price
- [x] how-to-exchange-old-gold-for-new | "exchange old gold jewellery" | deductions, testing, comparing offers | tools: Gold Value, Jewellery Price
  Skipped (A31 2026-12-08, cannibalisation): merged into gold-buyback-and-exchange-policies in CONTENT_PLAN.md.
- [x] how-to-avoid-gold-scams | "gold scams" | common schemes, warning signs, reporting | tools: Gold price
- [x] how-to-convert-gold-weight-units | "gold weight conversion" | gram, oz, tola, vori, tael, baht | tools: Unit Converter
  Skipped (A31 2026-12-08, cannibalisation): merged into the units pillar gold-weight-units-around-the-world in CONTENT_PLAN.md.
- [x] how-to-calculate-gold-price-per-tola | "gold price per tola calculation" | method and table | tools: Unit Converter, PKR page
  Skipped (A31 2026-12-09, cannibalisation): covered by how-to-calculate-gold-value-at-home, tola-to-grams and the tola rate method on /gold-price/pkr/.
- [x] how-to-calculate-gold-price-per-vori | "vori gold price calculation" | method, BAJUS context | tools: My Gold Vault, BDT page
  Skipped (A31 2026-12-08, cannibalisation): same query as gold-price-per-vori-calculation in CONTENT_PLAN.md, which keeps it.
- [x] how-to-calculate-jewellery-bill | "jewellery bill calculation" | full worked bills in 4 currencies | tools: Jewellery Price
  Skipped (A31 2026-12-09, cannibalisation): same query as the jewellery pillar how-jewellery-prices-are-calculated, which already has worked bills.
- [x] how-to-buy-10-tola-bars | "buy 10 tola bar" | weight, refiners, where traded | tools: Unit Converter
  Skipped (A31 2026-12-08, cannibalisation): same query as ten-tola-bar-guide in CONTENT_PLAN.md, which keeps it.
- [x] how-to-use-a-gold-loan-responsibly | "gold loan" | loan to value, interest, risks (information only) | tools: Gold Value
  Skipped (A31 2026-12-08, cannibalisation): same query (gold loan) as pawning-gold-explained in CONTENT_PLAN.md, which keeps it.

Added 2026-12-09 by the daily guide writer (40 topics). Price queries stay with the city and currency pages; these target buying, holding, tax and checking intents.
