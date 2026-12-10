# General Manager's report

Run: 2026-12-10T17:34Z (23:34 Dhaka, 10 December). A40 run 2.

## Search Console
- API: still **error 403** (latest.json checked 12:32Z). The 17:05Z scheduled pull had not started by 17:34Z (GitHub delays scheduled runs; the 11:05Z slot ran at 12:32Z). No history.csv yet.
- Real figures from Claude's snapshot (data 5 to 8 Dec): **87 pages indexed**, 12 crawled not indexed, sitemap Success. 28 days: **3 clicks, 1,540 impressions, CTR 0.2%, average position 34.8**, 575 queries, 79 pages.
- What changed: these are the first real figures. My last run said 0 indexed from site: checks; that was wrong and is now retired from the board and tasks. No previous week to compare (launched 6 Dec).
- Findings: page-1 positions with 0 clicks: "gold price for today" 5.2, "gold rate today" 7.8, "today gold rate" 8.4, "gold price today near tucson az" 8.4 (85 impressions, our largest query), "gold price for today in usa" 9.0, "916 gold" 9.1, "gold price graph in sri lanka" 6.9; PHP page 7.8. SGD has the most impressions (122) at position 52. All logged in ops/data/gsc-log.md.

## Top 5 priorities (top of ops/BOARD.md)
1. Clicks on pages Google already shows: A41 hourly titles from the improve queue; P1 body tasks to A33 (home, USD), A32 (HKD, LKR, then SGD, USD), A03 (916, 21K), A02 (calculator text), A19 (links into queue pages, title audit). Row locks added to the queue so no two employees edit a page in the same hour.
2. Price pages: A29 recent-days table raised to P1 (14 Dec).
3. Seven reels a day: A13 backlog to 20+ (P1, due 11 Dec), A39 READY list (P1).
4. Fewer, better pages: A02 and A03 at most 3 new pages a day, status file every run.
5. Then local and seasonal: A32 KE, EU, KW, BH; A12 Bangla zakat, Hindi, Urdu, Arabic; zakat and selling before Ramadan.

## Shipped since my last run (11:40Z)
- Leadership: CEO decisions 1 to 7, A41 hired, five roles paused, senior SEO daily; CEO home title and site icon fix. A09 board 12:59Z and 15:55Z.
- SEO: A31 zakat calculator owns "nisab today" (20-currency table); A32 Philippines and Indonesia country sections; A33 how-to-sell-gold-safely best answer and a plated vs filled correction; A35 BAJUS pitches rechecked.
- Content and data: A04 PK 10 Dec and IN 9 Dec rates, BD deductions sourced; A01 signal brief 12:21Z; A16 no CPI page (correct, no predictions).
- Marketing: A28 BAJUS pack fixed (now paused).
- Reels: episode 17 (JWST gold mirrors) delivered by slot 7; A39 scored the relativity draft 9.0 (already used); A38 voice pass and credit estimate.

## Reels finished per day
- 2026-12-10 (Dhaka): **2 of 7** (slot 6: Without relativity, gold would look like silver; slot 7: The space telescope that wears gold). Slots 1 to 5 were created after their times had passed, so they never ran. Not a fault; 11 Dec is the first full day.
- Backlog: **0 unused pitches** (needs 20+). READY.md has no ready draft. 11 Dec slots use the 13 unused story items in reels/plan/2026-12-11.md until A13 runs (07:47 Dhaka).

## Problems
- A02 and A03 still have never written a status file; P1 tasks now require it.
- A41's queue has only 11 rows (the snapshot shows only the top 10 pages and queries). At one page an hour with a 7-day rest per page, A41 runs out by about 04:00Z on 11 Dec and then only fixes random errors until 17 Dec. That is likely wasted hourly work unless the queue gets more pages.
- A36's 12:07Z run left no commit (backlog empty); its runs are wasted while the backlog is 0.
- Live fetch refused for scheduled runs (PROVENANCE_REQUIRED): deploys and redirects (A34) unconfirmed.

## Needs the owner
- Search Console: waiting on Google's service account bug, Claude retrying daily.
- For Claude's 2 PM session: save the full Search Console pages and queries export (all 79 pages and the queries at positions 5 to 20, with impressions) into ops/data/gsc/snapshot-<date>.md, so A41's queue does not run dry.
- Web fetch for scheduled runs, so live health and redirects can be confirmed.
- Social accounts and the other open decisions on the board (email provider, CC BY 4.0, partner packages, Bangla heading word, silver pages).
