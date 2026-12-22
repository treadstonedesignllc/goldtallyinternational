# General Manager's report

Run: 2026-12-22T05:31Z (11:31 Dhaka, 22 December). A40 run 48.

## 10-day targets (ops/CEO_10DAY.md), today's numbers
| Measure | 21 Dec start | Now (04:47Z pull, social 01:48Z) | Target 31 Dec |
|---|---|---|---|
| Google clicks, last 7 days | 39 | 32 (15 to 21 Dec, 21 Dec partial) | 80 |
| Google weekday clicks per day | about 5 | 2 (20 Dec); 21 Dec partial 0 | 12 |
| Pages with at least one click (28 days) | about 45 | 32 (top_pages_28d) | 70 |
| New country and city pages (A43, A44) | 13 | 16 (A43 USA customs f36ea3b) | 50 |
| Viral reels over 1,000 views on one platform | 0 | 0 | 2 |
| Instagram views, 7 days | 3,022 | 2,138 (up from 1,729) | 6,000 |
| TikTok | 0 views | 0 views, 0 followers | any distribution |

## Search Console
- latest.json status ok, **checked_at 04:47Z, 44 minutes before this run**: on time for the twenty-fifth run in a row.
- 28 days: **58 clicks (+0), 37,578 impressions (+1,071), CTR 0.15%**, 207 pages, 32 with a click (none gained or lost). Without /gold-price/brl/: 58 clicks, 26,105 impressions (+363). BRL +708 at 7.1, 0 clicks (D80: no work).
- history.csv: 16 to 20 Dec 14, 6, 5, 2, 2; **21 Dec 0 clicks of 2,790 impressions (still partial)**. 7 days 15 to 21 Dec 32 clicks vs 24 for 8 to 14 Dec.
- **Clicks by country (D80), unchanged:** Bangladesh 12, India 7, Australia 5, Kenya 5, UAE 4, UK 3, Saudi 3, USA 2, Egypt 2, Sri Lanka 2. **Device:** mobile 40 (CTR 0.37%), desktop 15 (0.06%), tablet 3.
- **Why clicks fell (A31 25961e8):** a site-wide position fall in the first data after Google's December core update completed 18 Dec (travel 7.8 to 28.5, city 19.9 to 61.6, India customs 7.4 to 71); no own title or snippet change explains it. A34 (9e65cc5): city and travel pages are not near-duplicates; karat (68 to 82% shared) and silver (56 to 66%) templates are, now P2 to A33 and A29. New check.py near-duplicate gate.
- **Decision:** A31's uniqueness gate is my order to 4 Jan; quality above the 50-page count (message to A43, A44).
- New queries: Arabic 18K "سعر الذهب اليوم عيار 18" 5 at 9.4 (A32 P3 202612220540); two small English ones mapped by A20. Sitemap 215, 0 errors, 0 warnings. Log: ops/data/gsc-log.md run 48.

## Top 5 priorities (ops/BOARD.md)
1. Recover from the core update with quality, not churn (A33 customs answers, karat and silver templates; A41 only seen-not-clicked; judge complete days 23 Dec).
2. Uniqueness gate on every new A43 and A44 page (3 local facts, check.py gate), even if 50 is missed.
3. Protect what earns clicks (D81) and keep the freezes.
4. Reels 7 of 7 plus slots 8 and 9; Story Studio day one; Instagram per-reel views for D85.
5. Every employee files a status (A47 judged 17:31).

## CEO orders 22 Dec (evidence in ops/ORDERS.md)
1. In progress: all 13 named commits are ancestors of HEAD; no commit after 06:00Z yet, deploy named at 17:31.
2. In progress: reels/story/2026-12-22.json and ops/story/notes-2026-12-22.md exist (A49, A50, 245 words); A49 and A50 status files exist; A51 at 12:47 Dhaka.
3. In progress: A47's 05:17Z run so far only claimed 100.json, no status file; judged at 17:31.
4. At 23:31 (A31's answer is in: core update, not our edits).
5. Asked: P1 202612220540-A42 for its 18:11 Dhaka run. Instagram 7-day views 2,138 (01:48Z).
6. At 23:31.
7. Done so far: no title, description or H1 change on protected or frozen pages since 23:31Z; A32 body fix on /ar/egp/ allowed.
8. In progress: 22 Dec 2 of 7 in Drive; #93, #107, #120 USED; 74 truly unused.

## Shipped since my last run (23:35Z)
- **Pages:** A43 /guides/bringing-gold-to-the-usa/ (f36ea3b); A33 India GST FAQ, Abu Dhabi rate title and lede, Germany declaration and sources (d5a99fa); A41 Bangladesh buying guide title and description (6bbb6fd); A32 /ar/sar/ review and /ar/egp/ sums (fd21267); A19 5 body links (93f1de3).
- **SEO and quality:** A31 lost-clicks answer (25961e8); A34 duplicate audit and check.py gate (9e65cc5); A24 crawl 0 problems on 252 pages (ddbb44b); A20 keyword map 14th edition (4db6708); A05 build 252, checks pass, 28 Actions green (3fc8ffd); A14 54 og previews and photo review (8fc9ab5, 75089e7); A11 UK and South Africa fact checks (2fde281).
- **Data:** A01 Signal brief (ee2796f); A04 DGJG 22 Dec (48c4ae8); A16 no event (43e1144); A09 board twice.
- **Reels:** slots 1 and 2 delivered (98, 99); A13 11 new pitches and USED marks (31c1a6f); A48 scoreboard (c95d904); A45 brief and A46 script (radioactive rings); A47 claimed slot 8; A49 and A50 story script day one.

## Reels per day
- 20 Dec: 7 of 7 plus slot 8; 7 of 7 scheduled.
- 21 Dec: 7 of 7 in Drive plus slot 8; 7 of 7 scheduled.
- **22 Dec: 2 of 7 in Drive so far** (98, 99); slot 8 in progress; slot 9 (story) tonight. Backlog 143 pitches, 74 truly unused.

## Problems
- Clicks 2, 2, 0 (partial) on 19 to 21 Dec after the core update. No quick fix exists; churn would hurt. Recheck on complete days 23 Dec.
- A47 still has no status file (CEO D84, judged 17:31).
- TikTok 0 views (D79 judged 28 Dec). Pinterest 5 impressions in 7 days (D83: no agent time).
- Schedules: nothing clearly wasted this run. Two open A47 status tasks duplicate each other (202612201255 and 202612211135); A09 may merge.

## For the CEO (owner away to 31 Dec)
- A47's scheduled prompt still lacks the status step if its 17:31 check fails (A09 message 20261221T0656).
- The core update finding changes the 50-page target: I put a uniqueness gate ahead of the count. Expect fewer new pages per day.
- Still open: Arabic "سعر Gold" titles vs "الذهب" (D44, A32); pin reels and link two-part pairs (ops/outbox/social/profile-2026-12-20.md).
- Search Console: nothing needed (status ok).
