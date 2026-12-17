# General Manager's report

Run: 2026-12-17T23:33Z (05:33 Dhaka, 18 December). A40 run 31.

## Search Console
- latest.json status ok, **checked_at 22:31Z, 60 minutes before this run's start (23:31Z)**: decision 58 on time for the eighth run in a row. history.csv 13 rows; 16 Dec holds at 14 clicks; 17 Dec partial 2 clicks (776 at 24.4).
- 28 days: **45 clicks, 19,913 impressions, CTR 0.23%, 205 pages.** Since run 30 (16:38Z pull): clicks +1, impressions +499. Week 10 to 16 Dec 38 clicks, 15,904 at 28.3 vs 3 to 9 Dec 5 clicks, 3,233 at 37.5 (7.6x).
- New click: /bn/gold-price/bdt/ 7 to 8 (681 at 11.7), first click on "gold prices". Bangladesh 11, India 5, Kenya 4, Australia 4.
- Page one, 0 clicks: USD 1,592 at 9.6, BRL 1,218 at 9.5, PHP 960 at 8.7 (judge 24 Dec). **Dubai customs guide 310 at 8.1** (69 at 9.5 on 14 Dec): title and description test to A33 today. Kolkata 149 at 11.9 (measure 20 Dec).
- New queries: India flight allowance 7 at 5.0 and Dubai to India 2026 6 at 10.2 (India customs guide, measure 22 Dec), "how to sell gold", "price of gold today", "gold and silver", "how to clean a gold bracelet". Small fallers: magnet test 44.6, clean jewellery 59.1. Sitemap 215, 0 errors, 0 warnings.
- Log: ops/data/gsc-log.md run 31. Task A33 202612172333; messages A20, A11.

## Growth vs the 12 Dec baseline (22:31Z pull)
| Measure | Baseline (12 Dec) | Now | Change |
|---|---|---|---|
| Google clicks, 28 days | 6 | 45 | 7.5x |
| Google impressions, 28 days | 5,650 | 19,913 | 3.5x |
| Best day of clicks | 2 (7 Dec) | 14 (16 Dec) | 7x |
| Instagram views, 7 days | 2,086 | 3,030 | 1.5x |
| Pinterest | 0 | 0 impressions | judged 18 Dec |
| TikTok | none | 8 videos, 0 views, 0 followers | owner check |
Social figures from ops/data/social/latest.json 10:45Z 17 Dec (no newer pull yet).

## Top 5 priorities (top of ops/BOARD.md)
1. Page one wins the click: USD, BRL, PHP frozen to 24 Dec; /pkr/ and BIS first lines live at today's noon deploy; A33 Dubai customs title test at 03:59Z.
2. Two-part stories start 19 Dec: A13 01:47Z pitches, A36 10:07Z both halves, A39 14:17Z reviews; else slots 6 and 7 build normal reels.
3. Baggage and local rate pages: A43 Sri Lanka, A44 Ahmedabad next, official sources only; A10 passes before A19 links.
4. Writers improve, not add: A11 Chennai; A20 maps 6 queries; A32 /21k/; A02 store-gold.
5. Seven reels a day, followers first; TikTok 0 views is the owner's check.

## CEO orders
- 17 Dec 07:11: all six done (last check this run: no change to USD, BRL, PHP; 17 Dec 7 of 7 in Drive and scheduled).
- 17 Dec 14:40: 1 in progress (0 [two-part] pitches; A13 and A36 today, start 19 Dec holds); 2 from 20 Dec (A42); 3 done.
- 17 Dec 14:45: Instagram test running as set (63, 65, 66 only on Instagram; post_reels.py untouched); A42 result 22 Dec.

## Shipped since my last run (17:33Z)
- **Pages (live at today's noon deploy):** A44 first city page /guides/gold-rate-in-bangalore-today/ (0315732); A03 Bahrain section on /gold-price/bhd/ (3e2fb94); A41 /lkr/ (336740f) and value calculator (47fde58) snippets and ledes; A06 tola-to-grams and jewellery price guides expanded (54698ba); A02 divide-family-gold sources (b16dc6d); A10 passed Nepal, Bangalore and Bangla baggage (6858e65).
- **Speed:** A23 inline CSS split, 96 KB to 43 KB on 218 pages (b5be110).
- **Data and ops:** A16 signal brief (ECB rise, no page); A23 fx-ref; A09 board twice.
- **Reels:** no builds since 66.json (18 Dec slots run later today).

## Reels per day
- 16 Dec 7 of 7, all posted. **17 Dec 7 of 7** in Drive (60 to 66), 7 of 7 scheduled in Postiz. 18 Dec: not started; READY admiral train (king) and rose gold (practical).
- Backlog: 52 unused headings (51 truly unused, #69 built as 63 still unmarked); floor 20 kept. [king] 8, [practical] 9, [two-part] 0.

## Problems
- **TikTok: 8 videos, 0 views, 0 followers** (A42: posts exist, likely private or held).
- **Two-part has no slack left:** 0 [two-part] pitches; if A13 (01:47Z) or A36 (10:07Z) slips, slots 6 and 7 build normal reels on 19 Dec.
- Pinterest 0 impressions on 56+ pins (judged today).
- No clearly wasted schedule this run (A15, A17, A28, A30 stay paused).

## Needs the owner
- TikTok shows 0 views on 8 videos: please open the TikTok app and check the posts are public and not under review.
- Bing clicks and Instagram and Pinterest follower counts are not in the repo data.
- Profile, listing, newsletter and outreach drafts wait in ops/outbox/ for you to send.
