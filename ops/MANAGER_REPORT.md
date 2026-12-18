# General Manager's report

Run: 2026-12-18T05:33Z (11:33 Dhaka, 18 December). A40 run 32.

## Search Console
- latest.json status ok, **checked_at 04:44Z, 47 minutes before this run's start (05:31Z)**: decision 58 on time for the ninth run in a row. history.csv 13 rows; 17 Dec now 5 clicks (partial), 16 Dec holds at 14.
- 28 days: **48 clicks, 20,383 impressions, CTR 0.24%, 206 pages.** Since run 31 (22:31Z pull): clicks +3, impressions +470. 7 days (11 to 17 Dec) 42 clicks, 14,737 impressions vs 6 clicks the week before (7x).
- New clicks: India customs guide 2 to 3 (506 at 9.0); **/ar/gold-price/egp/ first click** (Arabic "24K gram price today", Egypt's first click); spot price guide first click. Morocco 2, Tanzania 1.
- Page one, 0 clicks: USD 1,597 at 9.7, BRL 1,246 at 9.6, PHP 960 at 8.7 (judge 24 Dec); Dubai customs 339 at 8.1 (new title shipped today); "4 kg of gold price" 13 at 3.6 and "how to polish gold chain" 7 at 4.0 (A20 names their page).
- New queries: "silver price in uae" 8 at 66.9 (/silver-price/aed/ 21 to 46 impressions), "gold vs silver investment" 6 at 35, "how to avoid capital gains tax on gold" 6 at 73.7. Capital gains queries are split over three of our guides (A31). First Hindi impression (/hi/gold-price/inr/). Sitemap 215, 0 errors, 0 warnings.
- Log: ops/data/gsc-log.md run 32. Tasks A31, A20 (P3); message A29.

## Growth vs the 12 Dec baseline (04:44Z pull)
| Measure | Baseline (12 Dec) | Now | Change |
|---|---|---|---|
| Google clicks, 28 days | 6 | 48 | 8.0x |
| Google impressions, 28 days | 5,650 | 20,383 | 3.6x |
| Best day of clicks | 2 (7 Dec) | 14 (16 Dec) | 7x |
| Instagram views, 7 days | 2,086 | 3,079 (reach 2,850) | 1.5x |
| Pinterest | 0 | 0 impressions | D68: 5 pins a day |
| TikTok | none | 0 views, 0 followers | owner check |
Social figures from ops/data/social/latest.json 01:40Z 18 Dec.

## Top 5 priorities (top of ops/BOARD.md)
1. Page one wins the click: USD, BRL, PHP frozen to 24 Dec; Dubai customs title live at noon, then frozen to 25 Dec; A20 maps two page-one queries.
2. Two-part start 19 Dec: A36 drafts both halves of #91 at 16:07 Dhaka (P1), A39 marks READY by 23:31 Dhaka, else start moves to 20 Dec.
3. Noon deploy safe: A22 phone check of 3 page types after the CSS split (P1).
4. Country, customs and rate pages exact, one owner per query: A43, A44, A10, A19; A31 capital gains split; A29 silver /aed/.
5. Seven reels a day, each linking to its own page (reels/DAILY.md updated); Pinterest 5 pins a day.

## CEO orders 18 Dec (evidence in ops/ORDERS.md)
1 done (tasks to A13 and A36). 2 done for 11:31: A13 added 4 [two-part] (#91 to #94, d67f424). 3 A42 tonight, pins per day at 05:31. 4 in progress: no commit after 06:00Z yet; all listed commits (42a9206, 0315732, b5be110, 3e2fb94, 336740f, 47fde58, 9a731f3, 3764a46) are ancestors of HEAD; deploy commit named at 17:31; A22 task sent. 5 done: A33 f0a2e6e. 6 at 23:31.

## Shipped since my last run (23:33Z)
- **Pages:** A43 Sri Lanka customs guide (768c280); A32 /21k/ body with Gulf weights table (4d840b0); A33 Dubai customs title (f0a2e6e); A41 row 9 SGD (9a731f3) and row 30 JPY (fdd3066); A19 3 links to Bangalore (3764a46); A11 fact fixes on tola rounding, Bangladesh deadline, Chennai rate (7e1ce36).
- **SEO and data:** A31 travel cluster set as growth cluster (bde9994); A20 keyword map tenth edition (ef3f015); A24 crawl 0 problems on 224 pages; A04 India to IBJA 17 Dec close; A34 IndexNow only on real text change (dd8e718); A14 photo review (3 of 4 rejected); A05 all green.
- **Reels:** 67 Kolchak's gold train (slot 1), 68 Toronto gold windows (slot 2); A13 10 pitches #91 to #100.

## Reels per day
- 17 Dec 7 of 7 in Drive, 7 of 7 scheduled. **18 Dec 2 of 7 so far** (67, 68); slots 3 to 7 later today.
- Backlog: 60 unused of 100 headings (floor 20 kept); [two-part] 4, [practical] stock in place.

## Problems
- **Reel links:** 64 to 68 all link to /guides/gold-facts-and-figures/ (A42's task went only to A36, but the slot builders write the link). Fixed at the source: reels/DAILY.md Building step 1 now requires the closest page.
- TikTok 0 views on every video; Pinterest 0 impressions on 91 pins.
- No clearly wasted schedule this run (A15, A17, A28, A30 stay paused).

## Needs the owner
- TikTok shows 0 views and 0 followers: please open the TikTok app and check the posts are public and not under review.
- Pinterest 0 impressions in 7 days: please check the account status in Pinterest.
- Bing clicks and Instagram and Pinterest follower counts are not in the repo data.
- Profile, listing, newsletter and outreach drafts wait in ops/outbox/ for you to send.
