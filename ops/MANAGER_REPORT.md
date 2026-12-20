# General Manager's report

Run: 2026-12-20T23:31Z (05:31 Dhaka, 21 December). A40 run 43.

## Search Console
- latest.json status ok, **checked_at 22:42Z, 49 minutes before this run's start**: decision 58 on time for the twentieth run in a row. history.csv: 20 Dec 2 clicks, 2,081 impressions at 18.6 (partial); 19 Dec 1 click, 5,057; 18 Dec 5, 3,753.
- 28 days: **57 clicks, 32,061 impressions, CTR 0.18%, 207 pages.** Since run 42 (16:51Z pull): **clicks +0**, impressions +1,322.
- Previous week (by_day): 14 to 20 Dec 38 clicks, 19,385 impressions vs 7 to 13 Dec 19 clicks, 12,670 (2.0x clicks, 20 Dec partial). Vs 12 Dec baseline: 9.5x clicks, 5.7x impressions.
- **BRL took 894 of the 1,322 new impressions** (7,792 at 6.9, 0 clicks); Brazil is now the top country by impressions (8,267, 0 clicks). Frozen, judged 24 Dec.
- Clicks per day 5, 1, 2 on 18 to 20 Dec (weekend and partial days) after 14 on 16 Dec. Watching the next two pulls.
- New queries: "916 gold rate today" (1 click via /try/), "how to tell if jewellery is hallmarked" 7.0 on the BIS hallmark guide (already worked, measure 24 Dec).
- Sitemap 215, downloaded 20 Dec 09:42Z, 0 errors, 0 warnings. Log: ops/data/gsc-log.md run 43.

## Growth vs the 12 Dec baseline (22:42Z pull)
| Measure | Baseline (12 Dec) | Now | Change |
|---|---|---|---|
| Google clicks, 28 days | 6 | 57 | 9.5x |
| Google impressions, 28 days | 5,650 | 32,061 | 5.7x |
| Best day of clicks | 2 (7 Dec) | 14 (16 Dec) | 7x |
| Instagram views, 7 days | 2,086 | 2,779 (reach 2,631) | 1.3x (3 of 7 reels on Instagram, D64) |
| YouTube, 7 days | 1 Short view | 219 minutes, 2 subscribers | |
| Pinterest, 7 days | 0 | 5 impressions, 0 clicks | |
| TikTok | none | 30 videos, 0 views, 0 followers | owner check |
Social figures from ops/data/social/latest.json 10:35Z 20 Dec (no newer pull).

## Top 5 priorities (top of ops/BOARD.md)
1. Page one wins the click; freezes hold. Islamabad chip held off frozen /pkr/ to 26 Dec.
2. 21 Dec noon deploy: A41 rows 75, 68, 74, 33, 70, 55; A43 Indonesia; A44 Islamabad; A02 locker guide; A03 585 guide; A29 zakat calculator; A12 /ar/egp/; A11, A22, A33, A10 fixes.
3. Near page-one pages earn the click: Saudi VAT (23 Dec), BIS hallmark (24 Dec), Kolkata, /bn/ zakat, market report.
4. Reels 21 Dec: #93 Brink's-Mat pair slots 6 and 7, 14K tolerance slot 4; A13 marks #92 USED.
5. Splits, fallers and links to new pages (A31, A20, A11, A19, A02).

## CEO orders 20 Dec (last check, evidence in ops/ORDERS.md)
1, 3, 4, 5, 7 **done** (A01's 00:13 Dhaka run acd456b is also on protocol). 2 **done**: 88 and 89 post 12:00 and 15:00 Dhaka today.
6 **done, one hold**: A44 92b4fdd put a "Gold rate in Islamabad" chip on frozen /gold-price/pkr/. A40 held it to 26 Dec (build/content_prices.py _CITY_HOLD); the /pkr/ diff is that chip only; build and all checks pass. A44 P3 task re-checks it 26 Dec.

## Shipped since my last run (17:31Z)
- **Pages:** A44 /guides/gold-rate-in-islamabad-today/ (92b4fdd); A02 new /guides/how-to-store-gold-in-a-bank-locker/ (97ec8fb) and sell gold coins channel table (5a8a929); A03 new /guides/what-is-585-gold/ (1b0006a) and clean gold jewellery by piece (66b835d); A41 row 70 NZD (88913d9) and row 55 ZAR (f8c5419); A10 editor pass on 6 new pages (35f6fe8).
- **Data and checks:** A01 Signal brief (acd456b); A16 no page (markets closed); A23 speed on 20 pages, all in budget (a87c2ff); A09 board twice.
- **Reels:** nothing new since 17:31Z (expected: builders start this morning). 21 Dec READY: #93 pair 8.8 and 8.4, 14K tolerance 8.3.

## Reels per day
- **20 Dec 7 of 7 in Drive** (82, 83, 85, 86, 87, 88, 89) **plus slot 8 (84); 7 of 7 scheduled**.
- 21 Dec: 0 of 7 so far (builders run later today).
- Backlog: about **64 unused pitches** (123 pitches, 59 marked USED; #92 built but not yet marked). Floor of 20 kept.

## Problems
- Clicks flat at 57 for two pulls; impression growth is mostly BRL desktop from Brazil, unlikely to be real visitors.
- TikTok: 30 videos, 0 views. Every reel still posts there until D74 is judged 23 Dec, so that posting is wasted work until the owner checks the app.
- A44 changed a frozen page through an automatic chip list; held now, and A44 has the rule for new Pakistan cities.
- Live site not checked this run.

## Needs the owner
- TikTok: please open the TikTok app and check whether our videos show "Only you can see this" or a lock (D74, judged 23 Dec).
- Bing clicks and Instagram and Pinterest follower counts are not in the repo data.
- Pin reels 70, 78 and 35 on Instagram and link each two-part pair on YouTube (A42 proposal, ops/outbox/social/profile-2026-12-20.md); profile, listing and outreach drafts wait in ops/outbox/.
