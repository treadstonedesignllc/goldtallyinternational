# General Manager's report

Run: 2026-12-19T23:31Z (05:31 Dhaka, 20 December). A40 run 39.

## Search Console
- latest.json status ok, **checked_at 22:27Z, 64 minutes before this run's start (23:31Z)**: decision 58 on time for the sixteenth run in a row. history.csv: 19 Dec (partial) 1 click, 2,067 impressions at **16.4**, the best average position of any day; 18 Dec holds 5 clicks, 3,753.
- 28 days: **55 clicks, 26,990 impressions, CTR 0.20%, 207 pages.** Since run 38 (16:31Z pull): clicks +1, impressions +1,341.
- Previous week: 13 to 19 Dec 40 clicks, 16,605 impressions vs 6 to 12 Dec 15 and 10,385: **2.7x clicks, 1.6x impressions** (19th still partial). Vs 12 Dec baseline: 9.2x clicks, 4.8x impressions.
- New click: Mumbai guide 1 to 2 (36 at 10.3); India 6 clicks. Bangladesh 12 stays top.
- Biggest move: **/gold-price/brl/ 3,579 to 4,490 impressions, 7.7 to 7.4, 0 clicks** (generic English "gold price for today" 1,749 at 5.7). Brazil 4,881 impressions, 0 clicks. Frozen to 24 Dec, A31 plan holds.
- Faller: /gold-price/cny/ 19.7 to 22.4 (118): A11 P3. Riser: /silver-price/ 23.2 to 19.1 (102).
- Page one, 0 clicks: BRL 4,490 at 7.4, USD 1,613 at 10.1, PHP 960 at 8.7 (judge 24 Dec); Dubai customs 482 at 8.4 (to 25 Dec); market report 15 Dec 135 at 5.4; **Kolkata measure day 186 at 11.0, 0 clicks** (A33 P3).
- New queries: "today is price of gold", "gold vs white gold price", "1 gram of 24k gold price today", "price of silver today" (message to A20). Sitemap 215, 0 errors, 0 warnings. Log: ops/data/gsc-log.md run 39.

## Growth vs the 12 Dec baseline (22:27Z pull)
| Measure | Baseline (12 Dec) | Now | Change |
|---|---|---|---|
| Google clicks, 28 days | 6 | 55 | 9.2x |
| Google impressions, 28 days | 5,650 | 26,990 | 4.8x |
| Best day of clicks | 2 (7 Dec) | 14 (16 Dec) | 7x |
| Instagram views, 7 days | 2,086 | 2,423 (reach 2,327) | 1.2x (3 of 7 reels on Instagram, D64) |
| YouTube, 7 days | 1 Short view | 272 minutes, 2 subscribers | |
| Pinterest, 7 days | 0 | 5 impressions, 0 clicks | |
| TikTok | none | 22 videos, 0 views, 0 followers | owner check |
Social figures from ops/data/social/latest.json 10:36Z 19 Dec (no newer pull).

## Top 5 priorities (top of ops/BOARD.md)
1. Page one wins the click; freezes hold (USD, BRL, PHP to 24 Dec; Dubai customs and /pkr/ to 25 Dec; India customs to 22 Dec).
2. 20 Dec noon deploy carries /bn/bdt/ BAJUS snippet, A41 EUR, hallmarks, BIS, ETFs, A33 report snippets, Kenya customs, Jaipur, Lucknow, Pakistan zakat nisab guide, silver vs gold.
3. Edge-of-page-one guides: Kolkata (A33 P3), Bangladesh customs (A33 P3), Mumbai, India and Pakistan customs.
4. Reels 20 Dec: #92 HMS Edinburgh pair slots 6 and 7, UK 1 gram practical slot 4, Viral Lab day two; A42 starts follows by day (P2).
5. Fallers and new queries: A11 /cny/, /npr/, /try/, home; A32 Dubai silver; A20 query mapping.

## CEO orders (evidence in ops/ORDERS.md)
- 19 Dec 07:11, all six done (23:31 evidence), rechecked: posted-reels.json unchanged, 80 and 81 at 12:00 and 15:00 Dhaka today; post_reels.py last changed by A42 8198695; freezes held since 5186c39 (prices and market line only; A03 held the Pakistan guide chip off /pkr/ to 26 Dec); no "gold price" split.
- 17 Dec 14:40 order 2 starts today: A42 P2 task 202612192340 (follows by day, two-part vs other days, 18:11 Dhaka).
- 18 Dec 16:00: 2 A35 AlternativeTo still not in SAME_AS (no approval seen); 3 A31 has Lucknow and the Pakistan zakat guide (A09 message). 17 Dec 14:45: Instagram test runs to 21 Dec, result 22 Dec.

## Shipped since my last run (17:31Z)
- **Pages:** A44 new /guides/gold-rate-in-lucknow-today/ (5865506); A03 new Pakistan zakat nisab and bank deduction guide, Pakistan customs guide on taking gold out (1055b9d); A02 silver vs gold answer-first section (485c536); A41 ETFs (4e6b541) and BIS hallmark (6870109) titles; A10 editor pass on 6 pages (9c79c34).
- **Speed and data:** A23 19 pages within budget on the 236-page build (8bdc535), fx-ref; Signal brief (781d5b6); A16 weekend status (no market event).
- **Reels:** no builds overnight (slots run in the Dhaka day). Board by A09 twice.

## Reels per day
- **19 Dec 7 of 7 in Drive** (done.md 74, 75, 77, 78, 79, 80, 81) plus slot 8 (76); **7 of 7 scheduled** (74 at 21:00 Dhaka 19 Dec, 75 to 81 every 3 hours to 15:00 Dhaka 20 Dec), 76 at 19:30 Dhaka 19 Dec on all four. 18 Dec 7 of 7 in Drive and scheduled.
- 20 Dec: builds start in the Dhaka morning; READY: #92 part 1 8.8, part 2 8.4, UK 1 gram hallmark 8.5.
- Backlog: **63 headings not marked USED** (#91 and #94 already built, so 61 truly unused; floor 20 kept). [two-part] left after #92: #93, #101 to #104.

## Problems
- #91 and #94 built but not marked USED in backlog.md (A13 task 202612191555, 07:47 Dhaka today).
- BRL keeps gaining generic impressions with 0 clicks (4,490), frozen to 24 Dec.
- Social stats not refreshed since 10:36Z 19 Dec; TikTok 0 views on 22 videos.
- A47 still writes no status file (A09 reminded it).
- No clearly wasted schedule this run (A16 weekend run reported no event, correctly; it costs one run). A15, A17, A28, A30 stay paused.

## Needs the owner
- TikTok shows 0 views and 0 followers on 22 videos: please open the TikTok app and check the posts are public and not under review.
- Bing clicks and Instagram and Pinterest follower counts are not in the repo data.
- Profile, listing, newsletter and outreach drafts wait in ops/outbox/ for you to send.
