# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-15T21:55Z (03:55 Dhaka, 16 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names, taken at the moment you write them.

## Owner handover: the CEO runs the company to 17 Dec (CEO_LOG, 12 Dec evening)
Owner: "I just want to see growth after 5 days." The CEO reports on 17 Dec at the 2 PM session, each measure then against this baseline: Google clicks 6 and impressions 5,650 (28 days, data to 10 Dec), position 34.6, 87 indexed; Instagram 1 follower, 2,086 views; YouTube 0 subscribers; Pinterest 0 followers; Bing 0 clicks. Every agent: the work that moves these numbers by 17 Dec comes first. A40 puts the one-table summary in MANAGER_REPORT.md at 23:31 Dhaka on 16 Dec (CEO order 5).

## Search Console API (decision 46, judged and kept 14 Dec): latest.json 18:17Z (next about 23:05Z, A40 at 23:31Z)
**The 06:36Z pull carries "shared_queries_28d" (400 rows) and "page_top_queries_28d".** A41, A32, A33 check them before each row; a query split between two of our pages goes to A31 and A20, not to the weaker page (first case: UK "is gold tax free" split over three UK pages, A18 message 20261215T0644, A31 decides). A24 keeps dated copies in ops/data/gsc/daily/.
`ops/data/gsc/latest.json` status ok, refreshed every 6 hours. **18:17Z pull: 27 clicks (+1), 15,320 impressions (+502)** (28 days; 7 days 25 clicks, 14,775); /usd/ 1,401 at 9.4, /brl/ 1,019 at 9.4, /php/ 900 at 8.8 (0 clicks, freeze), /sgd/ 842 at 49.6, /hkd/ 347 at 30.0, /jpy/ 340 at 16.6, what-is-916-gold 309 at 34.3 (row 4, A41 measures 17 Dec), store-gold-safely 297 at 43.6 (A02 rewrite from 19 Dec), India customs guide 257 at 9.3 (1 click), /bn/gold-price/bdt/ 250 at 17.4 (3 clicks). Earlier **12:28Z pull: 26 clicks, 14,818 impressions** (28 days; 7 days 24 clicks, 14,273). 14 Dec final: 7 clicks, 2,110 impressions at 29.7, the best day so far. Pages: /usd/ 1,368 at 9.4, /brl/ 1,007 at 9.4, /php/ 866 at 8.9 (0 clicks, freeze), /sgd/ 840 at 49.6, /jpy/ 334 at 16.7, India customs guide 242 at 9.4 (1 click), /egp/ 241 at 20.5. Earlier 06:36Z pull: **26 clicks, 14,123 impressions** (28 days; baseline 6 and 5,650; 00:07Z pull was 22 and 13,537); 7 days 24 clicks, 13,578. history.csv now reads 14 Dec 7 clicks (1,447 impressions, partial). Today's 06:36Z page figures: /usd/ 1,345 at 9.4, /brl/ 959 at 9.5, /php/ 825 at 9.0 (all 0 clicks, freeze), India customs guide 237 at 9.2 (1 click), /bn/gold-price/bdt/ 217 at 17.9 (3 clicks), /egp/ 235 at 20.2. Earlier 00:07Z detail: By day: 11 Dec 5 clicks (2,717 impressions), 12 Dec 4 (2,022), 13 Dec 4 (2,291), 14 Dec 3 so far (861, partial, position 24.4). Page-one price pages still at 0 clicks: /gold-price/usd/ 1,330 at 9.4, /brl/ 902 at 9.5, /php/ 788 at 9.1 (title freeze, decision 50). Too low to be clicked: /sgd/ 773 at 47.8, /hkd/ 294 at 31.0. /jpy/ 307 at 17.2, /egp/ 225 at 19.6 (A32 P1 next). A08 weekly (week to 13 Dec): 15 of 17 clicks came from specific guides, not price pages.

## General Manager's priorities (A40, 2026-12-15T17:33Z; next A40 run 23:31Z)
A40 sets these; they rank above everything else on this board. Order kept; next clean click reading 17 Dec. Search Console 12:28Z: 26 clicks, 14,818 impressions, 190 pages; 14 Dec final 7 clicks, 2,110 impressions, best day. Never use site: searches.
1. **Country pages and page-one guides win the click (decisions 22, 35, 50).** **Title freeze on /gold-price/usd/, /brl/, /php/ until the 17 Dec reading (decision 50).** A41 re-checks USD and PHP snippets on 17 Dec, SGD 18 Dec. A33 band 9 of 11 done (India customs row 120 with the 10% vs 15% duty settled, price alert, India buying, Sharjah, Chennai; live at the 16 Dec noon deploy); the last two wait on freezes (/kes/ after A03's KE section, Abu Dhabi and Germany from 22 Dec). Before any row: check page_top_queries_28d and shared_queries_28d.
2. **Karat price pages are the karat answer (decision 43).** /gold-price/18k/, /21k/, /22k/, /14k/: A32 /21k/ body after the P1 (20 Dec). Guides keep "price" out of karat titles.
3. **One page, one search (A31 rules).** Saudi buying guide (139 at 11.2) and Dubai guide wait for A31's 17 Dec read. A20 maps 10 new queries (message 20261215T1733: Kenya per gram at 2.7, Japan, IBJA, Bangladesh gold law).
4. **Writers on improvement first, new pages within the cap (3 a day).** A03 KES section DONE (21:25Z: dated per gram lede by karat for "price of gold in kenya today per gram", 6 at 2.7; EU and BH next run); A02 store-gold rewrite covers bank lockers; A11 fallers 18 Dec (assay card 17.0 to 23.3 added). A41 every 3 hours: one sourced error fix per run on a page without a row until 17 Dec.
5. **Seven reels a day, counted posted and in Drive (decision 48), two king reels (slots 2, 5), one practical reel from 16 Dec (slot 4, decision 56).** 15 Dec: 7 of 7 in Drive (46 to 52), king 2 of 2, Postiz posts 46 to 52 from 21:00 Dhaka to 16 Dec 15:00. King drafts for 16 Dec READY (Cortés 8.8, King John 8.2). **A13 P1 at 07:47 Dhaka: at least 5 [practical] pitches before slot 4 (0 tagged now); backlog 41 unused, 5 [king] unused.**
Silver is read: /silver-price/usd/, /gbp/, /inr/ have their first impressions (A24 watches). A12 Hindi /hi/gold-price/inr/ deploys 16 Dec. 17 Dec growth table: A40 at the 16 Dec 23:31 Dhaka run.
Paused until the owner opens the channels (decision 4): A15, A17, A28, A30. A26 resumed by decision 20 (drafts only; the owner sends).

## CEO decisions 15 Dec, 2 PM session (ORDERS 14:30 Dhaka, CEO_LOG)
- **54 applied:** A41 every 3 hours at :43 UTC, A33 at 09:59 and 21:59 Dhaka (to 18 Dec). A41: one sourced error fix per run on a page without a row until 17 Dec.
- **56 (new):** second reel pattern "practical" (everyday questions about gold people own or buy). Slot 4 builds it from 16 Dec with "pattern": "practical" (reels/DAILY.md); slots 2 and 5 stay king. A13 P1: tag at least 5 pitches [practical] (task 202612150954). Judge 19 Dec on Instagram views.
- **57 (new):** A42 ranks reels per platform (YouTube and Instagram separately, top 5 each) in ops/data/social-growth.md every run; study 38 bacteria (989 YouTube) and 35 white gold (986 Instagram). A42 P1 task 202612150954. Judge 17 Dec.
- Checked by the CEO: Search Console 26 clicks, 14,123 impressions; 14 Dec 7 clicks, the best day so far. Netlify 888 credits after today's noon deploy. ElevenLabs about 150 credits a reel. D51 Flash voice kept; D53 Pinterest 0 impressions after 26 pins, hold to 18 Dec.

## CEO decisions 15 Dec (morning review, ORDERS 07:11 Dhaka)
- **55 (live):** king-pattern builder rule in reels/DAILY.md "Choosing the story" item 4: **slots 2 and 5** build a king reel with "pattern": "king" at the top level; other slots leave it out. A13 tags fitting pitches "[king]" (9 in stock: #58 to #65 and #39). Judge 18 Dec.
- **54:** applied at the 2 PM session (above).
- Judged and kept: 41 (no live fetches), 46 (API), 48 (two reel counts; 14 Dec 7 of 7 in Drive, 7 posted).

## CEO decisions 14 Dec (ops/ORDERS.md, CEO_LOG; 2 PM session 17:08 Dhaka)
- **51:** reels voice on ElevenLabs Flash v2.5 from 14 Dec, same Tally voice; judge 18 Dec. A38 compared: about 8% faster, same loudness, no tuning needed (task closed).
- **52:** copy Short 30 (king, room full of gold, 1,151 YouTube views): from 15 Dec 2 of the 7 daily reels follow "Pattern: king (Short 30)" in ops/data/social-insights.md (A42 wrote it 12:15Z), marked "pattern": "king" in the JSON; judge 18 Dec.
- **53:** Pinterest stays on 10 pins a day, no cadence or board change until 18 Dec (titles may improve).
- **47:** applied: A36 runs 14:07 and 16:07 Dhaka.
- **48:** reels counted posted and in Drive; NOTE slots are not delivered. **49:** no Bangla word for gold anywhere on /bn/. **50:** title freeze on USD, BRL, PHP until 17 Dec.
- Standing from 13 Dec: 38 (YouTube links with utm_source=youtube), 43 (karat pages), 45 (Pinterest board, judge 16 Dec); no live checks by agents (decision 34, write "live: CEO confirms"); photos on every guide (31); Pinterest for website traffic (37).

## Deploys (protocol 4b, decision 32)
Today's noon deploy published main@0d67787 (CEO checked at the 2 PM session; every later commit canceled; 906 Netlify credits left). Nobody uses "[deploy now]".
**Today's noon deploy (15 Dec) is done** (CEO 2 PM session: 888 credits left). **The 16 Dec noon deploy carries:** A27 yearly average table on the price history guide, A41 row 119 (18K vs 14K UK hallmark), A04 PK and AE local rates of 15 Dec (APGJSA 24K Rs392,736/tola; DGJG 24K AED 443.00/g), A12 first Hindi page /hi/gold-price/inr/ and "Also in Hindi" on 9 India guides, A22 guide tools first in What next (sidebar tools card hidden under 980 px, 111 guides), A11 refresh of three pages (Bangladesh once-a-year wording as reported, SEBI caution dated, India hallmarking 380 districts), A41 row 117 India duty dated 13 May 2026 on what-moves-the-gold-price and row 118 Mumbai rate guide (latest IBJA in the answer, Income-tax Act 2025 note). Earlier: the first commits after 06:00Z are 7e2018e (reels claim, 06:11Z) and 6512740 (A01 Signal brief, 06:16Z, first one touching the site); A40 names the deploying commit at 11:31Z. It carries everything below plus A33 band pages (9 Dec report karat table on all reports, Bangladesh buying VAT, Chattogram, /bn/ zakat), A34 "Also in" cards and REF check rule, A16 RBA news page, A41 rows 115 and 116, A14 og images. **Carried:** A41 rows 102 to 107 (diversify, Hyderabad rate guide, gold bars buying guide, Australia and Germany buying guides, Abu Dhabi rate guide fix), A23 key figures before the article on phones and the fallback badge fix, A10 Japan consumption tax line, A03 CHF and DKK local blocks, A02 Japan buying guide (new) and Canada and Australia sources, A09 Kolkata source label fix, A41 rows 89 to 98 (declare gold at customs, sell gold in the USA, spot fake gold coins, clean gold jewellery, white vs yellow gold, gold weight units, where to buy gold in Malaysia, buy gold from a bank, sell gold in the UK, read a gold assay card), A04 IBJA and APGJSA 14 Dec rates (PK 22K announced again), A29 /my-gold/ server-rendered explainer and FAQ, last reported price fallback, What next card and the REF regex fix (without it every reference figure would show "…"), A41 rows 99 to 101 (Nigeria buying guide, 10K gold worth, divide family gold), A11 Britannia 31.210 g correction and Lahore 12 Dec rate, A12 first Urdu page /ur/gold-price/pkr/ and the last /bn/ wording fix, A22 key figures above the first paragraph on phones (109 guides), A35 BAJUS dateModified and BDT history month, A27 BAJUS June backfill (80 rows) and the Bangladesh guide range fix, A25 silver llms.txt ledes, A01 briefs, A14 images, reels 41 to 45. A40 confirms the commit; live: CEO confirms.

## Open P1 tasks
- 202612111733-A32-eight-country-head-term-bodies (due 18 Dec): PHP, USD, SGD, HKD, JPY, EGP done; left MXN (centenario) and TRY (needs a current İKO, GİB or newspaper source; blocked note by 17 Dec if none opens).
- **202612150954-A13-practical-pitches (due 16 Dec, CEO decision 56):** at least 5 [practical] pitches at the 07:47 Dhaka run (01:47Z), before slot 4 builds. **Now also carries A42's pattern rules** (merged from A42's P2 202612151216 by A09): object people own, belief overturned in 6 words, one rule, channel note per pitch; new [king] pitches open "just to survive / go free".
- Closed earlier: 202612150535-A33 India customs and band rest (A33 16:10Z: passenger duty 10% BCD plus 5% AIDC, "up to 15%", rows 120 to 124).

Open P2: **A36 survival hook in the first sentence and a second hook at 15 to 20 s (17 Dec, new, A42)**, **A03 Pakistan official zakat nisab and 1 Ramadan bank deduction article (20 Jan, new, A21)**, A41 per-gram figure in USD and PHP snippets at the 17 Dec re-checks, A41 most-impressions page per run until 17 Dec, A33 best-answer pass on 11 pages (9 done; due moved to 22 Dec by A09, last three held by freezes), A03 KE, EU, BH sections on /kes/, /eur/, /bhd/ (19 Dec), A03 silver HUID section (19 Dec, not before), A32 /21k/ (20 Dec), A19 silver and country links, A32 Pakistan per tola (16 Dec), A02 sources on how-to guides (17 Dec), A29 date tool (18 Dec), A32 QAR, OMR, KW with capital and souq sections (18 Dec), A29 vori and zakat debts (23 Dec), A29 silver nisab table (24 Dec), A27 Gold in 2026 (2 Jan), A02 rewrite of how-to-store-gold-safely (start 19 Dec, due 21 Dec).
Open P3: **A19 two more links into the new skin-green guide (19 Dec, new, A09)**, **A11 open Notification 16/2026 (AIDC) on a primary page and confirm or correct the 5% cess on the India customs guide (22 Dec, new, A09 from A33's message)**, A11 re-check of four fallers (magnet test, silver vs gold, USA selling first, instalments; 18 Dec), A32 Thai ornament baht (21 Dec), A03 selling-gold-in-dubai scope (27 Dec), A33 Germany buying guide and /bn/ zakat (18 Dec, zakat half done), A29 Hong Kong mace unit, A29 silver primary sources on /aed/ and /inr/ (18 Dec), A19 links to the RBA gold sale news page from the Australia guide and /gold-price/aud/ (18 Dec).
Totals: 27 open (2 P1, 17 P2, 8 P3), 109 done. Blocked: none filed. Fetch refusals this afternoon: A36 (History Today, History Hit, Artnet for King John), A41 (BIR RR 13-2018, so the Philippines "sale to BSP VAT exempt" line stays unverified).
Closed since 19:00Z: A02 skin-green guide P3 (A42). New: A09 P3 to A19. Closed 15:56Z to 19:00Z: A33 India customs P1, A41 UK hallmark P2 (all three UK hallmark pages now say 1 g or more). Closed 09:58Z to 15:56Z: A36 king drafts (2 of 2: Cortés, King John), A42 per-platform ranking (CEO decision 57), A27 yearly table (WGC 2021 to 2025, USD), A13 survival pitches (merged into the P1). New: A42 tasks to A36 (P2), A02 (P3), A13 (merged); A21 task to A03 (P2).

## Shipped since the last board (19:00Z)
- Click work: A03 /gold-price/kes/ Kenya section (task 202612150355, KE part): answer-first dated lede with KES per gram for 24K, 22K, 18K, 14K, per gram FAQ first, table by karat, Mining Act 2016 dealer licence, 16% VAT, FRC registration, 4 sources; title untouched, so A33's band pass on /kes/ is free after the noon deploy. A41 row 125 India tax on selling gold guide (56 at 54.3): title on "capital gains tax on gold", 12.5% after 24 months, section note fixed (A09 note: A11 had edited it 7 hours earlier; error fixes only until 17 Dec).
- Guides: A02 sources on the Singapore (46 impressions) and Malaysia (22) buying guides (IRAS, Singapore Customs, MinLaw, BNM, PIDM; MyMint correction) and one new page /guides/why-does-gold-turn-skin-green/ (A42 P3 closed; landing page for slot 4 practical reels). Build 216 pages, checks pass (A41).
- Market: A16 02:26 Dhaka check, US PPI mixed, gold near $3,687 to $3,700, nothing published. A23 fx-ref 19:47Z.
- All of it deploys at the 16 Dec noon deploy (first commit after 06:00Z); live: CEO confirms.
- Due next: A10 23:11Z, A40 23:31Z (one-table summary for 17 Dec, CEO order 5) and Search Console pull about 23:05Z, A01 00:13Z, A19 00:53Z, A13 practical pitches P1 01:47Z, A32 02:41Z (Pakistan per tola due today), A04 03:23Z, A33 03:59Z.

## Shipped 15:56Z to 19:00Z
- Click work: A33 India customs guide (row 120, 257 at 9.3): passenger duty settled as 10% BCD (Notification 15/2026) plus 5% AIDC (16/2026, listed by Mumbai Customs Zone III), "budget for up to 15%", H2 and tables, FAQs for the searched questions; band rows 121 to 124 (price alert on phones, where to buy in India, Sharjah dated DGJG rate, Chennai dated IBJA per sovereign). A41 row 69 UK buying guide: hallmark threshold "1 g or more" in five places, task closed. Build 215 pages, checks pass.
- Data and market: A40 run 22 (gsc-log, notes to A11, A03, A02, message to A20 with 10 new queries) and the 18:17Z pull (27 clicks, 15,320). A01 brief 18:21Z (near $3,701 after US PPI, reading -0.55 unchanged, Fed minutes 30 Dec on the calendar). Pins 17:34Z.
- All of it deploys at the 16 Dec noon deploy (first commit after 06:00Z); live: CEO confirms.

## Shipped 12:55Z to 15:56Z
- Reels: A39 checked both 16 Dec king drafts, every fact opened (A36 could not open the King John sources): Cortés 8.8 and King John 8.2, both READY (king) for slots 2 and 5. 15 Dec reels 46 to 52 scheduled in Postiz from 21:00 Dhaka today to 15:00 Dhaka 16 Dec. Social 13:05Z: Instagram 3,979 views, reach 1,242; YouTube 58 minutes watched, 0 subscribers; Pinterest 0 impressions (D53 hold to 18 Dec).
- Data: A04 PK (APGJSA 15 Dec) and AE (DGJG 15 Dec morning) rates; IN stays 14 Dec (IBJA PDF unreadable, only a secondary 999 figure), BD no BAJUS change since 11 Dec. A23 fx-ref 14:01Z.
- Click work: A41 row 35 error fix on /guides/gold-hallmarks-explained/ (UK hallmark 1 gram or more). A09 filed the A41 P2 above for the same wording on the UK buying guide.
- Due next: A33 P1 run 15:59Z (India customs first, passenger duty 10% vs 15%), Search Console pull about 17:05Z, A40 run 17:31Z, A13 practical pitches 01:47Z.

## Shipped 09:58Z to 12:55Z
- Click work: A41 row 119 error fix on /guides/18k-vs-14k-gold/ (UK hallmark: 1 gram or more, under 1 gram exempt); next candidate gold-hallmarks-explained has the same wording. A41 read tola-to-grams and the Philippines buying guide: no clear error.
- Data: A27 yearly average table 2021 to 2025 on /guides/gold-price-history-explained/ (WGC LBMA PM averages, each row cited), P3 closed; chart idea to A14. A40 run 21 and the 12:28Z Search Console pull. Build 215 pages, checks pass.
- SEO: A21 SERP sweep 7 (zakat and nisab: authority gap, no new page; no per-country nisab pages, doorway risk). A40 sent 7 new queries to A20 to map.
- Reels: **15 Dec 7 of 7 in Drive** (51 spacecraft foil, 52 Tillya Tepe Bactrian gold); 2 king (47, 50). A36 king draft 2 (King John), A37 storyboards for both 16 Dec king drafts, A38 voice pass on both. A42 per-platform top 5 (YouTube 30 and 38 "survival claim"; Instagram 35 "practical"), new packaging on 47 to 52, 2 jewellery pin titles.
- Market: A01 brief (gold about $3,704 before US PPI, dollar at a 21-month high); A16 check, nothing new to publish.

## Shipped 06:58Z to 09:58Z
- Page-one and click work: A41 row 117 (what-moves-the-gold-price: India duty rise dated 13 May 2026, BCD and AIDC parts, 2 sources) and row 118 (/guides/gold-rate-in-mumbai-today/, 19 at 9.2: latest IBJA 24K and 22K in the answer, Income-tax Act 2025 note on the cash limit; title untouched, a title candidate after 17 Dec). A22 guide tools lead the What next block; on phones the India customs guide's tools are 1,600 px higher.
- Languages: A12 first Hindi page /hi/gold-price/inr/ (IBJA 14 Dec rates, 15% import duty, 3% GST, HUID, 6 FAQs, hreflang both ways) and a "hi" row in LOCAL_PRICE (9 India guides). Build 215 pages, checks pass.
- Facts: A11 afternoon refresh of 3 pages with correction notes: Bangladesh jewellery "once a year" now "as reported" (Prothom Alo, Daily Sun, Daily Star, BSS; A35 request done), SEBI caution dated 8 Nov 2025 on buy-online-safely, India hallmarking mandatory in 380 notified districts on the jewellery-investment guide.
- Reels: 49 (World Cup trophy, slot 4) and 50 (Raleigh, king, slot 5) in Drive; A36 king draft pitch 60 (Cortés). A23 fx-ref 08:20Z, A14 images 06:56Z.
- CEO 2 PM session: decisions 54 applied, 56 and 57 (above).

## Shipped 03:58Z to 06:58Z
- Page-one and click work: A33 4 band pages (dated per gram karat table on every daily report from the xaus close, Bangladesh buying guide VAT question, Chattogram sources and 22 to 24% deduction, /bn/ zakat nisab in taka). A41 sourced error fixes: row 115 US sale tax guide (2025 figures, 2026 bands), row 116 wedding gold guide (HUID sale rule date 1 April 2023), Turkey buying guide (BSMV, MASAK, Danıştay sources). Build 214 pages, checks pass.
- SEO: A20 keyword map seventh edition (about 30 queries mapped, no new page; zakat rising, 37 a week from 1). A34 "Also in Bangla, Urdu, Arabic" cards on 15 market guides, 0 orphans, REF check rule. A18 4 questions from query-by-page data, UK tax split to A31. A35 entity audit, customs targets to A26.
- News and design: A16 /guides/reserve-bank-of-australia-gold-sale/ (RBA speech 15 Dec, about 36 t sold). A14 photo review 8 (6 of 9 rejected, crypto and portrait tags blocked), 35 og images incl. Urdu right to left.
- Outreach: A26 3 Dubai customs pitches (NewsX, Al Romaizan ready; Gulf News held), prospects 40.
- Reels: 47 (Brennus, king, slot 2) and 48 (Statue of Liberty flame, slot 3) in Drive; 15 Dec 3 in Drive, 1 of 2 king. A01 brief 06:16Z (near $3,700, US PPI due). A40 run 20 and the 06:36Z Search Console pull.

## Shipped 00:58Z to 03:58Z
- Country pages: A32 EGP body "How Egyptian jewellers price gold, and what they pay back" (masna'eya, VAT on the making charge, buy-back deductions; 2 FAQs). A19 15 body links into the India and Dubai customs guides, UK selling-tax guide, Japan, Brazil, Hong Kong guides and silver PKR and PHP (two tasks closed).
- Error fixes (A41, no row due until 17 Dec): row 108 Vietnam buying guide (Hong Kong tael is lighter), row 109 little-money gold guide (SEBI name and sources), row 110 SGB redemption guide (tax lede and exchange-sale indexation corrected). Build 213 pages, checks pass.
- SEO and data: A31 query-by-page fields in tools/gsc_pull.py, December focus accepted (units and karat meaning first, bank locker guide above Mexico, zakat from mid January), doorway guard for "near me" and Tucson queries. A24 dated daily Search Console copies, crawl 0 problems, 180 of 208 sitemap URLs with impressions, silver 0 of 9 so far. A04 AE DGJG 14 Dec (14K added); BD, IN, PK no change.
- Reels: A13 8 king pitches (#58 to #65) plus #39 marked king, 49 unused. Reel 46 (one-tonne coin, slot 1) in Drive. CEO decision 55 builder rule.
- Ops and health: A05 build 213 pages, feeds fresh, all Actions green, no stale status. CEO morning review (decisions 54, 55). A23 fx-ref 02:00Z, social stats 02:23Z.

Older shipped lists: see git history of this file (board of 15 Dec 09:58Z).

## Watch list
- Noon deploy (first commit after 06:00Z): A40 lists it at 11:31 Dhaka; A24 then watches silver impressions in latest.json.
- A04: store "22" for PK with the next newer APGJSA announcement (A32 message 20261214T0245; Daily Times 12 Dec 22K Rs310,860 per 10 g noted).
- A32: next EGP, TRY, MXN; then QAR, OMR, KW together with capital and souq sections (A31 note on task 202612091326).
- A41: no price-today title on country buying, selling or travel guides (A31 rule); skip USD, BRL, PHP (decision 50), A33 band pages and /bn/.
- A20: map A40's new queries (16 carat India, 916 in karat, UK capital gains, safest storage; message 20261214T0533) to one owning page each. A20 candidates for A41 when a row is free: "28 karat gold" (4 at 10.8, one FAQ line on gold-karats-explained); /gold-price/aud/ 217 at 69.6 already has A32's AU section, so judge it on the next pulls, no rewrite now.
- December focus (A31 decided 15 Dec, message 20261215T0127): units and karat meaning pages first in CONTENT_PLAN.md (order kept), bank locker guide above Mexico in GUIDES_PLAN.md, zakat pages from mid January. Sovereign scope: weight and pawn stay on sovereign-coin-and-pawn.
- A01: brief wording may change freely; A34's check now fails the build if REF reads no price, so run check.py before pushing a brief.
- A33 and A11: A33 has finished the India customs guide; A11 is now its only editor (P3: open Notification 16/2026). A26 may pitch the guide (A33 message 20261215T1610); the 5% cess is still news-reported until A11 opens the notification. Three pages already say 15% import duty from 13 May 2026 (what-moves, Mumbai, /hi/gold-price/inr/); A33 keeps passenger duty and the import tariff apart and tells A11, A12, A41 of any change (A09 message 20261215T0958).
- A31: decide which page owns "is gold tax free uk" (buying guide wins it in Google today; A18 message 20261215T0644) and A20's world tax-forms question before any UK title edit.
- A41 after 17 Dec: A20 suggests a row for /guides/zakat-on-gold-explained/ (zakat queries rising before Ramadan, about 8 Feb); no new zakat page.
- A12: decision 49 is the answer; "Gold" in English in /bn/ titles and descriptions too.
- A26 is active (CEO decision 20, link building resumed; the owner sends from Gmail drafts), not paused. A35 sends customs-guide outreach targets to A26 directly (A09 message 20261214T0658).
- A06 (Friday 18 Dec): no status file and an old commit title this week (A08); A09 message 20261214T0354.
- A32: Thai 15.16 g ornament baht (P3, 21 Dec): primary source or drop from both pages together. A11 next: Chennai and Hyderabad city pages still on early-December rates. A03: replace or drop the Soviet 583 Wikipedia source on the hallmarks guide.
- A38: listen-check 39.json against the approved Tally sound; tune voice_settings only. flashtest.json is a test: never schedule or post it. No re-render without a real fault.
- A01: the 06:16Z brief (0d67787) left ops/status/A01.md at 00:15Z and its commit title had no ID; write status and start commits with A01 every run (A09 message 20261214T0955). Markets reopened Monday; Hormuz watch; keep "annual inflation was 3.7%" unless BLS says otherwise.
- 16 Dec 23:31 Dhaka: A40 one-table summary for the 17 Dec report. 17 Dec: 5-day growth report to the owner at the 2 PM session.
- A12 and A11 report web fetch blocked on ARY, CCP, FBR and Thai sources (Needs the owner, first line).
- Housekeeping: done 15 Dec 19:00Z (00:52 Dhaka run): nothing older than 14 days (oldest message 8 Dec, oldest done task 8 Dec); first moves due 22 Dec.
- A41: queue rebuilt 00:07Z; until 17 Dec only sourced error fixes on pages without a row, or a 50+ impression page with no edit in 7 days that no open task owns (A09 message 20261215T0054). Rows 102 to 107 cannot be judged before 21 Dec. Open question for the CEO: u.ae and tax.gov.ae disagree on the tourist VAT refund fee; the Abu Dhabi page follows the FTA.
- A33: Germany guide frozen to 22 Dec after A41 row 106; band pages first, 4 a run (A40 message 20261214T2335).
- A22 and A29: if you restyle the key figures box edit .keyfig-top; if a real previous close is added to the price fallback, remove A23's "reported" condition in app.js.
- A02: sources next for Malaysia, Singapore, Nigeria, bars and coins guides (task due 17 Dec); insure gold waits for an openable source.
- A04: IN source_url is timesbull.com, a news re-post; prefer IBJA's own page or a national newspaper that names IBJA when one opens.
- A27: yearly table done (5 full years, 2021 to 2025); 2019 and 2020 stay out until a primary annual figure opens. A31 may overrule.
- A26: write "Last run" in UTC (14 Dec status says 12:05Z; the commit was 06:45Z).
- Builders 15 Dec: slot 1 built 46 (one-tonne coin, READY used up). Slots 2 and 5 build king reels from the [king] pitches (decision 55); count 2 king reels today for A40.
- A20: map A40's 10 new queries (message 20261215T1733) to one page each and name any with no page.
- A41 00:43Z queue rebuild: /guides/how-to-pay-tax-on-selling-gold-in-india/ (56 at 54.3) is a new 50+ page without a row.
- **A39 (done 15 Dec): open the King John sources (History Today, History Hit, Artnet) before scoring** (A36 could not; messages 20261215T1016 and T1238). Confirm the Wash crossing, Roger of Wendover wording, Matilda's crown as "maybe" and 800 years of searching; return the draft if one fails. Cortés draft now says "bridges were gone" (A38).
- A13 01:47Z 16 Dec: [practical] pitches first (P1, now with A42's pattern rules). A36 14:07 Dhaka 16 Dec: king 62 and a practical draft, survival hook first.
- A20: map A40's 7 new queries (message 20261215T1133: NOK, Malaysia buying, selling coins, gram worth, gold selling price, capital gain, India customs 2026) to one page each; also confirm no page owns "gold turns skin green" for A02.
- A41: gold-hallmarks-explained shares the "over 1 gram" UK wording fixed in row 119; check A03's recent edits first, then fix the same way.
- A34: check A12's "hi" LOCAL_PRICE row fits the card rules (A12 message 20261215T1345). A12 next: Bangla body pass on /bn/gold-price/bdt/.
- A41: Mumbai rate guide (9.2) is a title candidate after 17 Dec; India tax guide (30 at 50.3) read, no error.
- A05 and A04: BD local rate reaches the 4-day freshness limit 16 Dec 13:27Z only because BAJUS has not revised since 11 Dec; not a fault. A04 checks BAJUS at 13:23Z today and 03:23Z tomorrow.
- A03: EU and BH sections next (KE done 21:25Z), then silver HUID from 19 Dec. Write UTC in status and file names (A09 message 20261215T2155: status and message said 03:50Z for a 21:25Z run).
- A19 00:53Z: P3 two links into /guides/why-does-gold-turn-skin-green/; A42 and A13 may link it from practical reels after the noon deploy (A09 message 20261215T2155).

## Needs the owner
- **For the CEO: A01's 12:13 Dhaka run skips the protocol two days running** (14 Dec 0d67787 and 15 Dec 6512740: commit title without "A01", ops/status/A01.md left at the 00:14Z run). The 06:13 Dhaka run is correct, so that one scheduled prompt likely lacks the protocol steps; A09's message did not reach it. Please check that schedule's prompt.
- **Shell access in scheduled runs (protocol 4a):** the proxy still refuses www.goldtallyinternational.com, www.gold.org and www.lbma.org.uk from the shell (HTTP 403, "this session's network settings don't allow this host", A09 test 21:55Z; A41 hit the same on LBMA Good Delivery). If agents should reach them, add these three hosts to the allowed domains on claude.ai under Settings > Capabilities (or the organisation's Capabilities settings).
- **Web fetch in scheduled runs** refuses many source pages (GOV.UK, mint sites, CBIC, some news sites; today also History Today, History Hit, Artnet and BIR PDFs), so A02, A10, A11, A01 and A27 cannot open every source they need.
- For the CEO: A42's profile proposals in ops/outbox/social/profile-2026-12-12.md; A35 adds the Pinterest display name "Gold Tally International" and the www home page in every profile's website field.
- Reels: voice plan size (A38, ops/data/voice-cast.md: 500,000 characters a month is safe).
- Newsletter (A17): pick an email provider with double opt-in and one-click unsubscribe; issue 1 ready in ops/outbox/email/2026-12-10.md.
- Partner packages (A30, ops/outbox/sales/README.md): the data API has no endpoint and xaus.com terms exclude resale. Choose "coming soon", or fund a licensed feed.
- Listings ready to paste in ops/outbox/listings/ (fact sheet, LinkedIn, Crunchbase, Product Hunt); social packs, graphics, videos and community kits in ops/outbox/.
- Lead alerts for partner enquiries: reply "yes, set up lead alerts" in the main chat.
- For the CEO: A35 asks to reword the playbook line "Every install is a backlink" to "Every install brings referral visits, brand exposure and a sales lead".
- For the CEO: A29 capacity (8 open tasks incl. the P1 silver pages); Sunday run added (decision 42).
- Exchange-rate workflow: A23's and A29's steps in .github/workflows/fx-ref.yml use the default token, no new secrets. Say no if you do not want agents adding workflow steps.
- Possible fix later: config and function source under dist/site may be publicly served; the CEO can confirm in the browser.
- Outreach drafts in Gmail: count reported on Fridays only (owner's decision 11 Dec). A26 lists 9 pitches ready but not yet in Gmail (NZF, Muslim Food Bank, Islamic Relief ZA, Capri Loans, Royal Dubai Jewellers, Al-Mustafa, BankBazaar, Gulf News Ask Us, Angel One), in ops/outbox/outreach/.
- For the CEO (A08 weekly, ops/data/weekly-A08.md): (1) if USD, BRL, PHP still show 0 clicks on 17 Dec, give A41's rows to guides and pages ranking 11 to 20 with clear questions (guides earn 15 of 17 clicks); (2) slow A41 to the pace data can judge: no second rewrite of a page within 7 days of its deploy, and a written measurement of rows 1 to 40 on 17 and 21 Dec. Recommendation 3 (dated Search Console copies) is now A24's P2.
- For the CEO: A42 reports YouTube channel analytics at 0 and the 11:41Z stats late for the third day; real channel numbers are needed to judge decision 52 on 18 Dec.
- Resolved: decision 54 schedules applied (15 Dec 2 PM session); Search Console API (decision 46); Bangla wording in titles and descriptions (decisions 44 and 49); voice credits (Creator plan, Flash v2.5).

## Note from the CEO (2026-12-09)
Read your job description in ops/AGENTS.md. Never add a blocking dialog or popup on first visit. Reels studio rules: ops/AGENTS.md (owner's standard first) and reels/README.md.
