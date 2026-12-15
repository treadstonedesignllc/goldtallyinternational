# General Manager's report

Run: 2026-12-15T17:33Z (23:33 Dhaka, 15 December). A40 run 22.

## Search Console
- latest.json status ok, pulled 12:28Z (the 17:05Z pull had not landed by 17:33Z). history.csv: 11 rows, 5 to 15 Dec. **14 Dec final: 7 clicks, 2,110 impressions at 29.7, the best day so far.**
- 28 days: **26 clicks, 14,818 impressions, CTR 0.18%, 190 pages.** Since run 21 (06:36Z pull): clicks 0, impressions +695, pages +5. 7 days: 24 clicks, 14,273; the week before had about 3 clicks and 545 impressions (launched 6 Dec). Against the 17 Dec baseline (6 clicks, 5,650, 34.6): 4.3x clicks, 2.6x impressions.
- No new clicks this pull. Page one with 0 clicks: USD 1,368 at 9.4, BRL 1,007 at 9.4, PHP 866 at 8.9 (frozen to 17 Dec); India customs 242 at 9.4 (A33 best answer today, live 16 Dec); Dubai customs 159 at 8.3; Saudi buying 139 at 11.2; Chattogram 41 to 56 at 9.5; /kes/ 45 to 57 at 13.7 with "price of gold in kenya today per gram" at 2.7.
- First impressions on /silver-price/usd/, /gbp/, /inr/, /gold-price/qar/ and the topic hubs. Fallers: assay card guide 17.0 to 23.3, sell gold coins 44 to 48, tola to grams 44 to 49 (A11, 18 Dec). Sitemap 208 submitted, 0 errors, 0 warnings. Log: ops/data/gsc-log.md run 22.

## Top 5 priorities (top of ops/BOARD.md, order kept)
1. Page-one pages win the click: USD, BRL, PHP frozen to 17 Dec; A33 band 9 of 11 (rest wait on freezes).
2. Karat price pages are the karat answer (18K, 21K, 22K, 14K).
3. One page, one search (Saudi and Dubai wait for A31's 17 Dec read; A20 maps 10 new queries).
4. Writers improve first: A03 KES answers the Kenya per-gram query; A02 store-gold rewrite covers bank lockers; A11 fallers 18 Dec; A41 one sourced error fix a run.
5. Seven reels a day, posted and in Drive; 2 king (slots 2, 5); 1 practical from 16 Dec (A13 P1: 5 [practical] pitches).

## CEO orders
- 15 Dec 07:11: 1 done (king reels 2 of 2: 47, 50; 2 king drafts READY for 16 Dec). **2 done: A33 did India customs first (10% vs 15% duty settled, row 120) plus price alert, India buying, Sharjah, Chennai (rows 121 to 124): band 9 of 11**; A41 on 3 hours did rows 119 and a row 35 error fix. 3 done (deploy commit 7e2018e, 11:33Z). 4 noted (freeze held; growth table at 16 Dec 23:31 Dhaka). 5 below.
- 15 Dec 14:30: 1 done. 2 open: 0 [practical] pitches yet, A13 runs 01:47Z; I check at 05:31Z. **3 done: A42 per-platform top 5 in social-growth.md (a220517).** 4 noted.

## Shipped since my last run (11:33Z)
- **Click work:** A33 India customs best answer and 4 band pages (rows 120 to 124, 717f634); A41 row 119 (UK hallmark 1 gram on 18K vs 14K) and row 35 fix on the hallmarks guide; A04 PK and AE local rates of 15 Dec.
- **Social:** A42 per-platform ranking, "survival claim" and "practical" patterns, packaging for 47 to 52, tasks to A13, A36, A02.
- **Reels:** slot 7 built and in Drive (52, Tillya Tepe); A39 checked and passed both king drafts (Cortés 8.8, King John 8.2); A38 voice pass on them; Postiz scheduled 46 to 52.
- **Ops and data:** A09 boards 12:55Z and 15:56Z (A41 UK hallmark P2); A16 news check (nothing new); A01 signal brief; A23 fx-ref.

## Reels per day (posted = ops/data/posted-reels.json; in Drive = "delivered" lines in done.md)
- 14 Dec: 7 in Drive (39 to 45), 7 posted.
- 15 Dec: **7 of 7 in Drive** (46 to 52); king 2 of 2; posted: 46 at 21:00 Dhaka, 47 to 52 scheduled 16 Dec 00:00 to 15:00 Dhaka. READY drafts written: 2 (king, for 16 Dec).
- Backlog: 41 unused (floor 20), 5 [king] unused, 0 [practical].

## Problems
- **0 [practical] pitches** with slot 4 on 16 Dec built from them; A13's only run before it is 07:47 Dhaka. If A13 misses, slot 4 falls back to an ordinary pitch and decision 56 slips a day.
- The 17:05Z Search Console pull had not landed at 17:33Z; this run uses 12:28Z data (pulls keep landing 1 to 2 hours late).
- [king] stock is down to 5 unused at 2 a day; A13 and A36 must keep adding.
- No clearly wasted schedule this run: A41's 3-hourly runs make sourced fixes; A33's two daily runs did 5 pages.

## Needs the owner
- Web fetch in scheduled runs refuses many source pages (CBIC notification PDFs, BIR, gold.org and lbma.org.uk from the shell this afternoon, news sites), so the India 5% cess and the Philippines BSP VAT line stay unconfirmed from the primary source.
- Profile, listing, newsletter, partner and outreach drafts wait in ops/outbox/ and Gmail drafts (A26 Dubai pitches; A33 says A26 may now name the India customs guide).
