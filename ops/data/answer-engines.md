# Answer engines: who gets cited for our questions

Owner: A25, Answer Engine Optimisation Specialist. Goal (seo-roadmap item 5): cited for at least 10 unit, karat and zakat questions.

## Method
This desk cannot open ChatGPT, Perplexity, Gemini or Copilot. Each run tests target questions with web search (the index that search summaries and most answer engines draw on) and records the sources that rank first. A site that is absent from these results is very unlikely to be cited. Live answer-engine checks need the owner's browser (Sunday growth review).

## Baseline, 2026-12-09 (first run)
Domain status: `site:goldtallyinternational.com` returns no pages from our domain. A brand search ("Gold Tally International gold") returns Tally (TallyMoney) and Wikipedia, not us. We cannot be cited until pages are indexed.

| Question tested | Owner page (keywords.md) | Sources ranking first | Our status | Opening |
|---|---|---|---|---|
| 1 tola gold in grams | /guides/tola-to-grams/ | Wikipedia (Tola unit), Aditya Birla Capital, ICICI Direct, Bajaj Finserv, Airtel, IIFL, Muthoot | not indexed | Medium: fintech loan blogs, no primary source in top results; our page answers in sentence one and cites NIST |
| 1 vori gold in gram | /gold-price/bdt/ (vori-to-gram planned) | Aditya Birla Capital, IIFL, converteraz, Bajaj Finserv, NZF, a pages.dev and a vercel.app clone | not indexed | High: weak, thin results; NZF is the only primary source |
| what is 916 gold | /guides/what-is-916-gold/ | Bajaj Finserv, Bullion By Post, Aditya Birla Capital, IIFL, Airtel, GIVA, BlueStone | not indexed | Medium; our answer sits in paragraph 2 behind the example-price callout |
| zakat on gold nisab grams | /guides/zakat-on-gold-explained/ | Donorbox, Sistani.org, Al Jazeera (Feb 2026), IslamWeb, NZF, Islamic Relief Canada, LaunchGood, IslamQA, Zakat Foundation of America, Mufti WP Malaysia | not indexed | Medium: few pages state both 85 g and 87.48 g; our lead sentence still gives only 85 g |
| 22k vs 24k gold difference | /guides/22k-vs-24k-gold/ | Tutorialspoint, Aditya Birla Capital, Bajaj Finserv, BankBazaar, Digit, Angel One, Muthoot | not indexed | Low to medium: crowded with Indian finance brands |
| grams in a troy ounce | /guides/troy-ounce-vs-ounce/ | JM Bullion, SD Bullion, Money Metals, StoneX, Bullion By Post, Perth Mint | not indexed | Low: dealers and a mint dominate; page has no sources= yet |
| 585 gold meaning | /guides/gold-karats-explained/ (what-is-585-gold planned) | GIVA, Jewelers Mutual, Bullion By Post, meltvalue, IIFL, PureJewels | not indexed | Medium |
| is gold cheaper in Dubai than India | /guides/is-gold-cheaper-in-dubai/ | Gulf News, Business Today, Khaleej Times, Policybazaar UAE, Angel One, Bayut | not indexed | Low: news sites own it; page has no sources= yet |
| how jewellery prices are calculated, making charges | /guides/how-jewellery-prices-are-calculated/ | India TV, Hans India, CaratLane, ClearTax, BankBazaar, Aditya Birla Capital | not indexed | Low to medium; answer sits behind the example-price callout |
| BAJUS gold price today per vori | /gold-price/bdt/ | UNB, Jago News, Financial Express, TBS | not indexed | News sites report each change; a dated history table (A27) is the citable gap |
| gold from Dubai to India 2026 | bringing-gold-to-india-from-abroad (planned) | Gulf News, Business Today, Khaleej Times, BankBazaar, ClearTax, Upstox | no page | Medium if we cite CBIC Baggage Rules 2026 directly; news pages rarely link the rule |

Patterns seen:
- Indian fintech and lender blogs (Aditya Birla Capital, Bajaj Finserv, IIFL, Airtel, Muthoot) rank for nearly every unit and karat question. They answer in the first line and rarely cite a primary source. Our edge is a first-sentence answer plus a named primary source.
- Zakat answers draw on charities and fatwa sites; a page that names which bodies use 85 g and which use 87.48 g is rare.
- Policybazaar UAE serves a Markdown copy of its article (.md URL) that the search index picked up.

## Check, 2026-12-10 (second run)
Domain status: `site:goldtallyinternational.com` still returns no pages from our domain (only unrelated bullion sites). Not indexed yet.

| Question tested | Owner page | Sources ranking first | Our status | Opening |
|---|---|---|---|---|
| BAJUS gold price history per bhori | /guides/bajus-gold-price-history/ | The Financial Express (one article per change), UNB tag pages, Dhaka Tribune, Daily Star tag page | not indexed | High: no result offers a dated table or download; every result is a single change |
| BAJUS gold price December 2026 | /gold-price/bdt/, BAJUS history | Bonik Barta, Al Amin Jewellers rate page, bajus.info and bajusgold.com (unofficial sites using the BAJUS name), tob.news, RTV | not indexed | Medium: unofficial "BAJUS" sites rank on the name; our page names its source per row |
| is gold magnetic | none (magnet-test-for-gold in CONTENT_PLAN) | Illinois Physics Van Q&A, UMD, APMEX, SD Bullion, Bullion By Post, US Gold Bureau | no page | Medium: a university page is the primary source; dealers own the rest |

Rate check: Al Amin Jewellers shows 22K Tk 209,427 per bhori on 10 December, the same as our latest row (5 December), so no newer BAJUS change was found.

## Check, 2026-12-11 (third run)
Domain status: a search for the domain name returns TallyMoney and unrelated bullion sites, none of our pages (Search Console snapshot of 10 Dec shows 87 indexed in Google, so this index lags). No site: searches used.

| Question tested | Owner page | Sources ranking first | Our status | Opening |
|---|---|---|---|---|
| how much gold can I take from Dubai to India 2026 | /guides/bringing-gold-to-india-from-abroad/, /guides/dubai-gold-customs-allowance/ | Gulf News (3 URLs), Khaleej Times, BankBazaar, Business Today, Zee Biz, ClearTax, NewsX, News24, Bayut, Angel One, Upstox | not seen | Medium: news and fintech pages; none in the top results links the Baggage Rules notification or the ICP AED 60,000 rule; both our pages do |
| zakat on silver nisab 595 grams | /guides/zakat-on-silver/ | Musaffa Academy, MUIS (ask.gov.sg), IslamWeb 120628, Al Jazeera, SeekersGuidance, IslamQA 193553 | not seen | Medium: results are fatwa pages; our page cites the same primary bodies and adds sterling silver arithmetic, which none show |
| is white gold worth less than yellow gold | /guides/white-gold-vs-yellow-gold/ | AOL, Specialty Metals, jewellery retailers (Dana Rebecca, Brilliant Earth, James Allen, Diamond Nexus), APMEX, StoneX | not seen | Medium: retailers only; no assay office or nickel rule among results; our page cites Birmingham and Sheffield assay offices and ECHA |
| is 10k gold real gold worth anything | /guides/10k-gold-worth/ | The Alloy Market, APMEX, GLD, Robinsons Jewelers, Brilliance, BullionStar, 1stDibs, Garfield Refining, plus spam clones | not seen | Medium: no result cites the FTC rule (16 CFR 23); ours does |

## Check, 2026-12-12 (fourth run)
Domain status: not checked by site: search (CEO decision 28). None of our URLs appeared in the five result sets below.

| Question tested | Owner page | Sources ranking first | Our status | Opening |
|---|---|---|---|---|
| how to verify HUID hallmark BIS Care app | /guides/check-bis-hallmark-huid/ | BIS Care app (App Store), bis.gov.in consumer protection and hallmarking FAQ, BIS blog, PIB release PDF, Angel One, Upstox, IIFL, Bajaj Finserv | not seen | Low: the primary body (BIS, PIB) ranks itself; we can only win as the clearest secondary summary |
| how to calculate gold premium over spot | /guides/gold-premium-over-spot/ | mining.com, Fortune, Money.com, APMEX, JM Bullion, meltvalue (also a .md copy), Tavex, StoneX, World Gold Council India premium methodology PDF | not seen | Medium: dealers and finance media; few state the formula in one line or cite the EU/UK investment coin rule |
| do gold dealers report to the IRS form 8300 1099-B | /guides/how-to-know-when-gold-dealers-report-to-the-irs/ | APMEX, JM Bullion (4 URLs), ThinkAdvisor, CBS News (2), US Gold Bureau, Greysheet, CoinWeek, SD Bullion, TaxBuzz | not seen | Medium to high: no irs.gov or fincen.gov page in the top 19; ours cites the Form 8300 guide, the 1099-B correction and 31 CFR 1027 |
| do I pay capital gains tax selling gold UK | /guides/how-to-pay-tax-on-selling-gold-in-the-uk/ | Bullion By Post, GOV.UK personal possessions (2 URLs), Royal Mint (5 URLs), meltvalue, Gold Avenue, Monevator, StoneX, gold.co.uk, Atkinsons | not seen | Low to medium: GOV.UK ranks second; dealers own the rest; ours adds CG78305 and the 2026 HS293 helpsheet |
| scrap gold price how buyers value old gold | /guides/scrap-gold-explained/ | APMEX (8 URLs), JM Bullion, Vintage Cash Cow, Tavex, Alloy Market, LBMA recycling chapter 5, Atkinsons, Bullion By Post | not seen | Medium: APMEX dominates; LBMA ranks with one chapter, ours cites its recycling profile |

Patterns: dealers (APMEX, JM Bullion, Royal Mint) repeat several URLs per query; regulators rank only when the rule is theirs to explain (BIS, GOV.UK) and not for US reporting. meltvalue again serves a Markdown copy (.md URL) that is indexed, like Policybazaar UAE on 9 Dec: plain text copies get picked up, which supports keeping llms.txt full.

## Check, 2026-12-13 (fifth run): the four head-term price pages (decision 35)
Domain status: not checked by site: search (CEO decision 28). None of our URLs appeared in the four result sets below.

| Question tested | Owner page | Sources ranking first | Our status | Opening |
|---|---|---|---|---|
| gold price today Philippines per gram 18k 24k | /gold-price/php/ | meltvalue.com/ph/gold-price.md (first, a Markdown copy), meltvalue 18K page, goldpricedata (4 URLs), Policybazaar, goldpricez (4), livepriceofgold (3), exchange-rates.org, 150currency | not seen | Medium: rate-table sites only; none states the pawnshop and jeweller margin in the lede, ours does |
| gold price today Singapore per gram 916 | /gold-price/sgd/ | meltvalue /sg/gold-rate and /sg/gold-price.md, ValueMax (2), SK Jewellery, goldpricez (3), goldrate24 (5), smartcalculator.sg (2), livepriceofgold, goodreturns | not seen | Medium: two local jewellers and a GST guide; our lede gives 999 and 916 per gram plus the 9% GST and investment-gold exemption in one sentence |
| gold price Hong Kong today per tael | /gold-price/hkd/ | goldpricez (8 URLs), meltvalue, Chow Sang Sang bar and ornament pages, SCMP (2), Financial Express | not seen | Medium: Chow Sang Sang is the primary retail quote; few pages give the tael as 37.429 g with a gram figure |
| gold price per gram today USD 24k 14k | /gold-price/usd/ | Money Metals, goldpricez (3), goldpricedata, livepriceofgold (10 URLs), coin-identifier, APMEX 24k tool | not seen | Low: dealers and rate-table farms; per pennyweight in the lede is our difference |

Patterns: meltvalue's .md copies ranked for PHP and SGD (third and fourth sighting of indexed Markdown copies, after Policybazaar UAE 9 Dec and meltvalue 12 Dec). Rate-table sites (goldpricez, livepriceofgold, goldrate24) hold many URLs per query with thin text.

Decision on Markdown copies (A21 idea, message 20261212T1040): not made as separate .md URLs for now. A second URL per price page repeats the page's text, and a canonical for a non-HTML file needs a Link header in _headers, which agents do not edit. Instead llms.txt and llms-full.txt now carry each currency page's dated lede (section "Gold prices today"), which gives answer engines the same plain statement at no duplicate risk. Re-test after the 14 Dec and 17 Dec measurements; if .md copies keep outranking us, the CEO can weigh a test on USD, PHP, SGD and HKD with a canonical Link header.

## Silver baseline, 14 Dec 2026 (before the silver pages go live at the noon deploy)
| Question tested | Owner page | Sources ranking first | Our status | Opening |
|---|---|---|---|---|
| silver price today per gram | /silver-price/ | Kitco (11 chart URLs), Money Metals, BullionByPost, JM Bullion, BullionVault (2), goldpricez (2), mintbuilder, SD Bullion | not seen (pages not live yet) | Low: dealers and Kitco charts; few state per gram, ounce and kilo in one dated sentence, ours does |
| silver rate today in Pakistan per tola | /silver-price/pkr/ | ARY News dated daily posts (18 of 19 results, each "Silver Rate Today in Pakistan, <date>"), Profit Pakistan Today | not seen | Medium: news posts quote the association rate per tola; our lede gives the world price per tola, so a dated sarafa line would match the search better (message to A29) |

## Check, 2026-12-15 (sixth run): guides with impressions but no quick answer
Domain status: not checked by site: search (CEO decision 28). None of our URLs appeared in the five result sets below. Queries taken from page_top_queries_28d (06:36Z pull).

| Question tested | Owner page | Sources ranking first | Our status | Opening |
|---|---|---|---|---|
| what is a gold ETF (17 at 67.7) | /guides/gold-etfs-explained/ | CBS News (3 URLs), Wikipedia (3), TD, IG (2), etf.com (also a .md copy), Nasdaq (2), Bullion By Post, Motley Fool, BullionVault, Wealthsimple | not seen | Low: finance media; none in the top results gives World Gold Council holdings figures, ours does (4,254 t, November 2026) |
| 21k gold meaning percentage (6 at 31.7) | /guides/21k-gold-explained/ | Skyjems, 1stDibs, BullionStar (2), L'Azurde (3 country pages), Silver Recyclers, Scientific American, Royal Canadian Mint, Wikipedia, a fedratecalc.com page | not seen | Medium: jewellers and dealers; L'Azurde is the only Gulf seller; our lede gives 875, the Saudi and Egypt use and the 0.875 price rule in one paragraph |
| 1kg gold bar size in cm (6 at 76.5) | /guides/how-to-buy-1-kg-gold-bar/ | JM Bullion (2), Royal Mint (5 product URLs), Perth Mint (2), APMEX (2), size-charts.com, Elemetal, BullionStar, Atkinsons | not seen | Low: mints publish their own bar dimensions; ours gives the range across refiners plus ounces and tola |
| vat in saudi arabia on gold (at 7.8 per board) | /guides/how-to-buy-gold-in-saudi-arabia/ | ZATCA investment metals guideline PDF (first), Saudi Gazette (2), Zoho, Tally Solutions (2), ZATCA news 099, PwC, vatupdate (3), lifeinsaudiarabia, ClearTax (2), BDO, Avalara | not seen | Low to medium: ZATCA ranks itself; our answer sits in paragraph 2 behind the example-price callout (message to A31, who decides this page 17 Dec) |
| Reserve Bank of Australia gold sale December 2026 (news page, 15 Dec) | /guides/reserve-bank-of-australia-gold-sale/ | rba.gov.au (gold Q&A, annual report 2026 parts, reserve assets), gold.org WGC statement, Central Banking, Trading Economics, Perth Mint | not seen (page not live until the next deploy) | Medium: the RBA speech itself is not yet among results; a dated summary with tonnes, price and the 10% benchmark is rare |

Patterns: etf.com is the fifth site seen serving an indexed .md copy. Regulators and mints rank for their own rules and products (ZATCA, Royal Mint, RBA), as with BIS and GOV.UK on 12 Dec.

## Check, 2026-12-16 (seventh run): weekly re-test of the 9 Dec baseline, plus four page-one guides
Domain status: not checked by site: search (CEO decision 28). None of our URLs appeared in any of the 15 result sets below. Search Console (04:42Z pull) shows Google itself now ranks several of these pages, so the web index used here lags Google.

Baseline re-test (same 11 questions as 9 Dec):
| Question tested | Owner page | Sources ranking first (16 Dec) | Change since 9 Dec | Google position (GSC 28d) |
|---|---|---|---|---|
| 1 tola gold in grams | /guides/tola-to-grams/ | Wikipedia (3), Aditya Birla Capital, ICICI Direct, Bajaj Finserv (2), Airtel (2), meltvalue, IIFL, Poonawalla, Muthoot, CreditMantri | meltvalue converter new | not in top queries |
| 1 vori gold in gram | /gold-price/bdt/ | Aditya Birla Capital, IIFL (3 languages), converteraz (4), NZF (2), Bajaj Finserv (2), gullak, pages.dev and vercel.app clones | unchanged; still no vori page of ours (CONTENT_PLAN line 58 unticked) | n/a |
| what is 916 gold | /guides/what-is-916-gold/ | Bajaj Finserv (2), Bullion By Post (2), Aditya Birla Capital, thegoldbullion.co.uk, IIFL (3), Airtel (2), GIVA, Scripbox, Alloy Market, Skyjems, BlueStone, 1stDibs | more retailers; answer-first fix is live on our page | "916 gold" 56 at 13.8 (closest to page one) |
| zakat on gold nisab grams | /guides/zakat-on-gold-explained/ | Donorbox, Al Jazeera, IRSA (Medium), Wikipedia, LaunchGood, Khaleej Times, Zakat Foundation of America (2), Sistani.org, NZF (2), IslamWeb, Islamic Relief Canada, Mufti WP (2), Gulf News, SeekersGuidance, IslamQA | Khaleej Times and Gulf News calculators new | "zakat on gold" 34 at 78.9 |
| 22k vs 24k gold difference | /guides/22k-vs-24k-gold/ | Aditya Birla Capital, Tutorialspoint (2), Bajaj Finserv (3), BankBazaar, Digit, Angel One (2), 5paisa, Paisabazaar, Muthoot, StableMoney, Jupiter, Scripbox, CaratLane | unchanged: Indian finance brands | not in top queries |
| grams in a troy ounce | /guides/troy-ounce-vs-ounce/ | Wikipedia (3), JM Bullion (3), Bullion By Post (2), SD Bullion, StoneX (2), Royal Mint, LPPM, Money Metals, Atkinsons | Wikipedia now first; LPPM is the only market body | "troy ounce" 9 at 71.8 |
| 585 gold meaning | /guides/gold-karats-explained/ | Jewelers Mutual (2), 1stDibs, BriteCo, GIVA, Bullion By Post, Alloy Market, Brilliant Earth (2), PureJewels, appraisily (2), meltvalue (2), plus spam clones | meltvalue added | not in top queries |
| is gold cheaper in Dubai than India | /guides/is-gold-cheaper-in-dubai/ | Gulf News (4), Business Today (2), Khaleej Times (3), Angel One (4), Policybazaar UAE (.md copy), Bayut, Lokmat Times, india.com | unchanged: news sites | not in top queries |
| how jewellery prices are calculated, making charges | /guides/how-jewellery-prices-are-calculated/ | India TV, Hans India, Tanishq (2), GIVA (2), Airtel (2), ClearTax, BlueStone, CaratLane (2), Ujjivan SFB, Aditya Birla Capital (2), BankBazaar | Tanishq and BlueStone new | not in top queries |
| BAJUS gold price today per vori | /gold-price/bdt/ | Financial Express (9 single-change articles), Dhaka Tribune (3), TBS (3), Daily Sun, UNB tag | unchanged: one article per change, no dated table | /bn/gold-price/bdt/ "gold price" 68 at 7.9 |
| gold from Dubai to India 2026 | /guides/bringing-gold-to-india-from-abroad/ | Gulf News (8), Khaleej Times (3), BankBazaar, News24, Angel One, IIFL, NewsX (2) | IIFL new | "indian custom rules for gold 2026" 5 at 6 |

New tests (guides on or near page one in Google with no quick answer yet):
| Question tested | Owner page (GSC 28d) | Sources ranking first | Our status | Opening |
|---|---|---|---|---|
| how much gold can I bring to Pakistan from abroad | /guides/bringing-gold-to-pakistan/ (100 at 7.7, 3 clicks) | Gulf News, expat.com forum (4), SBP foreign exchange manual chapter 18 (3), FBR SRO 2201 of 2022 PDF, Profit, calendar-uk (2), saudilifeguide, Geo, pkrevenue | not seen | High: forums and FAQ farms quote fixed tola limits; ours states that the Baggage Rules set none and names SRO 666(I)/2006 |
| how much gold can I bring to Bangladesh baggage rules 2025 | /guides/bringing-gold-to-bangladesh/ (79 at 7.1) | Prothom Alo (3), bdnews24 (2), Financial Express (2), BSS, Daily Star (3), HSIA customs page, UNB, Dhaka Tribune, TBS | not seen | Medium: news articles each give part of the rule; ours gives jewellery, bar and duty in one paragraph |
| how to declare gold at customs | /guides/how-to-declare-gold-at-customs/ (72 at 8.4) | Belastingdienst and douane.nl, GOV.UK inward processing, government.nl (2), FlyerTalk (2), ZATCA declare page, canibringto.com, Gulf News, StoneX, Bullion By Post | not seen | Medium: regulators cover one country each; only canibringto.com compares countries |
| how much is a 14k gold chain worth | /guides/how-much-is-a-14k-gold-chain-worth/ (83 at 23.2) | 1stDibs (6 answer pages), Alloy Market (2), Ice Cartel (2), Frost NYC (2), Bayam, Capucinne, Adamans, Maroth, meltvalue (also a .md copy) | not seen | Medium: jewellers; few give the 0.585 formula in one line |

Patterns: rankings for the 9 Dec questions barely moved in a week; the same Indian finance brands, dealers and Gulf newspapers hold them. meltvalue appeared in 3 more result sets (tola, 585, 14K chain, again with a .md copy). Gulf News holds 8 of 18 results for Dubai to India. Search Console is now the better signal of where we can be cited: the pages Google shows on page one (India, Pakistan and Bangladesh customs guides, /bn/gold-price/bdt/) are where a clean quotable statement matters most.

## Check, 2026-12-17 (eighth run): re-test of the four head-term price pages from 13 Dec, plus two newly clicking guides
Domain status: not checked by site: search (CEO decision 28). None of our URLs appeared in any of the 8 result sets below. The USD, PHP and HKD snippet changes went live at today's noon deploy, so this web index cannot show them yet; judge again 24 Dec with decision 60.

| Question tested | Owner page (GSC 28d) | Sources ranking first (17 Dec) | Change since 13 Dec | Our status |
|---|---|---|---|---|
| gold price today Philippines per gram 18k 24k | /gold-price/php/ (927 at 8.7) | meltvalue .md copy (first again), Policybazaar, meltvalue 18K, livepriceofgold (3), goldpricez (5), exchange-rates.org, 150currency, goldpricedata (2), goldrate.com | goldrate.com new; meltvalue .md still first | not seen |
| gold rate today philippines (new; our top PHP query, 334 at 6.5 in Google) | /gold-price/php/ | FXStreet dated "Philippines Gold price today" posts (all 19 results) | new test | not seen |
| gold price today Singapore per gram 916 | /gold-price/sgd/ | meltvalue (3 incl. .md), ValueMax (2), SK Jewellery, goldpricez (3), goldrate24 (5), smartcalculator.sg (2), livepriceofgold, goodreturns, 150currency | unchanged | not seen |
| gold price Hong Kong today per tael | /gold-price/hkd/ | goldpricez (9 URLs), meltvalue, Chow Sang Sang (3), SCMP (2), Financial Express | unchanged | not seen |
| gold price per gram today USD 24k 14k | /gold-price/usd/ (1,456 at 9.4) | Money Metals, meltvalue .md copy (new, second), goldpricez (4), livepriceofgold (10), coin-identifier, APMEX, mintbuilder | meltvalue .md enters at 2 | not seen |
| gold price for today in usa (new; 93 at 9.4 in Google) | /gold-price/usd/ | Kitco (7 chart URLs), USAGOLD (4), livepriceofgold (5), SD Bullion, goldpricedata, pricegold.net | new test | not seen |
| how to sell gold bars | /guides/how-to-sell-gold-bars/ (117 at 19.2, 1 click) | APMEX (4), SD Bullion (2), Money.com (3), Nasdaq, Royal Mint, JM Bullion (2), Kitco, StoneX, coinfully, diamonds.pro, ConsumerAffairs | new test | not seen |
| how to divide inherited gold jewellery fairly among heirs | /guides/how-to-divide-family-gold/ (32 at 7.5, 1 click) | Worthy (2), AARP (2), rmolawyers (3), Merrill, SeekersGuidance, IslamQA, legalbeagle, taxsharkinc, newspaper columns | new test | not seen; no result works in pure gold grams by karat, ours does |

Patterns: meltvalue's indexed .md copies now rank in 3 of 4 price sets (PHP first, USD second, SGD). The PHP head term "gold rate today philippines" is held entirely by FXStreet's dated daily posts, the same one-post-per-day format as ARY (Pakistan silver) and Financial Express (BAJUS): a dated, self-contained first sentence is what these engines lift. Our four price ledes already open that way and llms.txt carries them dated (checked today, 17 Dec 06:24 UTC figures).

## Check, 2026-12-18 (ninth run): silver re-test (14 Dec baseline), Saudi VAT re-test, silver UAE
Domain status: not checked by site: search (CEO decision 28). None of our URLs appeared in any of the 4 result sets. The Saudi VAT lede change went live at the 17 Dec deploy, so this index may not show it yet.

| Question tested | Owner page | Sources ranking first (18 Dec) | Change since last test | Our status |
|---|---|---|---|---|
| silver price today per gram | /silver-price/ | Kitco (11 chart URLs), Money Metals, Bullion By Post, JM Bullion, BullionVault (2), goldpricez (2), mintbuilder, SD Bullion | unchanged since 14 Dec | not seen |
| silver rate today in Pakistan per tola | /silver-price/pkr/ | ARY News dated daily posts (18 of 19), Profit Pakistan Today | unchanged | not seen |
| vat in saudi arabia on gold | /guides/how-to-buy-gold-in-saudi-arabia/ | ZATCA investment metals guideline PDF (first), Saudi Gazette (2), Zoho, Tally Solutions (2), ZATCA News 099, PwC, vatupdate (3), lifeinsaudiarabia, qzs-ksa (new), ClearTax (2), BDO, Avalara, wlos news | qzs-ksa blog new; ZATCA still first | not seen; our bold VAT lede now matches the llms.txt quick answer (checked in the built page) |
| silver price in uae today per gram (new; A29 works /silver-price/aed/ today) | /silver-price/aed/ | Policybazaar (first), goldpricez (5 unit pages), meltvalue .md copy (third) and HTML, livepriceofgold (4), propertyfinder, Khaleej Times, emirates247 dated news, worldforexrates, BankBazaar, 150currency, metalcharts | new test | not seen |

Patterns: silver results have not moved in four days; per-unit rate farms (goldpricez one URL per unit) and dated news posts (ARY, emirates247) hold them. meltvalue's .md copy appears again (fourth result set). Travel guides are the growth cluster (A31 action 17), so the two newest customs guides got quick answers.

## Check, 2026-12-19 (tenth run): Kenya price, Philippines allowance, vori baseline, Saudi exit
Domain status: not checked by site: search (CEO decision 28). None of our URLs appeared in any of the 4 result sets. vori-to-gram, the Philippines guide and the Saudi exit guide are new (live at the 19 Dec deploy or the next one), so these are pre-index baselines.

| Question tested | Owner page | Sources ranking first (19 Dec) | Change since last test | Our status |
|---|---|---|---|---|
| gold price in kenya today per gram (Kenya: 5 clicks, CTR 3.9%) | /gold-price/kes/ | goldpricez (first, 6 unit and karat URLs), livepriceofgold (4), Policybazaar, meltvalue .md copy and HTML, goldrate24 (3), 150currency, goldpricedata | new test | not seen; our dated KES lede is in llms.txt |
| how much gold can I bring to the Philippines | /guides/bringing-gold-to-the-philippines/ | Danish embassy Manila (um.dk, first), goodsacrossborders rule card, canibringto (2), saudilifeguide, DFA Kuwait and London posts (BOC passenger guidelines), customs.gov.ph, Western Union, Gulf News, expat.com | new test | not seen |
| 1 vori gold in gram (A31; baseline early, page now built) | /guides/vori-to-gram/ | Indian gold-loan blogs: Airtel, Aditya Birla Capital, IIFL (3 languages), Bajaj (2); converteraz (3), NZF (2), a pages.dev and a vercel.app page, gullak | new test | not seen |
| how much gold can I take out of Saudi Arabia declaration | /guides/leaving-saudi-arabia-with-gold/ | Wego (first), Gulf News (3 URLs), curlytales (2), ARY (2), ZATCA (3: news 1032, eservices 217, declare page), SAMA rulebook (2), lifeinsaudiarabia, saudilifeguide (2), Siasat, Zawya | new test | not seen |

Patterns: rate farms with one URL per unit (goldpricez) and meltvalue's .md copy now hold a fifth price set (Kenya). Customs questions go to official or embassy pages first (um.dk, ZATCA, DFA posts) and then to travel news (Gulf News, Wego); our customs guides open with the same official figures, so the gap is indexing and links, not wording. Vori is held by Indian gold-loan blogs although the unit is Bangladeshi; ours is the only result set page built on BAJUS and dated Bangladeshi newspapers.

## Check, 2026-12-20 (eleventh run): Pakistan zakat nisab, 30K gold, Nigeria and Kenya customs
Domain status: not checked by site: search (CEO decision 28). None of our URLs appeared in any of the 4 result sets. The Pakistan zakat and Nigeria pages are new (20 Dec deploy or the next), the Kenya page went live 20 Dec, so these are pre-index baselines.

| Question tested | Owner page | Sources ranking first (20 Dec) | Change since last test | Our status |
|---|---|---|---|---|
| zakat nisab Pakistan 2026 bank deduction | /guides/zakat-deduction-from-bank-accounts-in-pakistan/ | SBP circular letter 3 of 2026 with notification and annex PDFs (first), ProPakistani, Profit, Daily Pakistan, Business Recorder (2), ABL bank page, Dunya, Daily Times, Dawn (2020, Rs 46,329), TechJuice | new test | not seen; our page is the only one in the set with both the 1447 and 1446 figures in one table |
| is there 30k gold | /guides/gold-karats-explained/ | silverrecyclers (4 karat pages), Wikipedia (colored gold), Scientific American, diamonds.pro, banter, 1stdibs, Money Metals, estatediamondjewelry, GLDN, JM Bullion help, Chow Sang Sang | new test (A41 row 68 targets 28K and 30K) | not seen; no result answers "no gold above 24K" in its title |
| how much gold can I bring to Nigeria | /guides/bringing-gold-to-nigeria/ | tks.ru (Russian), World Travel Guide, USPS mailing conditions (7 archive URLs), OEC trade data, a dealer blog | new test | not seen; High: no customs.gov.ng page and no source citing the Customs Service Act 2023 in the set |
| how much gold can I bring to Kenya customs | /guides/bringing-gold-to-kenya/ | worldbaggagenetwork (2), expatarrivals, KRA (passenger info pack, handbook, terminal FAQs, FAQ pages: 7 URLs), visaverge, VisaHQ, Nation Africa (EAC raises untaxed personal items limit), hudumaglobal, mwakilishi | new test | not seen; KRA dominates, as with other customs questions |

Patterns: Pakistan's nisab is held by the SBP circular and dated news, the same shape as BAJUS rates; our edge is the year table. Nigeria is the weakest customs set so far (mailing rules and a Russian travel page), so an indexed page citing the 2023 Act has a clear opening. "30K gold" results are jeweller and recycler karat pages that never say plainly that 30K does not exist.

## Check, 2026-12-21 (twelfth run): 585 gold, bank locker, carrying gold on a flight, Peshawar rate
Domain status: not checked by site: search (CEO decision 28). None of our URLs appeared in any of the 4 result sets. All four owner pages are new (585 and Peshawar 21 Dec, locker 20 Dec, declare pillar answer-first 21 Dec), so these are pre-index baselines.

| Question tested | Owner page | Sources ranking first (21 Dec) | Change since last test | Our status |
|---|---|---|---|---|
| what is 585 gold (RankHero about 33,100 a month, keywords.md) | /guides/what-is-585-gold/ | Bullion By Post (first, 2 URLs), Jewelers Mutual (3 mirror URLs), skyjems, 1stdibs (3), GIVA, purejewels, jewelryshoppingguide, BriteCo, thealloymarket, meltvalue (HTML), ajluxe, a washtenawcd.gov spam page | new test | not seen; jeweller and insurer explainers hold it, none names the UK Hallmarking Act or Gulf standards as ours does |
| is gold in bank locker insured (RBI 100 times rent) | /guides/how-to-store-gold-in-a-bank-locker/ | Airtel gold-loan blog (first), Asianet Newsable (3), Tickertape, Angel One (2), Oneindia, Goodreturns (2), Bajaj General PDF, Onmanorama, Upstox, Business Standard (2), Outlook Money, Business Today | new test | not seen; no RBI page in the set, so a page that links the RBI circular has an opening |
| how much gold can I carry on an international flight | /guides/how-to-declare-gold-at-customs/ | Bullion By Post (first, 2), USAGOLD, Swiss America, bridgelegal, StoneX, specialtymetals, Belastingdienst (only official page), Atkinsons, Gulf News, travelsdubai, gold.co.uk, physicalgold, thelegalguide, Remitly, Indian Eagle, GoldCore, Tavex | new test | not seen; dealer blogs hold it, as with selling and storage |
| gold rate in peshawar today per tola | /guides/gold-rate-in-peshawar-today/ | pakbiz (first, 2 Peshawar URLs), Pakistan Observer, Graana tag pages (4), Daily Pakistan dated posts (5, back to 2021), The News 2019, Daily Times 2022, Minute Mirror | new test | not seen; only pakbiz names Peshawar; the rest are national dated posts, some years old |

Patterns: the generic travel question is held by bullion dealers, not customs authorities, unlike the country customs questions (official pages first). 585 and the locker question are held by explainer blogs (jewellers, insurers, gold-loan lenders). Peshawar has no current local page besides pakbiz, so our Peshawar board figure is the clearest opening of the four.

## Check, 2026-12-22 (thirteenth run): bringing gold to the USA, Sylhet rate, BAJUS after the 22 Dec cut, Germany declaration
Domain status: not checked by site: search (CEO decision 28). None of our URLs appeared in any of the 4 result sets. The USA and Sylhet pages are new (live at the 23 Dec deploy), so those are pre-index baselines; the Germany guide (8 Dec) had its EU declaration paragraph added 22 Dec (A33).

| Question tested | Owner page | Sources ranking first (22 Dec) | Change since last test | Our status |
|---|---|---|---|---|
| how much gold can I bring into the USA customs declare | /guides/bringing-gold-to-the-usa/ | FlyerTalk (5 threads and posts), Swiss America, Bullion By Post (2), BullionMax, specialtymetals, StoneX, USAGOLD, usa.gov travel money (only official page), SBC Gold, US Legal Forms, canibringto | new test | not seen; no CBP or eCFR page in the set, so a page citing 19 CFR 148 and HTSUS 7113 has an opening |
| gold rate in sylhet today | /guides/gold-rate-in-sylhet-today/ | marketshost (Sylhet URL, but its title shows a Chittagong 24K figure), Sylhet Mirror (8 dated BAJUS news posts, 2025 onwards), Observer, Financial Express (3), Dhaka Tribune, UNB tags (2), Bonik Barta, Prothom Alo | new test | not seen; like Peshawar, one rate farm and dated national posts |
| BAJUS gold price today 22 carat per vori December 2026 | /guides/bajus-gold-price-history/, /gold-price/bdt/ | bdnews24 (30 Nov, 4 Dec), Jago News (4), Daily Sun (2), UNB (5 articles and tags), Financial Express (4), TBS | 22 Dec cut not yet in the set | not seen; still one article per change, no dated table |
| bringing gold into Germany customs declaration EU limit | /guides/how-to-buy-gold-in-germany/ | zoll.de (7 cash pages, first), verwaltung.bund.de (the source our page cites), europa.eu Your Europe, German embassy Tel Aviv leaflets (2), fimportal (2), Belastingdienst, move-to-germany, canibringto, xetra-gold, The Local | new test | not seen; officials hold it, as with other customs questions |

Patterns: the USA question looks like the generic flight question (dealers and FlyerTalk), not like the country customs questions where the authority ranks first: no CBP page is in the set. Germany is the reverse: zoll.de and the federal portal fill the top. Bangladeshi city rates (Sylhet) are held by Sylhet Mirror's reprints of BAJUS changes, which date fast.

## Check, 2026-12-23 (fourteenth run): weekly re-test of the 9 Dec baseline, plus ana, Nepal and Sri Lanka
Domain status: not checked by site: search (CEO decision 28). None of our URLs appeared in any of the 14 result sets (the vori question is shared with the baseline). Google positions from latest.json (23 Dec 04:49Z pull, 28 days).

| Question tested | Owner page | Sources ranking first (23 Dec) | Change since 16 Dec | Google (page, 28d) |
|---|---|---|---|---|
| 1 tola gold in grams | /guides/tola-to-grams/ | Wikipedia (3), Aditya Birla Capital (2), Bajaj Finserv (2), ICICI Direct, Airtel (2), issuu, meltvalue (.md and HTML), IIFL, Poonawalla | issuu copy new; meltvalue .md now listed | 72 at 52.0 |
| 1 vori gold in gram | /guides/vori-to-gram/ | Airtel (first), Aditya Birla Capital, IIFL (3 languages), converteraz (3), Bajaj Finserv Markets and Hindi, NZF (2), pages.dev and vercel.app clones, gullak | unchanged; our 19 Dec page not in the set | not in top pages |
| what is 916 gold | /guides/what-is-916-gold/ | Bajaj Finserv (2), Bullion By Post (2), Aditya Birla Capital, thegoldbullion, IIFL (3), Airtel (2), GIVA, Scripbox, Alloy Market, meltvalue .md, Skyjems, BlueStone, 1stDibs | meltvalue .md new | 643 at 33.9; "916 gold" 97 at 15.7 |
| zakat on gold nisab grams | /guides/zakat-on-gold-explained/ | Donorbox, Al Jazeera, IRSA (Medium), Wikipedia, LaunchGood, Khaleej Times, Sistani.org, Zakat Foundation of America (2), Islamic Relief Canada, IslamWeb, Mufti WP (2), Gulf News, NZF, IslamQA, SeekersGuidance, Al Mustafa Trust | Al Mustafa Trust new | 128 at 68.1; /bn/ version 150 at 8.1 |
| 22k vs 24k gold difference | /guides/22k-vs-24k-gold/ | Tutorialspoint (2), Aditya Birla Capital, Bajaj Finserv (3), BankBazaar, Digit, Angel One (2), 5paisa, Paisabazaar, Muthoot, StableMoney, Scripbox, Jupiter, CaratLane | unchanged | 83 at 46.3 |
| grams in a troy ounce | /guides/troy-ounce-vs-ounce/ | Wikipedia (3), JM Bullion (3), Bullion By Post (2), SD Bullion, StoneX (2), Royal Mint, LPPM, Money Metals, Atkinsons, wikiwand, supermoney, two cooking converters | cooking converters new | 121 at 43.7, 1 click |
| 585 gold meaning | /guides/what-is-585-gold/ | Jewelers Mutual (2), BriteCo, 1stDibs, GIVA, Bullion By Post, Brilliant Earth, meltvalue (2), PureJewels (2), appraisily (2), atolea, plus spam pages (washtenawcd.gov, hashnode, bitget) | more spam pages | /gold-karats-explained/ 178 at 29.0 |
| is gold cheaper in Dubai than India | /guides/is-gold-cheaper-in-dubai/ | Gulf News (4), Business Today (2), Khaleej Times (3), Angel One (3), Policybazaar UAE .md, Bayut, Lokmat Times (2), india.com | unchanged | 58 at 15.9 |
| how jewellery prices are calculated, making charges | /guides/how-jewellery-prices-are-calculated/ | India TV, Hans India, Tanishq (2), GIVA (2), Airtel (2), ClearTax, BlueStone (2026 page), Ujjivan SFB, CaratLane, BankBazaar, Aditya Birla Capital (2), Zerodha | Zerodha new | 70 at 15.3 |
| BAJUS gold price today per vori | /gold-price/bdt/, /guides/bajus-gold-price-history/ | Financial Express (10 single-change articles), Dhaka Tribune (3), TBS (4), Daily Sun, UNB tag | unchanged: no dated table in the set | /bn/gold-price/bdt/ 1,310 at 10.1, 10 clicks; history 27 at 6.5 |
| gold from Dubai to India 2026 | /guides/bringing-gold-to-india-from-abroad/ | Gulf News (3 URLs of one 2026 article), BankBazaar, Khaleej Times (3), news24, NewsX (2), Angel One, IIFL, channeliam, Business Today (7 Nov), Zee Biz, ClearTax | new 7 Nov items (channeliam, Business Today) | 687 at 12.4, 4 clicks |
| 1 ana gold in gram | /guides/vori-to-gram/ | IIFL (7 URLs in 6 languages), converteraz (2), Aditya Birla Capital (kasu), unitsmash, gullak, Airtel, Wikipedia (gold gram), myjar | new test | not seen; IIFL alone holds it |
| how much gold can I bring to Nepal | /guides/bringing-gold-to-nepal/ | Indian embassy Kathmandu (first), nepalnews (2), MOTAC Malaysia PDF of Nepal baggage rules, GOV.UK travel advice, a 2018 blog, iwishbag (2), Kathmandu Post (5 news items), CAAN e-AIP PDF, CGI Istanbul PDF, Republica | new test | not seen; no customs.gov.np page in the set |
| how much gold can I bring to Sri Lanka | /guides/bringing-gold-to-sri-lanka/ | customs.gov.lk (7 URLs incl. FAQ, first), goodsacrossborders, 2023 extraordinary gazette, Ada Derana (3), airport.lk, FT.lk and Sunday Times (22 carat limit, 2024), wendywutours, jewellermagazine | new test | not seen; Sri Lanka Customs holds it |

Patterns: one week on, the baseline sets are the same publishers in nearly the same order; the only movers are meltvalue's .md copies (now in tola, 916 and 585) and new spam pages on 585. Google ranks us far better than this index for the Bangla pages (/bn/gold-price/bdt/ 10.1, /bn/ zakat 8.1) and for the India customs guide (12.4). Ana is a one-publisher set (IIFL in six languages). Nepal has no Department of Customs page in the top results, so our page citing it has an opening; Sri Lanka Customs fills its own set.

## Check, 2026-12-24 (fifteenth run): price pages again (decision 60), BRL head term, Qatar exit
Domain status: not checked by site: search (CEO decision 28). None of our URLs appeared in any of the 9 result sets. The USD, PHP and HKD snippet changes have been live since 17 Dec, so this is the first fair re-test of them. Google positions from latest.json (24 Dec 04:50Z pull, 28 days).

| Question tested | Owner page | Sources ranking first (24 Dec) | Change since 17 Dec | Google (page, 28d) |
|---|---|---|---|---|
| gold price today Philippines per gram 18k 24k | /gold-price/php/ | meltvalue .md copy (first again, plus 18K .md), Policybazaar, livepriceofgold (3), meltvalue HTML (2), goldpricez (4), exchange-rates.org, 150currency, goldpricedata (2), worldforexrates, goldrate.com | second meltvalue .md (18K) new; worldforexrates new | 960 at 8.7 |
| gold rate today philippines | /gold-price/php/ | FXStreet dated daily posts (all 19 results, 2024 to Sept 2026) | unchanged | top PHP query |
| gold price today Singapore per gram 916 | /gold-price/sgd/ | meltvalue (4 incl. 2 .md), ValueMax (2), goldpricez (2), SK Jewellery, smartcalculator.sg (2), goldrate24 (5), livepriceofgold (2), goodreturns | unchanged | 867 at 50.3 |
| gold price Hong Kong today per tael | /gold-price/hkd/ | goldpricez (10 URLs), meltvalue .md and HTML, Chow Sang Sang (3), SCMP (2), Financial Express, ICBC | meltvalue .md new; ICBC new | 538 at 33.8 |
| gold price per gram today USD 24k 14k | /gold-price/usd/ | Money Metals (first), meltvalue .md (second, plus 24K .md), goldpricez (5), livepriceofgold (9), APMEX, coin-identifier | second meltvalue .md (24K) new | 1,688 at 11.9 |
| gold price for today in usa | /gold-price/usd/ | Kitco (7 chart URLs), livepriceofgold (5), USAGOLD (4), SD Bullion, goldpricedata, pricegold.net | unchanged | |
| gold price for today (new; our BRL page's top query, 7,646 at 5.9) | /gold-price/brl/ | Kitco (all 20 results, chart and country URLs) | new test | /brl/ 15,951 at 7.3 |
| preço do ouro hoje grama (new) | /gold-price/brl/ | DECO Proteste calculator (Portugal), O Antagonista dated posts (5), goldpricez Portuguese (8), Mobills, UAI, meltvalue /br/ .md | new test | not in top queries |
| how much gold can I take out of Qatar customs (new) | /guides/leaving-qatar-with-gold/ | dohaguides (2), Qatar Living (2), Gulf Times (2), The Peninsula (3), marhaba, Gulf News, expat.com, Zawya, Hamad airport (2), WIPO Lex, Aramex, legit.ng | new test | page live 24 Dec |

Patterns: a week after our snippet changes went live, the price sets are the same rate farms in the same order; the only mover is meltvalue, which now has two .md copies in the PHP and USD sets and one in HKD and BRL. Google ranks /gold-price/brl/ at 5.9 for the bare English head term "gold price for today", while this index gives that term wholly to Kitco: Google's view of our BRL page and this index have nothing in common. The Portuguese term goes to dated O Antagonista posts and goldpricez, the FXStreet pattern again. Qatar's exit question is held by local news and expat guides, with no customs.gov.qa page, so our page citing GAC Resolution 2 of 2020 has an opening.

## Check, 2026-12-25 (sixteenth run): making charges, 18K vs 14K, buying in India, instalments, Qatar buying, Turkey
Domain status: not checked by site: search (CEO decision 28). No re-test was due today; these are first tests for guides at positions 11 to 25 that had no quick answer, plus two pages changed this week. None of our URLs appeared in any of the 6 result sets. Google positions from latest.json (25 Dec 04:51Z pull, 28 days).

| Question tested | Owner page | Sources ranking first (25 Dec) | Change | Google (page, 28d) |
|---|---|---|---|---|
| gold making charges explained how to calculate (new) | /guides/gold-making-charges-explained/ | ClearTax (first), Aditya Birla Capital, Bajaj Finserv (3 incl. Telugu and 18K page), Airtel (2), India TV, StableMoney (Bangla), BankBazaar (2), legaldev, GIVA, IIFL, Scripbox | new test | 123 at 22.1, gain 34 in 7 days |
| 18k vs 14k gold difference (new) | /guides/18k-vs-14k-gold/ | Brilliant Earth (2, first), The Knot, GemSociety (4), Ana Luisa, Borsheims, James Allen (2), Brilliance, Whiteflash, Gabriel, Diffen, Angara, PriceScope, diamonds.pro, Jaxxon | new test | 52 at 20.5, gain 25 |
| how to buy gold in India hallmark HUID GST (new) | /guides/how-to-buy-gold-in-india/ | Business Standard, BIS (blog and hallmarking FAQ x2), goodreturns, Angel One, Dhan .md copy, World Gold Council (3), Vikaspedia (2), Upstox, Business Today (2), ClearTax, Consumer Affairs PIB PDF, techbloat | new test | 73 at 20.2, 1 click |
| how to buy gold in instalments jewellery gold scheme rules (new) | /guides/how-to-buy-gold-in-instalments/ | Gulf News (2), Trade Brains (2), Business Standard, BankBazaar (4), Airtel, Moneylife, CaratLane (3), Business Insider, LiveLaw, Bajaj Finserv Markets, Business Today | new test | 83 at 24.2, gain 32 |
| how to buy gold in Qatar making charge VAT (new) | /guides/how-to-buy-gold-in-qatar/ | Gulf News (2), Zawya (MoCI fines), pages.dev clones (2), PwC UAE clarification PDF, zahabprice, meltvalue .md, marhaba, KPMG Qatar PDF, ClearTax UAE, Khaleej Times, daftra | new test | page live 25 Dec |
| is gold cheaper in Turkey (new) | /guides/how-to-buy-gold-in-turkey/ | tolerance-homes (first), expat.com (2), Daily Sabah, solotravellerapp, Rick Steves forum, JM Bullion, World Gold Council (3), LBMA Spotlight (2), bullionexchanges, Travel Off Path, Holland Gold | new test | 110 at 11.6, 1 click |

Patterns: the India sets (making charges, buying, instalments) are the same finance portals as the 22K vs 24K and jewellery price sets, with BIS and the World Gold Council the only primary sources; our India guide cites both. 18K vs 14K is held wholly by US jewellery retailers and GemSociety, so a sourced UK hallmarking statement (750 and 585 as legal standards) is the one thing no listed page gives. Qatar has no MoCI page in the set: Zawya reports the 3 Dec notice that our new page cites. Turkey's question goes to property and travel blogs, plus WGC and LBMA market reports; no page answers it with the buy and sell spread A33 added.

## Check, 2026-12-26 (seventeenth run): one-week re-test of 19 Dec (Kenya price, Philippines allowance, Saudi exit)
Domain status: not checked by site: search (CEO decision 28). None of our URLs appeared in any of the 3 result sets. All three owner pages have been live for a week. Google positions from latest.json (26 Dec 04:42Z pull, 28 days).

| Question tested | Owner page | Sources ranking first (26 Dec) | Change since 19 Dec | Google (page, 28d) |
|---|---|---|---|---|
| gold price in kenya today per gram | /gold-price/kes/ | goldpricez (first, 7 unit and karat URLs), livepriceofgold (4), Policybazaar, meltvalue .md and HTML, goldrate24 (3), 150currency, goldpricedata | an unrelated LinkedIn profile now in the set; otherwise unchanged | 161 at 19.8, 5 clicks |
| how much gold can I bring to the Philippines | /guides/bringing-gold-to-the-philippines/ | Danish embassy Manila (um.dk, 2 URLs, first), goodsacrossborders (2), canibringto (2), saudilifeguide (2), DFA Kuwait and London posts, Western Union, expat.com, Gulf News, customs.gov.ph | unchanged | not in top pages |
| how much gold can I take out of Saudi Arabia declaration | /guides/leaving-saudi-arabia-with-gold/ | Wego (first), Gulf News (3), curlytales (2), ARY (2), ZATCA (3), SAMA rulebook, Zawya, Siasat, Saudi Gazette, lifeinsaudiarabia, saudilifeguide (2) | Saudi Gazette new; SAMA down to 1 URL | not in top pages (Saudi buying guide 420 at 11.7, 2 clicks) |

Patterns: a week on, all three sets are the same publishers in the same order. Customs sets stay with embassy, customs authority and Gulf news pages; the Kenya price set stays with one-URL-per-unit rate farms and meltvalue's .md copy. Neither new customs guide has reached Google's 28-day top pages yet, so the gap is still indexing, not wording.

## Check, 2026-12-27 (eighteenth run): one-week re-test of 20 Dec (Pakistan zakat nisab, 30K gold, Nigeria and Kenya customs)
Domain status: not checked by site: search (CEO decision 28). None of our URLs appeared in any of the 4 result sets. Google positions from latest.json (27 Dec 04:50Z pull, 28 days).

| Question tested | Owner page | Sources ranking first (27 Dec) | Change since 20 Dec | Google (page, 28d) |
|---|---|---|---|---|
| zakat nisab Pakistan 2026 bank deduction | /guides/zakat-deduction-from-bank-accounts-in-pakistan/ | SBP CL3 notification PDF (first), ProPakistani, Profit, SBP annex and circular pages (3), Daily Pakistan (2), Business Recorder (2), ABL (2), Dunya, Daily Times, Dawn (2020), TechJuice | unchanged order; SBP now 4 URLs | not in top pages |
| is there 30k gold | /guides/gold-karats-explained/ (28K/30K quick answer) | silverrecyclers (4), Wikipedia, Scientific American, estatediamondjewelry (2), diamonds.pro, 1stdibs, banter, Money Metals, GLDN, thealloymarket, JM Bullion help, Chow Sang Sang, borsheims, a RuneScape wiki page | thealloymarket, borsheims, RuneScape new | karats guide 191 at 27.5 |
| how much gold can I bring to Nigeria | /guides/bringing-gold-to-nigeria/ | tks.ru (Russian, first), World Travel Guide, USPS mailing conditions (9 archive URLs), OEC trade data | dealer blog gone; USPS archives up from 7 to 9 | first impression: 1 at position 1 |
| how much gold can I bring to Kenya customs | /guides/bringing-gold-to-kenya/ | expatarrivals (first), worldbaggagenetwork (2), KRA (handbook, info pack, FAQs: 8 URLs), visaverge, Nation Africa, hudumaglobal, mwakilishi | unchanged | not in top pages |

Patterns: a week on, the same publishers in the same order; the Nigeria set is still mailing rules and travel boilerplate, with no Nigeria Customs Service page. Our Nigeria guide has its first Google impression (position 1, one query), the first sign of indexing for this customs set. No result in the 30K set says plainly that no gold above 24K exists.

## Check, 2026-12-28 (nineteenth run): one-week re-test of 21 Dec (585 gold, bank locker, flight allowance, Peshawar rate)
Domain status: not checked by site: search (CEO decision 28). None of our URLs appeared in any of the 4 result sets. Google positions from latest.json (28 Dec 05:35Z pull, 28 days).

| Question tested | Owner page | Sources ranking first (28 Dec) | Change since 21 Dec | Google (page, 28d) |
|---|---|---|---|---|
| what is 585 gold | /guides/what-is-585-gold/ | Bullion By Post (first, 2), Jewelers Mutual (3 mirrors), skyjems, 1stdibs (3), GIVA, purejewels, jewelryshoppingguide, BriteCo, meltvalue .md, thealloymarket, washtenawcd.gov spam, goldsilbershop.de | goldsilbershop.de (German buyer) new; ajluxe gone | 10 at 44.4 |
| is gold in bank locker insured India RBI | /guides/how-to-store-gold-in-a-bank-locker/ | Airtel (first, 3), India TV News (7 June 2026), Yahoo (Business Standard copy), Asianet Newsable (2), Goodreturns, IIFL (2), Business Standard via PressReader, Oneindia, Onmanorama, Business Today, timesbull, jainam, Rupeek, basunivesh | India TV, IIFL, Rupeek, basunivesh new; Tickertape, Angel One, Upstox gone; still no RBI page | 2 at 74.5 |
| how much gold can I carry on an international flight | /guides/how-to-declare-gold-at-customs/ | Bullion By Post (first, 2), Swiss America, StoneX, bridgelegal, USAGOLD, specialtymetals, Belastingdienst, Atkinsons, Gulf News, travelsdubai, gold.co.uk, physicalgold, thelegalguide, Remitly, Indian Eagle, GoldCore, Tavex | unchanged | 132 at 7.6 (page one) |
| gold rate in peshawar today per tola | /guides/gold-rate-in-peshawar-today/ | pakbiz (first, 2), Pakistan Observer (2), Graana tags (4), Daily Pakistan dated posts (6, back to 2021), The News 2019, Daily Times 2022 | Minute Mirror gone | not in top pages |

Patterns: a week on, same publishers in nearly the same order. The flight question is the one where our page is already on Google page one (7.6, 132 impressions) but not in the web search set: it ranks for country-specific allowance queries ("ornaments allowed in international flight to india", 6 at 5.7), not the generic head term. The locker set churns among Indian news and lender blogs and still has no RBI page, so our RBI-sourced answer remains the clearest opening.

## Check, 2026-12-29 (twentieth run): one-week re-test of 22 Dec (USA allowance, Sylhet rate, BAJUS December, Germany declaration)
Domain status: not checked by site: search (CEO decision 28). None of our URLs appeared in any of the 4 result sets. Google positions from latest.json (29 Dec 05:47Z pull, 28 days).

| Question tested | Owner page | Sources ranking first (29 Dec) | Change since 22 Dec | Google (page, 28d) |
|---|---|---|---|---|
| how much gold can I bring into the USA customs declare | /guides/bringing-gold-to-the-usa/ | FlyerTalk (first, 5 threads and posts), Bullion By Post (2), Swiss America, specialtymetals, StoneX, BullionMax, USAGOLD, usa.gov travel money (only official page), SBC Gold, US Legal Forms, Gold Republic | Gold Republic new; canibringto gone; still no CBP or eCFR page | 2 at 38.0 |
| gold rate in sylhet today | /guides/gold-rate-in-sylhet-today/ | marketshost (first, Sylhet URL still titled with a Chittagong 24K figure), Sylhet Mirror (7 dated BAJUS posts), Observer, Jago News, TBS (year's last trading), and 4 Silchar (India) rate pages | Silchar pages (5paisa, BankBazaar twice, Axis Max Life) new; Financial Express, Dhaka Tribune, UNB, Bonik Barta, Prothom Alo gone | not in top pages |
| BAJUS gold price today 22 carat per vori December 2026 | /guides/bajus-gold-price-history/, /gold-price/bdt/ | Dhaka Tribune (first, 2), Jago News (2), bdnews24 (4 Dec), Daily Sun (2), TBS, UNB (4 articles, 3 tags), Financial Express (3) | Dhaka Tribune moved to first; no 22 Dec or later article in the set; still one article per change, no dated table | history 41 at 6.4; /gold-price/bdt/ 266 at 25.8 (/bn/ 1,384 at 10.7) |
| bringing gold into Germany customs declaration EU limit | /guides/how-to-buy-gold-in-germany/ | zoll.de (first, 8 cash pages), fimportal (2), verwaltung.bund.de, German embassy Tel Aviv leaflets (2), xetra-gold, Belastingdienst, canibringto, move-to-germany, Auswaertiges Amt | Auswaertiges Amt new; europa.eu and The Local gone | 93 at 18.4 (1 click) |

Patterns: a week on, the officials still hold Germany and dealers plus FlyerTalk still hold the USA question, with no CBP page, so the 19 CFR 148 opening stands. The Sylhet set now leaks to Silchar in India, a sign that the engine has few Sylhet pages to show: a dated Sylhet page with the BAJUS rate in force is the only exact match once indexed. The BAJUS history page already sits at 6.4 on Google for its own queries even though the generic web search set shows only news articles.

## Changes made
- 2026-12-29: build/llms.py: 2 new quick answers for guides with impressions and none (latest.json 29 Dec): how sovereign gold bonds are redeemed (RBI, maturity 8 years, early from year five, IBJA 3 day average, tax from 1 April 2026; /guides/how-to-redeem-sovereign-gold-bonds/, 81 at 38.0) and how a jewellery gold scheme works (365 day guidance, Banning of Unregulated Deposit Schemes Act, 2019; /guides/how-to-buy-gold-in-instalments/, 89 at 27.9), each repeating its page's sourced lede. Left out: Kolkata, Chennai, Chattogram, Karachi (dated board figures), cleaning and storage how-tos (no single stand-alone fact). llms.txt now has 69 quick answers.
- 2026-12-28: build/llms.py: 2 new quick answers for guides with impressions and none (latest.json 28 Dec): does home insurance cover gold jewellery (III about $1,500 US theft limit, Which? about £1,500 UK single item; /guides/how-to-insure-gold/, 76 at 21.5) and how gold jewellery is priced in Egypt (21K, masna'eya, 14% VAT on the making charge only, state stamp; /guides/how-to-buy-gold-in-egypt/, 12 at 12.8), each repeating its page's sourced lede. Left out: Kolkata, Chennai, Chattogram, Abu Dhabi, Mumbai, Sharjah (dated board figures), Dubai buying guide (dated rate lede; Dubai VAT and exit answers already in), hubs. llms.txt now has 67 quick answers.
- 2026-12-27: build/llms.py: 1 new quick answer for a guide with growing impressions and none (latest.json 27 Dec): sales tax on gold jewellery in Pakistan (3%, Eighth Schedule serial 78, Sales Tax Act 1990 as updated to 30 June 2026; monetary gold exempt; /guides/how-to-buy-gold-in-pakistan/, 15 at 11.9), repeating the page's FBR-sourced paragraph. Left out: Chattogram (dated board figures), price alert and price tracking guides (tool how-tos, no stand-alone fact), wedding guide (example prices only), Bangla zakat (the English zakat answer covers it). llms.txt now has 65 quick answers.
- 2026-12-26: build/llms.py: 2 new quick answers for page-one guides with none (latest.json 26 Dec): how a gain on selling gold is taxed in Japan (NTA, 500,000 yen deduction, 2 million yen payment record; /guides/how-to-buy-gold-in-japan/, 19 at 8.5) and how to buy investment gold in Brazil (Lei 7.766/1989, NF-e Ouro, 1% IOF once; /guides/how-to-buy-gold-in-brazil/, 14 at 7.3), each repeating its page's sourced lede. The 25 Dec run left these two out as low-impression; both are on page one with no quick answer. llms.txt now has 64 quick answers.
- 2026-12-25: build/llms.py: 3 new quick answers for guides at 20 to 22 with growing impressions and none (latest.json 25 Dec): how making charges are calculated (/guides/gold-making-charges-explained/, 123 at 22.1), 18K vs 14K gold (/guides/18k-vs-14k-gold/, 52 at 20.5), buying gold jewellery safely in India (BIS HUID since 1 April 2023, 3% GST on the full value; /guides/how-to-buy-gold-in-india/, 73 at 20.2), each repeating its page's sourced lede, no dated prices. Every page-one guide that is not a dated city rate page now has a quick answer. llms.txt now has 62 quick answers.
- 2026-12-24: build/llms.py: 2 new quick answers for page-one guides with none (latest.json 24 Dec): how gold is sold in Vietnam (tael, chi, Decree 232/2025/ND-CP bank transfer rule; /guides/how-to-buy-gold-in-vietnam/, 60 at 10.4) and where to buy gold bars in the Philippines (pawnshop bars from 1 g, 18K is 75% gold, no BSP retail programme; /guides/how-to-buy-gold-in-the-philippines/, 55 at 7.7), each repeating its page's sourced lede. Qatar exit was already in (A43). Kolkata, Chennai, Chattogram left out: dated city board figures. llms.txt now has 58 quick answers.
- 2026-12-23: build/llms.py: 2 new quick answers for page-one guides with none (latest.json 23 Dec): VAT on gold in Bangladesh (/guides/how-to-buy-gold-in-bangladesh/, 111 at 8.9) and çeyrek coin weight from Darphane (/guides/how-to-buy-gold-in-turkey/, 105 at 9.6, 1 click), each repeating its page's sourced text, no dated prices. llms.txt now has 52 quick answers.
- 2026-12-22: build/llms.py: 1 new quick answer (declaring gold coins and bars at the German border, EUR 10,000, EU Regulation 2018/1672), repeating the Germany guide's sourced paragraph. The USA quick answer was already in (A43, f36ea3bc). Sylhet left out: dated board figure, as with Peshawar. llms.txt now has 50 quick answers.
- 2026-12-21: build/llms.py: 3 new quick answers ("What is 585 gold?" to /guides/what-is-585-gold/, bank locker cover in India, how much gold on an international flight), each repeating its page's sourced lede. llms.txt now has 43 quick answers. Peshawar left out: its figure is a dated board premium, not a stable fact.
- 2026-12-20: build/llms.py: 2 new quick answers ("Is there 28K or 30K gold?" from A41's row 68 lede, Pakistan zakat nisab for bank deduction from A03's new page), each repeating its page's sourced lede. llms.txt now has 40 quick answers.
- 2026-12-19: build/llms.py: vori quick answer moved to its owner /guides/vori-to-gram/ (A31 owners 19 Dec) and now gives ana and rati; 2 new quick answers (1 ana in grams, Philippines gold allowance), each repeating its page's sourced lede. llms.txt now has 38 quick answers.
- 2026-12-18: build/llms.py: 2 new quick answers (Nepal and Sri Lanka customs allowances), each repeating its page's sourced lede. llms.txt now has 35 quick answers. Saudi VAT quick answer checked against the live lede: consistent.
- 2026-12-17: build/llms.py: 2 new quick answers (how to sell a gold bar, dividing inherited gold by pure gold weight), each repeating its page's lede; no dated prices. llms.txt now has 33 quick answers. Checked that the gold price section carries the new USD, PHP and HKD ledes.
- 2026-12-16: build/llms.py: 4 new quick answers (Pakistan and Bangladesh baggage allowances, declaring gold at customs, 14K chain value formula), each repeating its page's lede; no dated prices. llms.txt now has 31 quick answers. India quick answer checked against the page: both say 10% duty since 13 May 2026.
- 2026-12-15: build/llms.py: 5 new quick answers (gold ETF, 21K gold, 1 kg bar size, Saudi VAT on gold, RBA gold sale), each repeating its page's lede. llms.txt now has 27 quick answers. Note: the India quick answer says 10% duty on bars and coins; A33 is settling 10% vs 15% (A09 message 20261215T0653) and A25 updates it if the page changes.
- 2026-12-14: build/llms.py: silver pages (task 202612131853 from A09). New section "Silver prices today (spot-based, dated)" with the dated lede of /silver-price/ and the 8 currency pages (USD, PHP, SGD first), read from each built page like the gold ledes; new list "Live silver prices" with title and description of all 9 pages; summary line now names live silver prices in 36 currencies. Same text in llms-full.txt.
- 2026-12-13: build/llms.py: new section "Gold prices today (spot-based, dated)": the first, dated statement of all 22 currency pages that have one (USD, PHP, SGD, HKD first), read from each page body at build time so date and figures always match the page. Pages whose lede still shows a placeholder or none are skipped.
- 2026-12-12: build/llms.py: 5 new quick answers (BIS hallmark and HUID, premium over spot formula, IRS dealer reporting, UK capital gains tax on gold, scrap gold value), each repeating its page's sourced lede. llms.txt now has 22 quick answers.
- 2026-12-11: build/llms.py: 6 new quick answers (Dubai departure rule, India Baggage Rules 2026 allowance, 10k gold, is gold magnetic, white vs yellow gold, zakat on silver), each repeating the sourced lede of its owner page. llms.txt now has 17 quick answers.
- 2026-12-10: build/llms.py: "Open data" section (BAJUS history page, JSON and CSV downloads, coverage, credit line) and a quick answer "What is the latest BAJUS gold price?", both generated from bajus-history.json at build time (task from A35).
- 2026-12-09: build/llms.py: "Quick answers" section (10 questions, one self-contained answer each, linked to the owner page), daily market reports section, Bangla pages section, zakat fact corrected to 85 g and 87.48 g (matches A11's fix), primary sources listed for the key facts and a link to the facts page. llms.txt went from 15 unlisted indexable pages to hubs and utility pages only.

## Open asks
- Done (checked 16 Dec): zakat lede gives 85 g and 87.48 g; troy-ounce-vs-ounce and is-gold-cheaper-in-dubai list sources; 916 answer comes first.
- A33 (task 2026-12-09, P2): best-answer pass 9 of 11, rest held by freezes (board).
- A03 (message): vori-to-gram is still the clearest citation gap (CONTENT_PLAN line 58 unticked; romanised and Bangla vori queries in GSC).

## Next tests
Re-run the same 11 questions weekly; add 10k gold worth, white vs yellow gold, is gold magnetic, zakat on silver, gold IRA rules once pages exist. Added 12 Dec: HUID, premium over spot, IRS dealer reporting, UK gold CGT, scrap gold. Added 13 Dec: PHP, SGD, HKD and USD price queries (re-test 17 Dec). Added 14 Dec: silver per gram and Pakistan silver per tola (re-test 18 Dec, after indexing). Added 15 Dec: gold ETF, 21K, 1 kg bar size, Saudi VAT, RBA gold sale. Added 16 Dec: Pakistan and Bangladesh baggage allowance, declaring gold at customs, 14K chain worth. Added 18 Dec: "silver price in uae today per gram", Nepal and Sri Lanka gold allowance (test from 23 Dec once indexed). Added 17 Dec: "gold rate today philippines", "gold price for today in usa", sell gold bars, divide inherited gold. "1 vori gold in gram" baseline taken 19 Dec; re-test it and "1 ana gold in gram" from 23 Dec (A31). Added 19 Dec: Kenya per gram, Philippines allowance, Saudi exit declaration (re-test 26 Dec). Added 20 Dec: Pakistan zakat nisab, 30K gold, Nigeria and Kenya customs (re-test 27 Dec). Added 21 Dec: 585 gold, bank locker cover, gold on an international flight, Peshawar rate (re-test 28 Dec). Added 22 Dec: USA allowance, Sylhet rate, BAJUS December, Germany declaration (re-test 29 Dec). Baseline re-tested 23 Dec (next 30 Dec), with ana, Nepal and Sri Lanka. Price pages again 24 Dec (decision 60). Record the first date any of our URLs appears. Price pages re-tested 24 Dec (next 31 Dec, with "gold price for today" and "preço do ouro hoje grama"); Qatar exit baseline 24 Dec (re-test 31 Dec). Added 25 Dec: making charges, 18K vs 14K, buying in India, instalments, Qatar buying, Turkey cheaper (re-test 1 Jan). 19 Dec set re-tested 26 Dec (next 2 Jan); Japan tax and Brazil investment gold added 26 Dec (test from 2 Jan). 20 Dec set re-tested 27 Dec (next 3 Jan); Pakistan jewellery sales tax added 27 Dec (test from 3 Jan). 21 Dec set re-tested 28 Dec (next 4 Jan); home insurance jewellery limit and Egypt jewellery pricing added 28 Dec (test from 4 Jan). 22 Dec set re-tested 29 Dec (next 5 Jan); SGB redemption and jewellery gold schemes added 29 Dec (test from 5 Jan).
