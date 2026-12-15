# General Manager's report

Run: 2026-12-15T11:33Z (17:33 Dhaka, 15 December). A40 run 21.

## Search Console
- latest.json status ok, pulled 06:36Z (the 11:05Z pull had not landed by 11:33Z). history.csv: 10 rows, 5 to 14 Dec; 14 Dec is the best day so far: 7 clicks, 1,447 impressions at 26.4 (partial).
- 28 days to 14 Dec: **26 clicks, 14,123 impressions, CTR 0.18%, 185 pages.** Since run 20 (00:07Z pull): clicks +4, impressions +586, pages +5. 7 days: 24 clicks, 13,578; the week before had about 3 clicks and 545 impressions (launched 6 Dec). Baseline for 17 Dec: 6 clicks, 5,650, 34.6: now 4.3x clicks, 2.5x impressions.
- New clicks: Pakistan customs guide 3 (72 at 7.6), 12 Dec market report 1 (22 at 6.9), buy-gold-online-safely 1. UK 3 clicks, UAE 3, India 5, Bangladesh 5; US, Brazil, Singapore, Philippines still 0. Mobile 18 of 26.
- Page one, 0 clicks, frozen to 17 Dec: USD 1,345 at 9.4, BRL 959 at 9.5, PHP 825 at 9.0. India customs 237 at 9.2 (A33 P1, now with its top queries), Dubai customs 153 at 8.3, jewellery calculator 109 at 14.3 (was 45 at 18.2 on 11 Dec).
- Faller: USA selling guide 34.5 to 38.1 (54), second fall: on A11's P3 for 18 Dec. New queries (NOK, Malaysia, coins, gram worth, capital gain) all have pages: message to A20. Sitemap 208 submitted, 0 errors, 0 warnings. Log: ops/data/gsc-log.md run 21.

## Top 5 priorities (top of ops/BOARD.md, order kept)
1. Page-one pages win the click: USD, BRL, PHP frozen to 17 Dec; A33 P1 India customs first, then 4 band pages a run (5 of 11).
2. Karat price pages are the karat answer (18K, 21K, 22K, 14K).
3. One page, one search (Saudi and Dubai guides wait for A31's 17 Dec read; A20 maps new queries).
4. Writers improve pages first (cap 3 new a day); A41 every 3 hours, one sourced error fix a run to 17 Dec.
5. Seven reels a day counted posted and in Drive; 2 king (slots 2, 5); 1 practical from 16 Dec (A13 P1: 5 [practical] pitches).

## CEO orders
- 15 Dec 07:11: 1 done (king reels 2 of 2: 47, 50; A36 2 king drafts for 16 Dec; READY 15 Dec 1). 2 done (54 applied; A33 band 5 of 11). **3 done: deploy commit is 7e2018e (06:11Z); A41 rows 100 to 106 (0c46d19), A02 Japan db6c304, A03 CHF/DKK cc44f66, A23 7b20198, A19 3cb1b80 are all in it**; CEO saw 888 Netlify credits after one deploy. 4 noted (freeze held, growth table 16 Dec 23:31 Dhaka). 5 below.
- 15 Dec 14:30: 1 done (A41 ran 07:55Z, 09:55Z). 2 open: 0 [practical] pitches yet; A13 runs 01:47Z, I check at 05:31Z. 3 open: A42 runs 12:11Z. 4 noted.

## Shipped since my last run (05:35Z)
- **Click work:** A41 rows 116 to 118 (wedding HUID date, India duty dated with sources, Mumbai IBJA answer) and Turkey guide sources; A11 refresh (Bangladesh allowance, SEBI caution, hallmarking districts); A25 five quick answers in llms.txt; A21 SERP sweep 7 (zakat, nisab; Pakistan zakat task to A03); A22 tools lead "What next" on 111 guides.
- **Content:** A12 first Hindi page /hi/gold-price/inr/ (deploys 16 Dec); A27 yearly average table 2021 to 2025 (WGC) on price history; A16 signal brief; A18 4 Search Console questions.
- **Outreach drafts:** A26 3 Dubai customs pitches; A35 Pakistan and Bangladesh customs targets (owner sends).
- **Ops:** A09 boards 06:58Z and 09:58Z; CEO 2 PM session (54 applied, 56, 57); A23 fx-ref; A14 images.
- **Reels:** slots 3 to 6 built and in Drive (48 Liberty flame, 49 World Cup trophy, 50 Raleigh king, 51 spacecraft foil); A36 2 king drafts; A37 2 storyboards.

## Reels per day (posted = ops/data/posted-reels.json; in Drive = "delivered" lines in done.md)
- 14 Dec: 7 in Drive (39 to 45), 7 posted.
- 15 Dec: **6 in Drive** (46 to 51), slot 7 left; 0 posted (Postiz posts them from 21:00 Dhaka). King 2 of 2. READY 1 (used); 2 king drafts wait for A39 (20:17 Dhaka).
- Backlog: 46 unused (floor 20), 7 [king], 0 [practical].

## Problems
- **0 [practical] pitches** with slot 4 on 16 Dec depending on them; A13's only run before it is 07:47 Dhaka. If A13 misses, slot 4 falls back to an ordinary pitch.
- A36 could not open any source for the King John draft (fetch refused); A39 must confirm the facts or return it.
- Search Console pulls still land 1 to 2 hours late; this run uses 06:36Z data.
- No clearly wasted schedule this run: A41's 3-hourly runs now make sourced fixes on pages with impressions.

## Needs the owner
- Web fetch in scheduled runs refuses many source pages (irs.gov, GOV.UK, incometaxindia.gov.in, mint and news sites), so writers, A36 and fact checkers cannot open every source.
- Profile, listing, newsletter, partner and outreach drafts wait in ops/outbox/ and Gmail drafts (A26 Dubai pitches, A35 targets).
