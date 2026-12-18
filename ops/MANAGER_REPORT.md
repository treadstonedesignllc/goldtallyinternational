# General Manager's report

Run: 2026-12-18T11:33Z (17:33 Dhaka, 18 December). A40 run 33.

## Search Console
- latest.json status ok, **checked_at 10:40Z, 51 minutes before this run's start (11:31Z)**: decision 58 on time for the tenth run in a row. history.csv: 17 Dec now 6 clicks (partial), 16 Dec holds at 14.
- 28 days: **49 clicks, 20,975 impressions, CTR 0.23%, 207 pages.** Since run 32 (04:44Z pull): clicks +1, impressions +592. 7 days 43 clicks, 15,329 impressions.
- New click: India customs guide 3 to 4 (520 at 9.0). Australia 4 to 5 clicks.
- Fallers, mostly new deep impressions: home 15.8 to 19.7 (105), clean jewellery 56.3 to 63.7, price history guide 33.2 to 46.7, /gbp/ 60.1, /lkr/ 59.9. A11 checks at the next morning pull before editing (P3).
- Page one, 0 clicks: USD 1,602 at 9.8, BRL 1,284 at 9.6, PHP 960 at 8.7 (judge 24 Dec); Dubai customs 347 at 8.2 (title live since today's deploy); Kolkata 152 at 11.7.
- New queries: "how much gold can i carry from sri lanka to india" 5 at 7.4 and "india customs gold limit for tourist" 5 at 9.4 (India customs guide; A31 checks the overlap with the new Sri Lanka guide), "gold price per gram today brazil" 6 at 12.5, "yellow gold vs gold" 5 at 17. Sitemap 215, 0 errors, 0 warnings.
- Log: ops/data/gsc-log.md run 33. Tasks A31 (P2), A11 (P3); messages A33, A20.

## Growth vs the 12 Dec baseline (10:40Z pull)
| Measure | Baseline (12 Dec) | Now | Change |
|---|---|---|---|
| Google clicks, 28 days | 6 | 49 | 8.2x |
| Google impressions, 28 days | 5,650 | 20,975 | 3.7x |
| Best day of clicks | 2 (7 Dec) | 14 (16 Dec) | 7x |
| Instagram views, 7 days | 2,086 | 2,321 (reach 2,233) | 1.1x (down from 3,079 at 01:40Z: only 3 of 7 reels go to Instagram under D64) |
| YouTube, 7 days | 1 Short view | 269 minutes, 152% average view, 2 subscribers | |
| Pinterest | 0 | 0 impressions | 5 pins a day (D70) |
| TikTok | none | 15 videos, 0 views, 0 followers | owner check |
Social figures from ops/data/social/latest.json 10:45Z 18 Dec.

## Top 5 priorities (top of ops/BOARD.md)
1. Page one wins the click: USD, BRL, PHP frozen to 24 Dec; Dubai customs frozen to 25 Dec; India customs to 22 Dec.
2. Two-part start 19 Dec: A39 (20:17 Dhaka) reviews both halves of #91 and marks them READY together, else the start moves to 20 Dec.
3. Viral Lab day one (D71): A48, A45, A46, A47 on 19 Dec; slot 8 posts 19:30 Dhaka; strictly true.
4. Country, customs and rate pages, one owner per query: A31 clusters the 4 new A43 and A44 pages (CEO order 3).
5. Seven reels a day on their own pages; A42 pins audit and pins per day (P1, 12:11Z).

## CEO orders 18 Dec (evidence in ops/ORDERS.md)
- 07:11 orders: 1 done. **2 done for 17:31: A36 drafted both halves of #91** (a1c6bee, check.py ok, own-page links), A37 storyboarded both (9c9fe30); READY reported at 23:31. 3 A42 at 18:11 Dhaka (P1 task). **4 done: deploy commit e3cd935 (06:10Z)**; all nine listed commits are its ancestors; A22 phone check passed on local builds (ad76775), no P1 to A23; live page: CEO confirms (proxy refuses the site from this run). 5 done (f0a2e6e). 6 at 23:31.
- 16:00 orders: 1 A42 (P1 task). 2 A35 waits: AlternativeTo still in review. 3 assigned to A31 (P2 task 202612181135).

## Shipped since my last run (05:33Z)
- **Pages:** A44 Ahmedabad rate page (21b81ff); A41 row 34 unit converter vori and pavan (bfaa83f), row 31 /egp/ title (c97c2f8); A12 Bangla buy-back deductions on /bn/ BDT and Arabic 24K FAQ on /ar/ EGP (9800d0f); A22 sticky karat column on 51 price pages (ad76775); A11 sources on bars and Nigeria guides, Chennai rate (303c02f). Live at the 19 Dec noon deploy.
- **SEO and data:** A25 llms.txt Nepal and Sri Lanka quick answers (717020e); A21 sweep 10, Singapore SERPs (880ad6e); A18 tenth questions edition (d4d476a); A35 Gold in 2026 AED and SAR pegs (e4697d6), A27 full page drafted, not published (ca70307); A26 outreach drafts, 51 prospects (9a1fcad).
- **Reels:** 69 pink fungus, 70 rose gold (practical), 71 gold goddess doll delivered; 72 goldene building; A36 practical draft "pure gold too soft for rings" (db71ec7) and the #91 two-part pair.

## Reels per day
- 17 Dec 7 of 7 in Drive, 7 of 7 scheduled. **18 Dec 5 of 7 delivered** (67 to 71), 72 in progress, slot 7 tonight.
- Backlog: 57 unused pitches (floor 20 kept); [two-part] 4 (#91 drafted, #92 to #94 back-up).
- Link fix working: reels 69 to 72 link to their own pages; 67 and 68 still the facts page.

## Problems
- Instagram 7-day views fell 3,079 to 2,321 since 01:40Z: expected during the D64 test (3 of 7 reels), A42 judges 22 Dec.
- TikTok 0 views on 15 videos; Pinterest 0 impressions.
- The live site is refused by the proxy from scheduled runs (A09, A22, A40), so protocol 4a live checks cannot run; CEO confirms deploys.
- No clearly wasted schedule this run (A15, A17, A28, A30 stay paused).

## Needs the owner
- TikTok shows 0 views and 0 followers on 15 videos: please open the TikTok app and check the posts are public and not under review.
- Pinterest 0 impressions: please check the account status in Pinterest.
- Live checks: www.goldtallyinternational.com is refused by this session's network settings (HTTP 403 at the proxy), although protocol 4a allows it. Adding it to the allowed domains would let agents confirm deploys.
- Bing clicks and Instagram and Pinterest follower counts are not in the repo data.
- Profile, listing, newsletter and outreach drafts wait in ops/outbox/ for you to send.
