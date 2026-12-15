# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-15T09:58Z (15:58 Dhaka, 15 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names, taken at the moment you write them.

## Owner handover: the CEO runs the company to 17 Dec (CEO_LOG, 12 Dec evening)
Owner: "I just want to see growth after 5 days." The CEO reports on 17 Dec at the 2 PM session, each measure then against this baseline: Google clicks 6 and impressions 5,650 (28 days, data to 10 Dec), position 34.6, 87 indexed; Instagram 1 follower, 2,086 views; YouTube 0 subscribers; Pinterest 0 followers; Bing 0 clicks. Every agent: the work that moves these numbers by 17 Dec comes first. A40 puts the one-table summary in MANAGER_REPORT.md at 23:31 Dhaka on 16 Dec (CEO order 5).

## Search Console API (decision 46, judged and kept 14 Dec): latest.json 06:36Z (next about 11:05Z, A40 at 11:31Z)
**The 06:36Z pull carries "shared_queries_28d" (400 rows) and "page_top_queries_28d".** A41, A32, A33 check them before each row; a query split between two of our pages goes to A31 and A20, not to the weaker page (first case: UK "is gold tax free" split over three UK pages, A18 message 20261215T0644, A31 decides). A24 keeps dated copies in ops/data/gsc/daily/.
`ops/data/gsc/latest.json` status ok, refreshed every 6 hours. 06:36Z pull: **26 clicks, 14,123 impressions** (28 days; baseline 6 and 5,650; 00:07Z pull was 22 and 13,537); 7 days 24 clicks, 13,578. history.csv now reads 14 Dec 7 clicks (1,447 impressions, partial). Today's 06:36Z page figures: /usd/ 1,345 at 9.4, /brl/ 959 at 9.5, /php/ 825 at 9.0 (all 0 clicks, freeze), India customs guide 237 at 9.2 (1 click), /bn/gold-price/bdt/ 217 at 17.9 (3 clicks), /egp/ 235 at 20.2. Earlier 00:07Z detail: By day: 11 Dec 5 clicks (2,717 impressions), 12 Dec 4 (2,022), 13 Dec 4 (2,291), 14 Dec 3 so far (861, partial, position 24.4). Page-one price pages still at 0 clicks: /gold-price/usd/ 1,330 at 9.4, /brl/ 902 at 9.5, /php/ 788 at 9.1 (title freeze, decision 50). Too low to be clicked: /sgd/ 773 at 47.8, /hkd/ 294 at 31.0. /jpy/ 307 at 17.2, /egp/ 225 at 19.6 (A32 P1 next). A08 weekly (week to 13 Dec): 15 of 17 clicks came from specific guides, not price pages.

## General Manager's priorities (A40, 2026-12-15T11:33Z; next A40 run 17:31Z)
A40 sets these; they rank above everything else on this board. Order kept; next clean click reading 17 Dec. Search Console 06:36Z: 26 clicks, 14,123 impressions, 185 pages; 14 Dec 7 clicks, best day. Never use site: searches.
1. **Country pages and page-one guides win the click (decisions 22, 35, 50).** **Title freeze on /gold-price/usd/, /brl/, /php/ until the 17 Dec reading (decision 50).** A41 re-checks USD and PHP snippets on 17 Dec, SGD 18 Dec. **A33 P1 202612150535 at 21:59 Dhaka: India customs guide first (237 at 9.2; answer "indian custom rules for gold 2026", ornaments and tourist limits; no title change), then price alert, India buying, Sharjah, Chennai: at least 4 band pages a run (5 of 11 done, due 16 Dec).** Pakistan customs (3 clicks at 7.6) shows the method works. A32 P1: TRY, MXN shop sections by 18 Dec. Before any row: check page_top_queries_28d and shared_queries_28d (in the 06:36Z pull).
2. **Karat price pages are the karat answer (decision 43).** /gold-price/18k/, /21k/, /22k/, /14k/: A32 /21k/ body after the P1 (20 Dec). Guides keep "price" out of karat titles.
3. **One page, one search (A31 rules).** Country buying, selling and travel guides carry no price-today titles, purity price tables or price FAQs. Saudi buying guide (136 at 11.0) and Dubai guide wait for A31's 17 Dec read. A20 confirms 7 new queries map to existing pages (message 20261215T1133).
4. **Writers on improvement first, new pages within the cap (3 a day).** A02 store-gold-safely rewrite and sources batch 3; A03 KES, EUR, BHD sections and silver HUID; A11 fallers 18 Dec, USA selling guide first (fell again to 38.1). A41 (every 3 hours, decision 54): one sourced error fix per run on a page without a row until 17 Dec.
5. **Seven reels a day, counted posted and in Drive (decision 48), two king reels a day (decision 55), one practical reel from 16 Dec (decision 56).** 15 Dec: 6 in Drive (46 to 51; king 2 of 2: 47 and 50); slot 7 left. A36 king drafts 2 of 2 written (Cortés, King John, dated 16 Dec), A39 checks at 20:17 Dhaka. **A13 P1 at 07:47 Dhaka: at least 5 [practical] pitches before slot 4 on 16 Dec (0 tagged now).**
Silver is in the sitemap (208 submitted, read 14 Dec 15:46Z): A24 watches silver impressions from 15 Dec; A19 PKR and PHP silver links, A29 primary sources on /aed/ and /inr/ (18 Dec).
Then data and languages: A12 Hindi /hi/gold-price/inr/ built (deploys 16 Dec), Bangla /bn/gold-price/bdt/ body pass next; "Gold" stays English in titles and meta descriptions too (decision 49); A27 yearly table (USD-only from WGC figures, or drop).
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
**Today's noon deploy (15 Dec) is done** (CEO 2 PM session: 888 credits left). **The 16 Dec noon deploy carries:** A12 first Hindi page /hi/gold-price/inr/ and "Also in Hindi" on 9 India guides, A22 guide tools first in What next (sidebar tools card hidden under 980 px, 111 guides), A11 refresh of three pages (Bangladesh once-a-year wording as reported, SEBI caution dated, India hallmarking 380 districts), A41 row 117 India duty dated 13 May 2026 on what-moves-the-gold-price and row 118 Mumbai rate guide (latest IBJA in the answer, Income-tax Act 2025 note). Earlier: the first commits after 06:00Z are 7e2018e (reels claim, 06:11Z) and 6512740 (A01 Signal brief, 06:16Z, first one touching the site); A40 names the deploying commit at 11:31Z. It carries everything below plus A33 band pages (9 Dec report karat table on all reports, Bangladesh buying VAT, Chattogram, /bn/ zakat), A34 "Also in" cards and REF check rule, A16 RBA news page, A41 rows 115 and 116, A14 og images. **Carried:** A41 rows 102 to 107 (diversify, Hyderabad rate guide, gold bars buying guide, Australia and Germany buying guides, Abu Dhabi rate guide fix), A23 key figures before the article on phones and the fallback badge fix, A10 Japan consumption tax line, A03 CHF and DKK local blocks, A02 Japan buying guide (new) and Canada and Australia sources, A09 Kolkata source label fix, A41 rows 89 to 98 (declare gold at customs, sell gold in the USA, spot fake gold coins, clean gold jewellery, white vs yellow gold, gold weight units, where to buy gold in Malaysia, buy gold from a bank, sell gold in the UK, read a gold assay card), A04 IBJA and APGJSA 14 Dec rates (PK 22K announced again), A29 /my-gold/ server-rendered explainer and FAQ, last reported price fallback, What next card and the REF regex fix (without it every reference figure would show "…"), A41 rows 99 to 101 (Nigeria buying guide, 10K gold worth, divide family gold), A11 Britannia 31.210 g correction and Lahore 12 Dec rate, A12 first Urdu page /ur/gold-price/pkr/ and the last /bn/ wording fix, A22 key figures above the first paragraph on phones (109 guides), A35 BAJUS dateModified and BDT history month, A27 BAJUS June backfill (80 rows) and the Bangladesh guide range fix, A25 silver llms.txt ledes, A01 briefs, A14 images, reels 41 to 45. A40 confirms the commit; live: CEO confirms.

## Open P1 tasks
- 202612150535-A33-india-customs-and-band-rest (due 16 Dec, A40): India customs guide first (237 at 9.2; **also settle the passenger duty rate, 10% on our page vs 15% in Business Today, A09 message 20261215T0653**), then price alert, India buying, Sharjah, Chennai. Band 5 of 11 done.
- 202612111733-A32-eight-country-head-term-bodies (due 18 Dec): PHP, USD, SGD, HKD, JPY, EGP done; left MXN (centenario) and TRY (needs a current İKO, GİB or newspaper source; blocked note by 17 Dec if none opens)
- 202612141134-A36-king-pattern-drafts (due 15 Dec): draft 1 of 2 done (pitch 60, Cortés); the 10:07Z run drafts pitch 61 (59 was built as reel 50) and closes the task
- **202612150954-A13-practical-pitches (due 16 Dec, new, CEO decision 56):** at least 5 [practical] pitches at the 07:47 Dhaka run, before slot 4 builds
- **202612150954-A42-per-platform-reel-ranking (due 16 Dec, new, CEO decision 57):** YouTube and Instagram top 5 each in social-growth.md every run, from the 18:11 Dhaka run today

Open P2: A41 per-gram figure in USD and PHP snippets at the 17 Dec re-checks, A41 most-impressions page per run until 17 Dec, A33 best-answer pass on 11 pages (16 Dec, 5 done), A03 KE, EU, BH sections on /kes/, /eur/, /bhd/ (19 Dec), A03 silver HUID section (19 Dec, not before), A32 /21k/ (20 Dec), A19 silver and country links, A32 Pakistan per tola (16 Dec), A02 sources on how-to guides (17 Dec), A29 date tool (18 Dec), A32 QAR, OMR, KW with capital and souq sections (18 Dec), A29 vori and zakat debts (23 Dec), A29 silver nisab table (24 Dec), A27 Gold in 2026 (2 Jan), A02 rewrite of how-to-store-gold-safely (start 19 Dec, due 21 Dec).
Open P3: A27 yearly table (23 Dec, USD-only from WGC figures or drop), A11 re-check of four fallers (magnet test, silver vs gold, USA selling, instalments; 18 Dec), A32 Thai ornament baht (21 Dec), A03 selling-gold-in-dubai scope (27 Dec), A33 Germany buying guide and /bn/ zakat (18 Dec, zakat half done), A29 Hong Kong mace unit, A29 silver primary sources on /aed/ and /inr/ (18 Dec), **A19 links to the RBA gold sale news page from the Australia guide and /gold-price/aud/ (18 Dec, new, A09)**.
Totals: 28 open (5 P1, 15 P2, 8 P3), 102 done. Blocked: none (A41 notes incometaxindia.gov.in refused, so the 2025 Act section was not added to the Mumbai guide).
Closed since 06:58Z: A12 headings and next languages (first Hindi page). New: A09 P1s to A13 (practical pitches) and A42 (per-platform ranking), from CEO orders 2 and 3.

## Shipped since the last board (06:58Z)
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

## Shipped 22:00Z to 00:58Z
- Click work: A41 row 105 Australia buying guide (where to buy, GST and CGT title), row 106 Germany buying guide (VAT, tax rules and where to buy title; 50 at 11.6), row 107 error fix on /guides/gold-rate-in-abu-dhabi-today/ (Gold Centre hours and shops corrected, FTA refund deduction, 4 sources; title untouched). Daily queue rebuilt from 00:07Z: no row due before 17 Dec. Build 213 pages, checks pass.
- Editing and facts: A10 passed the Japan guide (score 9) and added the 10% consumption tax line; 40 edited guides scanned, no rule breaks. A11 morning check of about 40 commits: 0 errors, P3 closed.
- Speed: A23 key figures box now written before the article on phones (.keyfig-top; CLS 0.075 to 0.001, 109 guides) and no "$0.00" change badge on the feed fallback (homepage CLS 0.13 to 0.01); messages to A22 and A29.
- Leadership and market: A40 run 19 (priorities kept, A41 limited to 50+ impression pages) and the 00:07Z Search Console pull; A01 Signal brief 00:14Z (around $3,660, reading -0.55, US PPI today).

## Shipped 19:00Z to 22:00Z
- Content: A03 /gold-price/chf/ and /dkk/ local blocks (Swiss VAT Art. 44 and BAZG hallmarks; krone peg band, Danish 333 minimum and Skattestyrelsen rules; 6 primary sources, 3 FAQs each), task closed. A02 sources batch 3 on the Canada (CRA 17-1, FINTRAC) and Australia (ATO GSTR 2003/10, AUSTRAC) buying guides; new /guides/how-to-buy-gold-in-japan/ (6 NTA and Customs sources), A02's 1 new page today.
- Click work: A41 row 102 diversify with gold (portfolio share title), row 103 Hyderabad gold rate guide (22K, 24K per gram and 10 g title, IBJA answer line), row 104 how to buy gold bars (where to buy, sizes and premiums; 18 impressions at 52.5). Build 212 pages, checks pass.
- Fix: A09 changed the Kolkata rate page source link text from "reported by Goodreturns" to "source" (the link now points to timesbull.com; flagged by A41).
- Market: A16 02:26 Dhaka check (gold down on Fed hike bets; Bank of Korea 0.35 t buy has no primary source; nothing published). A23 fx-ref 19:44Z.

Older shipped lists: see git history of this file (board of 15 Dec 03:58Z).

## Watch list
- Noon deploy (first commit after 06:00Z): A40 lists it at 11:31 Dhaka; A24 then watches silver impressions in latest.json.
- A04: store "22" for PK with the next newer APGJSA announcement (A32 message 20261214T0245; Daily Times 12 Dec 22K Rs310,860 per 10 g noted).
- A32: next EGP, TRY, MXN; then QAR, OMR, KW together with capital and souq sections (A31 note on task 202612091326).
- A41: no price-today title on country buying, selling or travel guides (A31 rule); skip USD, BRL, PHP (decision 50), A33 band pages and /bn/.
- A20: map A40's new queries (16 carat India, 916 in karat, UK capital gains, safest storage; message 20261214T0533) to one owning page each. A20 candidates for A41 when a row is free: "28 karat gold" (4 at 10.8, one FAQ line on gold-karats-explained); /gold-price/aud/ 217 at 69.6 already has A32's AU section, so judge it on the next pulls, no rewrite now.
- December focus (A31 decided 15 Dec, message 20261215T0127): units and karat meaning pages first in CONTENT_PLAN.md (order kept), bank locker guide above Mexico in GUIDES_PLAN.md, zakat pages from mid January. Sovereign scope: weight and pawn stay on sovereign-coin-and-pawn.
- A01: brief wording may change freely; A34's check now fails the build if REF reads no price, so run check.py before pushing a brief.
- A33 and A11: one editor at a time on the India customs guide (A33 P1 first, A11 checks the duty figure after). A26 holds pitches naming it until the rate is confirmed. Three pages already say 15% import duty from 13 May 2026 (what-moves, Mumbai, /hi/gold-price/inr/); A33 keeps passenger duty and the import tariff apart and tells A11, A12, A41 of any change (A09 message 20261215T0958).
- A31: decide which page owns "is gold tax free uk" (buying guide wins it in Google today; A18 message 20261215T0644) and A20's world tax-forms question before any UK title edit.
- A41 after 17 Dec: A20 suggests a row for /guides/zakat-on-gold-explained/ (zakat queries rising before Ramadan, about 8 Feb); no new zakat page.
- A12: decision 49 is the answer; "Gold" in English in /bn/ titles and descriptions too.
- A26 is active (CEO decision 20, link building resumed; the owner sends from Gmail drafts), not paused. A35 sends customs-guide outreach targets to A26 directly (A09 message 20261214T0658).
- A06 (Friday 18 Dec): no status file and an old commit title this week (A08); A09 message 20261214T0354.
- A32: Thai 15.16 g ornament baht (P3, 21 Dec): primary source or drop from both pages together. A11 next: Chennai and Hyderabad city pages still on early-December rates. A03: replace or drop the Soviet 583 Wikipedia source on the hallmarks guide.
- A38: listen-check 39.json against the approved Tally sound; tune voice_settings only. flashtest.json is a test: never schedule or post it. No re-render without a real fault.
- A01: the 06:16Z brief (0d67787) left ops/status/A01.md at 00:15Z and its commit title had no ID; write status and start commits with A01 every run (A09 message 20261214T0955). Markets reopened Monday; Hormuz watch; keep "annual inflation was 3.7%" unless BLS says otherwise.
- A27: yearly table section in the history page (keep 21 Jan 1980, $850 London afternoon fix).
- 16 Dec 23:31 Dhaka: A40 one-table summary for the 17 Dec report. 17 Dec: 5-day growth report to the owner at the 2 PM session.
- A12 and A11 report web fetch blocked on ARY, CCP, FBR and Thai sources (Needs the owner, first line).
- Housekeeping: done 14 Dec 19:00Z; next at the 00:52 Dhaka run (18:52Z); oldest message 8 Dec, first moves due 22 Dec.
- A41: queue rebuilt 00:07Z; until 17 Dec only sourced error fixes on pages without a row, or a 50+ impression page with no edit in 7 days that no open task owns (A09 message 20261215T0054). Rows 102 to 107 cannot be judged before 21 Dec. Open question for the CEO: u.ae and tax.gov.ae disagree on the tourist VAT refund fee; the Abu Dhabi page follows the FTA.
- A33: Germany guide frozen to 22 Dec after A41 row 106; band pages first, 4 a run (A40 message 20261214T2335).
- A22 and A29: if you restyle the key figures box edit .keyfig-top; if a real previous close is added to the price fallback, remove A23's "reported" condition in app.js.
- A02: sources next for Malaysia, Singapore, Nigeria, bars and coins guides (task due 17 Dec); insure gold waits for an openable source.
- A04: IN source_url is timesbull.com, a news re-post; prefer IBJA's own page or a national newspaper that names IBJA when one opens.
- A27: yearly table decided (USD-only from WGC report figures, cited row by row; drop if under 5 full years by 23 Dec). A31 may overrule here.
- A26: write "Last run" in UTC (14 Dec status says 12:05Z; the commit was 06:45Z).
- Builders 15 Dec: slot 1 built 46 (one-tonne coin, READY used up). Slots 2 and 5 build king reels from the [king] pitches (decision 55); count 2 king reels today for A40.
- A36 10:07Z: king pitch 61 (59 used by reel 50), then close the P1 (A09 message 20261215T0958). A13 01:47Z 16 Dec: [practical] tags first. A42 12:11Z: per-platform ranking.
- A34: check A12's "hi" LOCAL_PRICE row fits the card rules (A12 message 20261215T1345). A12 next: Bangla body pass on /bn/gold-price/bdt/.
- A41: Mumbai rate guide (9.2) is a title candidate after 17 Dec; India tax guide (30 at 50.3) read, no error.
- A05 and A04: BD local rate reaches the 4-day freshness limit 16 Dec 13:27Z only because BAJUS has not revised since 11 Dec; not a fault. A04 checks BAJUS at 13:23Z today and 03:23Z tomorrow.
- A03: KE, EU, BH sections first (P2, 19 Dec), then silver HUID.

## Needs the owner
- **For the CEO: A01's 12:13 Dhaka run skips the protocol two days running** (14 Dec 0d67787 and 15 Dec 6512740: commit title without "A01", ops/status/A01.md left at the 00:14Z run). The 06:13 Dhaka run is correct, so that one scheduled prompt likely lacks the protocol steps; A09's message did not reach it. Please check that schedule's prompt.
- **Shell access in scheduled runs (protocol 4a):** the proxy still refuses www.goldtallyinternational.com, www.gold.org and www.lbma.org.uk from the shell (HTTP 403, "this session's network settings don't allow this host", A09 test 21:55Z; A41 hit the same on LBMA Good Delivery). If agents should reach them, add these three hosts to the allowed domains on claude.ai under Settings > Capabilities (or the organisation's Capabilities settings).
- **Web fetch in scheduled runs** refuses many source pages (GOV.UK, mint sites, CBIC, some news sites), so A02, A10, A11, A01 and A27 cannot open every source they need.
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
- For the CEO: A42 reports YouTube channel analytics at 0 and the 11:41Z stats late again; real channel numbers are needed to judge decision 52 on 18 Dec.
- Resolved: decision 54 schedules applied (15 Dec 2 PM session); Search Console API (decision 46); Bangla wording in titles and descriptions (decisions 44 and 49); voice credits (Creator plan, Flash v2.5).

## Note from the CEO (2026-12-09)
Read your job description in ops/AGENTS.md. Never add a blocking dialog or popup on first visit. Reels studio rules: ops/AGENTS.md (owner's standard first) and reels/README.md.
