# Gold Tally International: content plan

The daily writer takes the first five unchecked topics, publishes them, and ticks them here in the same commit.
Order = expected search demand and fit with existing tools. Each guide must link to at least one tool and two other guides.


## Pillar pages (A31, 2026-12-08: write these before anything else)
A pillar covers a whole topic cluster and links to every guide in it (see the cluster list in ops/data/seo-roadmap.md). The hub and every guide in the cluster link up to the pillar automatically once it is published (build/content_guides.py TOPICS).
- [x] gold-karats-explained | "gold karat chart" | 24K to 9K: purity %, fineness marks (999, 916, 875, 750, 585, 417, 375), where each is sold, colour and durability, value per gram of each relative to 24K in one table; link every karat guide and /gold-price/<karat>/ page | tools: Karat and Purity, karat price pages
- [x] gold-weight-units-around-the-world | "gold weight units" | tola, tael, baht, pawn, bhori, mithqal, chi | tools: Unit Converter (units pillar: link every unit guide and the facts page)
- [x] what-moves-the-gold-price | "what affects the price of gold" | US dollar, real interest rates and Fed decisions, central bank buying, ETF flows, inflation, crises, local duty and currency; each driver explained with a sourced past example, no predictions; link the spot price guide, the Gold Market Signal and the daily reports | tools: Gold Market Signal, Live Gold Price

## City pages (high search demand; write these first)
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
- [ ] gold-rate-in-riyadh-today | "gold price in Riyadh today" | 21K per gram, VAT, markets | tools: SAR page
- [ ] gold-rate-in-jeddah-today | "gold price in Jeddah today" | 21K per gram, Balad souk, VAT | tools: SAR page
- [ ] gold-rate-in-doha-today | "gold rate in Doha today" | rates, Gold Souq, no VAT status with source | tools: QAR page
  Retargeted (A31 2026-12-08): the country query belongs to /gold-price/qar/; this page targets the city and the Gold Souq.
- [x] gold-rate-in-kuwait-today | "gold rate in Kuwait today" | rates per gram, Mubarakiya | tools: KWD page
  Skipped (A31 2026-12-08, cannibalisation): the currency price page /gold-price/kwd/ owns this query; country detail goes into that page (task to A32).
- [ ] gold-rate-in-muscat-today | "gold rate in Muscat today" | rates, Muttrah souq, VAT | tools: OMR page
  Retargeted (A31 2026-12-08): the country query belongs to /gold-price/omr/; this page targets the city and Muttrah souq.
- [x] gold-rate-in-bahrain-today | "gold rate in Bahrain today" | rates, Gold City, VAT | tools: BHD page
  Skipped (A31 2026-12-08, cannibalisation): the currency price page /gold-price/bhd/ owns this query; country detail goes into that page (task to A32).
- [ ] gold-price-in-istanbul-today | "Grand Bazaar gold price" | Grand Bazaar, çeyrek, bank gold | tools: TRY page
  Retargeted (A31 2026-12-08): gram altın belongs to gram-gold-turkey; this page targets Istanbul and the Grand Bazaar.
- [ ] gold-price-in-cairo-today | "gold price in Cairo today" | Sagha market, workmanship fees | tools: EGP page
  Retargeted (A31 2026-12-08): the 21K Egypt query belongs to /gold-price/egp/ and 21k-gold-explained; this page targets Cairo and Sagha.
- [ ] gold-price-in-kuala-lumpur-today | "gold price in Kuala Lumpur today" | 916 and 999, upah | tools: MYR page
  Retargeted (A31 2026-12-08): 916 Malaysia queries belong to /gold-price/myr/; this page targets Kuala Lumpur.
- [ ] gold-price-in-lagos-today | "gold price in Lagos" | buyers, testing, scams | tools: NGN page

## General topics

- [x] how-to-buy-gold-in-dubai | "buy gold in Dubai" | Gold Souk, daily rates, making charges per gram, VAT and tourist refund, invoices | tools: Dubai vs Home, Jewellery Price
- [x] what-is-916-gold | "916 gold meaning" | 22K, BIS 22K916, Gulf stamps, value per gram | tools: Karat and Purity
- [x] 21k-gold-explained | "21k gold" | 87.5%, Saudi and Egypt, Saudi gold in the Philippines | tools: Karat and Purity, 21K price page
- [x] gold-making-charges-explained | "making charges on gold" | percentage vs per gram vs flat, wastage, how to compare | tools: Jewellery Price
- [x] check-bis-hallmark-huid | "HUID check" | BIS logo, purity grade, six digit HUID, BIS Care app | tools: Karat and Purity
- [ ] ten-tola-bar-guide | "10 tola gold bar" | 116.638 g, 999.9, where traded, premium over spot | tools: Unit Converter
- [x] gold-bar-sizes-explained | "gold bar sizes" | 1 g to 1 kg, tola bars, tael bars, LBMA 400 oz | tools: Unit Converter
  Skipped: covered by how-to-buy-gold-bars.
- [x] gold-coins-guide | "best known gold coins" | Krugerrand, Maple Leaf, Britannia, Eagle, Sovereign, Centenario, fine gold content table | tools: Gold Value Calculator
  Skipped: covered by how-to-buy-gold-coins.
- [ ] white-gold-vs-yellow-gold | "white gold vs yellow gold" | alloys, rhodium plating, value by karat | tools: Karat and Purity
- [ ] rose-gold-explained | "what is rose gold" | copper alloy, karats, value | tools: Karat and Purity
- [ ] carat-vs-karat | "carat vs karat" | purity vs gemstone weight | tools: Karat and Purity
- [x] how-to-calculate-gold-price-per-gram | "gold price per gram calculation" | spot, FX, purity, worked examples in 3 currencies | tools: Live Gold Price
  Skipped (A31 2026-12-09, cannibalisation): how-to-calculate-gold-value-at-home (3,900 words) already shows ounce to gram, currency and purity steps with worked examples.
- [ ] pennyweight-explained | "pennyweight to grams" | 1.555 g, US buyers, conversion table | tools: Unit Converter
- [ ] sovereign-coin-and-pawn | "sovereign gold weight" | UK sovereign 7.98 g, Sri Lanka pawn 8 g | tools: Unit Converter
  Scope (A31 2026-12-09): weights and purity only (units page); buying, premiums and tax belong to how-to-buy-gold-sovereigns. Link each other.
- [ ] selling-gold-in-dubai | "sell gold in Dubai" | buyers, deductions, ID, receipts | tools: Gold Value Calculator
- [ ] gold-buyback-and-exchange-policies | "gold buyback policy" | deductions, exchange vs cash, questions to ask | tools: Jewellery Price
- [ ] pawning-gold-explained | "gold loan" | loan to value on gold content, risks, comparing offers (information only) | tools: Gold Value Calculator
- [x] how-gold-is-priced-in-india | "gold rate India calculation" | per 10 g, customs duty, GST, city differences | tools: Dubai vs Home, INR page
  Skipped (A31 2026-12-09, cannibalisation): /gold-price/inr/ owns how the India rate is built (customs duty, GST, per 10 g); fold missing facts into its country section (A32 task).
- [ ] chuk-kam-gold | "chuk kam gold" | 999 jewellery in Hong Kong and China, tael | tools: Unit Converter
- [ ] thai-gold-baht-weight | "Thai gold baht weight" | 96.5%, 15.244 g, Gold Traders Association | tools: Unit Converter
- [x] gram-gold-turkey | "gram altın" | gram bars, çeyrek, 22 ayar | tools: TRY page
  Skipped (A31 2026-12-09, cannibalisation): /gold-price/try/ owns "gram altın" (A32 market map); gram bar and çeyrek facts go into its country section (A32 task).
- [ ] egyptian-gold-pound | "Egyptian gold pound" | 8 g of 21K, value | tools: EGP page
- [ ] zakat-on-silver | "zakat on silver" | 595 g nisab, 2.5%, worked example | tools: Zakat on Gold
- [ ] how-to-clean-gold-jewellery | "clean gold jewellery" | safe methods, what to avoid with stones | tools: none required, link hallmark guide
- [ ] gold-purity-tests-explained | "gold purity test" | XRF, acid, electronic testers, fire assay | tools: Karat and Purity
  Scope (A31 2026-12-09): how each method measures karat and how accurate it is; the real or fake home tests stay on the pillar how-to-tell-if-gold-is-real. Link up to it.
  Retargeted (A31 2026-12-08): one page for all test methods including XRF; the how-to XRF guide was merged into it.
- [x] digital-gold-explained | "digital gold" | how it works, storage, fees, questions to ask (no advice) | tools: Gold Savings Planner
  Skipped: covered by how-to-buy-gold-online-safely and gold-etfs-explained.
- [ ] lbma-gold-price-explained | "LBMA gold price" | auctions, benchmark, spot vs fix | tools: Live Gold Price
- [ ] mithqal-to-grams | "mithqal to grams" | 4.25 g in the zakat calculation, regional variants with their sources | tools: Unit Converter, Zakat
- [x] buying-gold-for-a-wedding | "bridal gold budget" | sets by karat, making charges, planning with the savings tool (no advice) | tools: Gold Savings Planner, Jewellery Price
  Skipped (A31 2026-12-08, cannibalisation): same query as how-to-buy-gold-for-a-wedding in GUIDES_PLAN.md, which keeps it.
- [ ] vori-to-gram | "1 vori gold in gram" | 11.664 g, ana, rati, point, conversion table, how Bangladeshi shops weigh | tools: Unit Converter, My Gold Vault, BDT page
  Scope (A31 2026-12-09): also carries the tola and vori comparison table (tola-vs-vori skipped).
- [x] bajus-gold-price-explained | "BAJUS gold price" | who sets it, how often, karat grades, traditional gold, deductions on exchange and sale | tools: My Gold Vault, BDT page
  Skipped (A31 2026-12-09, cannibalisation): the Dhaka page already targets BAJUS rates and /gold-price/bdt/ will own the national BAJUS rate (A32 task); how BAJUS sets prices goes into A27's BAJUS rate history page.
- [x] gold-price-per-vori-calculation | "22 carat gold price per vori" | per gram to per vori, making charge, VAT in Bangladesh with source | tools: Jewellery Price, My Gold Vault
  Skipped (A31 2026-12-09, cannibalisation): "22 carat gold price per vori" is a today's-rate query owned by /gold-price/bdt/ and the Dhaka page; the per gram to per vori method goes on /gold-price/bdt/ (A32 task).
- [ ] selling-gold-in-bangladesh | "sell gold in Bangladesh" | exchange vs cash deductions, receipts, hallmark, what shops check | tools: My Gold Vault
- [ ] traditional-gold-bangladesh | "sanaton gold" | what traditional gold is, purity, why it is priced lower | tools: Karat and Purity, My Gold Vault
- [x] gold-price-in-pakistan-explained | "gold rate in Pakistan per tola" | sarafa associations, per tola and 10 g, 24K and 22K | tools: PKR page, Unit Converter
  Skipped (A31 2026-12-08, cannibalisation): the currency price page /gold-price/pkr/ owns this query; country detail goes into that page (task to A32).
- [x] tola-vs-vori | "tola and vori difference" | both units, where each is used, table | tools: Unit Converter
  Skipped (A31 2026-12-09, cannibalisation): vori-to-gram must include a short tola and vori comparison table; tola-to-grams owns the tola query.
- [ ] masha-and-ratti | "masha to gram" | 0.972 g and 0.1215 g, table, where used | tools: Unit Converter
- [x] gold-price-saudi-arabia-explained | "gold price in Saudi Arabia 21k" | per gram in SAR, 21K and 18K, VAT on gold in KSA with source | tools: SAR page, 21K page
  Skipped (A31 2026-12-08, cannibalisation): the currency price page /gold-price/sar/ owns this query; country detail goes into that page (task to A32).
- [x] buying-gold-in-saudi-arabia | "buy gold in Saudi Arabia" | markets, making charges, invoices, VAT | tools: Jewellery Price, Dubai vs Home
  Skipped (A31 2026-12-08, cannibalisation): duplicate of the published how-to-buy-gold-in-saudi-arabia.
  Note: overlaps the how-to guide how-to-buy-gold-in-saudi-arabia (published 2026-12-08); skip or refocus.
- [x] gold-price-kuwait-qatar-oman-bahrain | "gold price in Kuwait per gram" | Gulf currencies, karats sold, VAT status by country with sources | tools: KWD, QAR, OMR, BHD pages
  Skipped (A31 2026-12-08, cannibalisation): the KWD, QAR, OMR and BHD price pages own these queries.
- [ ] dubai-gold-customs-allowance | "how much gold can I take from Dubai" | allowances for main destination countries with official sources, declaring | tools: Dubai vs Home
- [ ] dubai-gold-vat-refund | "VAT refund on gold Dubai" | 5% VAT, tourist refund scheme, what is refunded on gold and making charges | tools: Dubai vs Home, Jewellery Price
- [ ] bringing-gold-to-india-from-abroad | "gold allowance India customs" | baggage rules with CBIC source, duty, declaring | tools: Dubai vs Home, INR page
- [ ] bringing-gold-to-bangladesh | "gold allowance Bangladesh airport" | baggage rules with official source, duty per bhori | tools: Dubai vs Home, BDT page
- [ ] bringing-gold-to-pakistan | "gold allowance Pakistan airport" | baggage rules with official source | tools: Dubai vs Home, PKR page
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
- [ ] uk-hallmarks-explained | "UK gold hallmark" | four assay offices, fineness marks, date letters | tools: Karat and Purity
- [ ] us-gold-jewellery-marks | "14K stamp meaning" | 10K minimum, FTC rules, 14KP, GF, GP | tools: Karat and Purity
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
- [ ] 10k-gold-worth | "is 10k gold worth anything" | 41.7%, value table, durability | tools: 10K page
- [ ] 9k-gold-explained | "9ct gold" | 37.5%, UK and Australia, value | tools: 9K page
- [ ] how-much-is-a-gold-ring-worth | "how much is a gold ring worth" | weigh, karat, stones, worked table | tools: Gold Value Calculator
- [ ] how-much-is-a-gold-bangle-worth | "gold bangle price" | hollow vs solid, karat, making | tools: Jewellery Price
- [ ] gold-necklace-weight-guide | "gold necklace weight" | typical weights by style, how to weigh at home | tools: Gold Value Calculator
- [ ] weighing-gold-at-home | "how to weigh gold at home" | scales, accuracy, units | tools: Unit Converter
- [ ] scrap-gold-explained | "scrap gold price" | what counts as scrap, refiner deductions, mixed karats | tools: Gold Value Calculator
- [ ] dental-gold-value | "dental gold value" | typical alloys, testing, buyers | tools: Gold Value Calculator
- [ ] gold-vs-gold-plated-marks | "GP stamp on jewelry" | GP, GEP, HGE, RGP, 1/20 GF | tools: Karat and Purity
- [ ] magnet-test-for-gold | "does gold stick to a magnet" | what the test shows and does not | tools: Karat and Purity
  Scope (A31 2026-12-09): one test in depth (which metals react, what it cannot show); link up to how-to-tell-if-gold-is-real, do not repeat its other tests.
- [ ] gold-price-history-explained | "gold price history" | long-run chart reading, major events, no predictions | tools: Live Gold Price
- [ ] why-gold-prices-differ-by-country | "why is gold cheaper in some countries" | duty, tax, FX, making, premiums | tools: Dubai vs Home
