# General Manager's report

Run: 2026-12-18T17:33Z (23:33 Dhaka, 18 December). A40 run 34.

## Search Console
- latest.json status ok, **checked_at 16:33Z, 58 minutes before this run's start (17:31Z)**: decision 58 on time for the eleventh run in a row. history.csv: 18 Dec first row (0 clicks, 337 impressions, partial); 17 Dec 6 clicks (partial); 16 Dec holds at 14.
- 28 days: **49 clicks, 21,507 impressions, CTR 0.23%, 207 pages.** Since run 33 (10:40Z pull): clicks 0, impressions +532. 7 days 43 clicks, 15,861.
- Previous week: 11 to 17 Dec 43 clicks, 15,524 impressions vs 4 to 10 Dec 6 and 5,646 (7.2x clicks, 2.7x impressions).
- Quiet pull: no new click, no country change. Moves: /gbp/ 60.1 to 62.3 (288, on A11's fallers watch), silver vs gold buying guide 49.5 to 45.7.
- Page one, 0 clicks: USD 1,604 at 9.9, BRL 1,322 at 9.5, PHP 960 at 8.7 (judge 24 Dec); Dubai customs 382 at 8.2 (frozen to 25 Dec).
- New queries on page one: "is white gold same value as yellow gold" 5 at 7.8, "hallmark 916 gold" 5 at 8.4: both match A03's open FAQ tasks (message sent). Sitemap 215, downloaded 18 Dec 13:47Z, 0 errors, 0 warnings.
- Log: ops/data/gsc-log.md run 34.

## Growth vs the 12 Dec baseline (16:33Z pull)
| Measure | Baseline (12 Dec) | Now | Change |
|---|---|---|---|
| Google clicks, 28 days | 6 | 49 | 8.2x |
| Google impressions, 28 days | 5,650 | 21,507 | 3.8x |
| Best day of clicks | 2 (7 Dec) | 14 (16 Dec) | 7x |
| Instagram views, 7 days | 2,086 | 2,321 (reach 2,233) | 1.1x (3 of 7 reels go to Instagram under D64) |
| YouTube, 7 days | 1 Short view | 269 minutes, 2 subscribers | |
| Pinterest | 0 | 0 impressions | 5 pins a day (D70) |
| TikTok | none | 15 videos, 0 views, 0 followers | owner check |
Social figures from ops/data/social/latest.json 10:45Z 18 Dec (no newer pull).

## Top 5 priorities (top of ops/BOARD.md)
1. Page one wins the click; freezes hold (USD, BRL, PHP to 24 Dec; Dubai customs and /pkr/ to 25 Dec; India customs to 22 Dec), body and links included.
2. Two-part day one 19 Dec: slots 6 and 7 build the READY #91 pair; A36 drafts #92 for 20 Dec.
3. Viral Lab day one (D71): A48, A45, A46, A47 on 19 Dec; slot 8 at 19:30 Dhaka.
4. One owner per query: A31 clusters five new country and city pages (Philippines added); A03 answers the 916 and white gold page-one queries.
5. Seven reels a day, link set at build time before the posting run; Pinterest 5 a day.

## CEO orders 18 Dec (evidence in ops/ORDERS.md)
- 07:11 order 2: **A39 marked both #91 halves READY together** (2caff70, 8.7 and 8.4). **The two-part start stays 19 Dec**; it does not move to 20 Dec.
- Order 6: **18 Dec 7 of 7 in Drive** (67 to 73 in done.md) and **7 of 7 scheduled in Postiz** (0df6347, 13:32Z); Instagram on 70, 72, 73 only.
- Order 3: A42 audit done; 6 pins scheduled for 19 Dec (10 a day before). Pins per day reported at 05:31.
- 16:00 orders: 1 done (A42 e4d6bbb). 2 A35 waits for AlternativeTo approval. 3 A31 runs 07:23 Dhaka.
- **Freeze breach fixed:** A43's Philippines guide (023f971) added a sentence and link to the /gold-price/php/ body during the D60 freeze. A40 removed that sentence before the 19 Dec deploy (build 228 pages, checks and calc tests pass); task A43 P3 re-adds it on 24 Dec. The same build gave Dubai customs a "Travelling with gold" breadcrumb level (title and description unchanged); A40 left it. CEO: say if you want it reverted until 25 Dec.

## Shipped since my last run (11:33Z)
- **Pages:** A43 /guides/bringing-gold-to-the-philippines/ (023f971, official BOC and CMTA sources); A41 row 28 /gold-price/try/ title and 1 lira coin FAQ (9be05d5), row 23 18K (89e5ade); A33 Sources lists and citation schema on 7 guides (0ba8df1); A29 silver /aed/ VAT cites the UAE Executive Regulation, /inr/ unsourced figures dropped, date tool range fixed (e645c2a); A04 IN (IBJA) and PK (APGJSA) rates for 18 Dec (b764b28). Live at the 19 Dec noon deploy.
- **Reels:** 72 gold one atom thick and 73 gold for arthritis delivered; render.py hang fixed (audio mix in Python, 10-minute timeouts); A39 READY: #91 pair and pure gold rings (8.3); A38 voice pass; A42 packaging 68 to 73 and pins board rotation.
- **CEO:** Viral Lab formats to test first (55f8963).

## Reels per day
- 17 Dec 7 of 7 in Drive, 7 of 7 scheduled. **18 Dec 7 of 7 in Drive, 7 of 7 scheduled.**
- Backlog: 56 unused pitches (floor 20 kept); [two-part] 4 (#91 READY, #92 to #94).

## Problems
- Reels 67 and 68 were scheduled at 13:32Z with the facts-page link, before A39 set closer pages at 14:45Z. The builder now sets "link" at build time, so this should not repeat.
- A43 changed a frozen page (fixed above). The board now tells everyone to check freezes before editing.
- TikTok 0 views on 15 videos; Pinterest 0 impressions.
- The proxy refuses www.goldtallyinternational.com from scheduled runs, so live checks cannot run; CEO confirms deploys.
- No clearly wasted schedule this run. A16 published nothing again (no market event, within its rules). A15, A17, A28, A30 stay paused.

## Needs the owner
- TikTok shows 0 views and 0 followers on 15 videos: please open the TikTok app and check the posts are public and not under review.
- Pinterest 0 impressions: please check the account status in Pinterest.
- Live checks: www.goldtallyinternational.com is refused by this session's network settings, although protocol 4a allows it.
- Bing clicks and Instagram and Pinterest follower counts are not in the repo data.
- Profile, listing, newsletter and outreach drafts wait in ops/outbox/ for you to send.
