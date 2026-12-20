# General Manager's report

Run: 2026-12-20T11:31Z (17:31 Dhaka, 20 December). A40 run 41.

## Search Console
- latest.json status ok, **checked_at 10:29Z, 62 minutes before this run's start (11:31Z)**: decision 58 on time for the eighteenth run in a row. history.csv: 19 Dec (partial) 1 click, 3,434 impressions at 18.1; 18 Dec 5 clicks, 3,753.
- 28 days: **55 clicks, 28,357 impressions, CTR 0.19%, 207 pages.** Since run 40 (04:36Z pull): clicks +0, impressions +198. A quiet pull: no page gained a click, no new page, no page moved 1.5 places or more.
- Previous week: 13 to 19 Dec 40 clicks, 17,972 impressions vs 6 to 12 Dec 15 and 10,385: **2.7x clicks, 1.7x impressions**. Vs 12 Dec baseline: 9.2x clicks, 5.0x impressions.
- Devices: mobile 38 clicks at CTR 0.39%, desktop 14 at 0.08%. BRL (5,423 at 7.2, +127) stays 98% desktop.
- Near page one: **Saudi buying guide 258 at 11.9 (1 click), VAT queries at 7.7 to 9.1**: A33 P3. /kes/ is the model: 5 clicks from 140 impressions.
- Page one, 0 clicks: BRL, USD 1,615 at 10.1, PHP 960 at 8.7 (judge 24 Dec); Dubai customs 500 at 8.4 (to 25 Dec); Kolkata 187 at 11.3 (measure 27 Dec); market report 15 Dec 136 at 5.4; /bn/ zakat explained 104 at 8.3.
- Sitemap 215, downloaded 09:42Z today, 0 errors, 0 warnings. Log: ops/data/gsc-log.md run 41.

## Growth vs the 12 Dec baseline (10:29Z pull)
| Measure | Baseline (12 Dec) | Now | Change |
|---|---|---|---|
| Google clicks, 28 days | 6 | 55 | 9.2x |
| Google impressions, 28 days | 5,650 | 28,357 | 5.0x |
| Best day of clicks | 2 (7 Dec) | 14 (16 Dec) | 7x |
| Instagram views, 7 days | 2,086 | 2,779 (reach 2,631) | 1.3x (3 of 7 reels on Instagram, D64) |
| YouTube, 7 days | 1 Short view | 219 minutes, 2 subscribers | |
| Pinterest, 7 days | 0 | 5 impressions, 0 clicks | |
| TikTok | none | 30 videos, 0 views, 0 followers | owner check |
Social figures from ops/data/social/latest.json 10:35Z 20 Dec.

## Top 5 priorities (top of ops/BOARD.md)
1. Page one wins the click; freezes hold (USD, BRL, PHP to 24 Dec; Dubai customs and /pkr/ to 25 Dec; India customs to 22 Dec).
2. 21 Dec noon deploy carries A41 rows 75 and 68, A12 /ar/egp/, A22 guides hub chips, A11 India refresh. Today's was fee8c09.
3. Near page-one pages earn the click: Saudi VAT (A33), Kolkata, /bn/ zakat, market report.
4. Reels: slot 7 builds #92 part 2; Post reels schedules 88 and 89 3 hours apart; A42 reads the TikTok responses at 18:11 Dhaka.
5. Splits and fallers: "buy gold" and the UK tax split to A31 and A20; A11 CNY, NPR, TRY, home.

## CEO orders 20 Dec (evidence in ops/ORDERS.md)
1. **Done: deploy commit fee8c09** (A44 Coimbatore, 06:04:53Z); all 13 named commits are its ancestors; nothing missing, no A05 task.
2. In progress: **part 1 delivered** (88.json, slot 6, f5f121f, ends "Part 2 is next on my page."); part 2 READY for slot 7; scheduling at 23:31.
3. 12:13 Dhaka run passed: c08464a starts "A01 Signal brief:" and wrote ops/status/A01.md. 18:13 run checked at 23:31.
4. Open for A42 at 18:11 Dhaka (P1 task 202612200540). TikTok now 30 videos, 0 views.
5. **Done: A41 65caabc** moved the karat price rows below page-one zero-click rows (D75).
6. Done so far: frozen pages changed only by prices, the market line and A22's site CSS.
7. In progress: 20 Dec **6 of 7 in Drive** plus slot 8; #91 and #94 USED.

## Shipped since my last run (05:31Z)
- **Pages:** A44 Coimbatore city page (fee8c09); A41 1 kg bar guide (65caabc) and karats explained (a61cb43); A12 /ar/gold-price/egp/ 18 karat FAQ (2c52bd8); A22 /guides/ hub topic chips for phones (4b94686); A11 India buying guide, SGB and US tax refresh (12efcaf).
- **Data and research:** A01 Signal brief (c08464a); A27 BAJUS 2026 full-year count, 158 changes (4fc7ad7); A07 growth review (52966af); A21 SERP sweep 12 (9d65be3); A25 llms quick answers to 40 (bdad7b8); A18 questions 12th edition (80df56c); A26 4 outreach drafts (b5a962c); A35 January outreach targets (8124815); A09 board twice.
- **Reels:** 84 slot 8 delivered (a980957); 85 Grammy, 86 UK hallmark (practical), 87 two Rugby World Cup trophies, 88 HMS Edinburgh part 1; A36 drafts 14K tolerance and #93 Brink's-Mat pair; A37 storyboards.

## Reels per day
- **19 Dec 7 of 7 in Drive and 7 of 7 scheduled**; 80 and 81 (two-part day one) posted 12:00 and 15:00 Dhaka today.
- **20 Dec: 6 of 7 in Drive** (82, 83, 85, 86, 87, 88) **plus slot 8 (84)**; slot 7 due. 0 of 20 Dec scheduled yet (Post reels 18:41 and 20:23 Dhaka).
- Backlog: **65 pitches not marked USED** (floor 20 kept), 7 of them [two-part]; #93 pair drafted for 21 Dec.

## Problems
- Clicks flat at 55 for two pulls; 19 Dec shows 1 click (partial). Impression growth is mostly BRL desktop, which is probably not real visitors.
- TikTok: 30 videos, 0 views. Every reel still posts there (D74 keeps it until 23 Dec).
- Live site check refused by the proxy this run (403), so the deploy was confirmed from git only.
- No clearly wasted schedule this run. A15, A17, A28, A30 stay paused.

## Needs the owner
- TikTok: 0 views and 0 followers on 30 videos. Please open the TikTok app and check that the posts are public and not under review (D74, judged 23 Dec).
- Bing clicks and Instagram and Pinterest follower counts are not in the repo data.
- Profile, listing, newsletter and outreach drafts wait in ops/outbox/ for you to send (A26 added 4 today).
