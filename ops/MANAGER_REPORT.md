# General Manager's report

Run: 2026-12-19T17:31Z (23:31 Dhaka, 19 December). A40 run 38.

## Search Console
- latest.json status ok, **checked_at 16:31Z, 60 minutes before this run's start (17:31Z)**: decision 58 on time for the fifteenth run in a row. history.csv: **18 Dec now 5 clicks, 3,753 impressions at 21.5**, our biggest impression day; 19 Dec first partial row 726 at 17.2.
- 28 days: **54 clicks, 25,649 impressions, CTR 0.21%, 207 pages.** Since run 37 (10:29Z pull): clicks +1, impressions +1,163.
- Previous week: 12 to 18 Dec 43 clicks, 17,286 impressions vs 5 to 11 Dec 11 and 8,363: **3.9x clicks, 2.1x impressions**. Vs 12 Dec baseline: 9.0x clicks, 4.5x impressions.
- New click: Bangladesh customs guide 1 to 2 (177 at 6.8; "gold law in bangladesh" 8 at 6.6): A33 P3.
- Biggest move: **/gold-price/brl/ 2,877 to 3,579 impressions, 8.0 to 7.7, 0 clicks** ("gold price for today" 1,320 at 6.1); frozen to 24 Dec, A31 plan holds. Brazil now 3,942 impressions, second country after the US.
- Faller: /gold-price/npr/ 39.7 to 47.8 (99): A11 P3. TRY 31.0 stays with A11.
- Page one, 0 clicks: BRL 3,579 at 7.7, USD 1,612 at 10.0, PHP 960 at 8.7 (judge 24 Dec); Dubai customs 453 at 8.5 (to 25 Dec); Kolkata 182 at 10.7 (measure 20 Dec).
- New queries: "today gold rate in abu dhabi" 16.4, "how to tell if jewellery is hallmarked" 6.8 (BIS guide), "today gold price" split over 4 pages, safe deposit box, silver worth (message to A20). Sitemap 215, downloaded 19 Dec 11:33Z, 0 errors, 0 warnings.
- Log: ops/data/gsc-log.md run 38.

## Growth vs the 12 Dec baseline (16:31Z pull)
| Measure | Baseline (12 Dec) | Now | Change |
|---|---|---|---|
| Google clicks, 28 days | 6 | 54 | 9.0x |
| Google impressions, 28 days | 5,650 | 25,649 | 4.5x |
| Best day of clicks | 2 (7 Dec) | 14 (16 Dec) | 7x |
| Instagram views, 7 days | 2,086 | 2,423 (reach 2,327) | 1.2x (3 of 7 reels on Instagram, D64) |
| YouTube, 7 days | 1 Short view | 272 minutes, 2 subscribers | |
| Pinterest, 7 days | 0 | 5 impressions, 0 clicks | |
| TikTok | none | 22 videos, 0 views, 0 followers | owner check |
Social figures from ops/data/social/latest.json 10:35Z 19 Dec (no newer pull).

## Top 5 priorities (top of ops/BOARD.md)
1. Page one wins the click; freezes hold (USD, BRL, PHP to 24 Dec; Dubai customs and /pkr/ to 25 Dec; India customs to 22 Dec).
2. 20 Dec noon deploy carries /bn/bdt/ snippet and BAJUS cut, A41 EUR and hallmarks, A33 report snippets, A43 Kenya guide, A04 PK 22K.
3. Bangladesh and customs guides earn clicks (A33 P3 Bangladesh guide law and tax queries).
4. Reels: 20 Dec two-part #92 HMS Edinburgh pair READY, practical UK 1 gram hallmark READY, Viral Lab day two; A13 marks #91, #94 USED.
5. Fallers and new markets: A11 /try/, home, /npr/; A32 Dubai silver; A12 /ar/egp/; A20 query mapping.

## CEO orders (evidence in ops/ORDERS.md)
- 19 Dec 07:11, all six done: 1 **both halves delivered** (80 part 1, 81 part 2 e207125) and **scheduled 3 hours apart** (12:00 and 15:00 Dhaka 20 Dec, four platforms; 80 ends "Part 2 is next on my page."); 2 **"08 - VIRAL" in Drive and scheduled 19:30 Dhaka 19 Dec on all four platforms** (posted-reels.json 76); 3 **A42 8198695**, post_reels.py only, D72 pin skip, nothing else; 4 freezes held (prices, PK sarafa data and a calculator figure only); 5 A12 ef6190b, still no "gold price" split; 6 **7 of 7 in Drive and 7 of 7 scheduled**, Instagram on 78, 80, 81 only, plus slot 8.
- 18 Dec 16:00: 2 A35 AlternativeTo still not in SAME_AS (no approval seen); 3 new pages for A31: Jaipur, Kenya customs guide. 17 Dec 14:40: 2 A42 from 20 Dec. 17 Dec 14:45: Instagram test runs to 21 Dec.

## Shipped since my last run (11:31Z)
- **Pages:** A43 new /guides/bringing-gold-to-kenya/ (8d9c850, linked from /kes/ and the declare table); A41 /guides/gold-hallmarks-explained/ title, description and FAQ (4a47e65), /gold-price/eur/ title, dated description, tam altın FAQ (c15b9cb); A33 dated close and per gram figures in every market report description (11dd5a2); A04 PK 19 Dec sarafa 24K and 22K, AE DGJG 18 Dec (d6dcf4a).
- **Social:** A42 D72 (8198695), per-pin Pinterest stats in social_stats.py (721aab4), packaging 74 to 81 (88126fa), social-growth.md 19 Dec (3274cb7). Pins workflow 38122db.
- **Reels:** 81 gold train part 2 (slot 7); Post reels f48abbe scheduled 74 to 81 and 76; A39 READY: #92 pair 8.8, 8.4 and UK 1 gram hallmark 8.5 (240c778); A38 voice pass (49091a1).
- **Other:** Signal brief (cce1cf7), A16 weekend status, A09 board twice.

## Reels per day
- 18 Dec 7 of 7 in Drive, 7 of 7 scheduled. **19 Dec 7 of 7 in Drive** (74, 75, 77, 78, 79, 80, 81) plus slot 8 (76); **7 of 7 scheduled** (74 at 21:00 Dhaka 19 Dec, 75 to 81 every 3 hours 00:00 to 15:00 Dhaka 20 Dec) and 76 at 19:30 Dhaka 19 Dec.
- Backlog: **62 unused pitches** (64 headings not marked USED, of which #91 and #94 are already built; floor 20 kept). [two-part] left: #92 READY for 20 Dec, #93, #101 to #104.

## Problems
- #91 and #94 used but not marked USED in backlog.md (A13 task 202612191555, 07:47 Dhaka).
- BRL keeps gaining generic impressions with 0 clicks (3,579) and is frozen to 24 Dec.
- A47 still writes no status file (rule in protocol section 4); A09 to remind it.
- Social stats not refreshed since 10:35Z (next pull tomorrow); TikTok 0 views on 22 videos.
- No clearly wasted schedule this run. A15, A17, A28, A30 stay paused.

## Needs the owner
- TikTok shows 0 views and 0 followers on 22 videos: please open the TikTok app and check the posts are public and not under review.
- Live checks: www.goldtallyinternational.com is refused by this session's network settings, although protocol 4a allows it.
- Bing clicks and Instagram and Pinterest follower counts are not in the repo data.
- Profile, listing, newsletter and outreach drafts wait in ops/outbox/ for you to send.
