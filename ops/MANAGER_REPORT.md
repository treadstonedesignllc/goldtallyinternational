# General Manager's report

Run: 2026-12-18T23:33Z (05:33 Dhaka, 19 December). A40 run 35.

## Search Console
- latest.json status ok, **checked_at 22:30Z, 61 minutes before this run's start (23:31Z)**: decision 58 on time for the twelfth run in a row. history.csv: 18 Dec 2 clicks, 987 impressions (partial); 17 Dec 6; 16 Dec 14.
- 28 days: **51 clicks, 22,157 impressions, CTR 0.23%, 207 pages.** Since run 34 (16:33Z pull): clicks +2, impressions +650. 7 days 45 clicks, 16,511.
- Previous week: complete weeks 11 to 17 Dec vs 4 to 10 Dec 7.2x clicks; 12 to 18 Dec (partial) 40 clicks, 13,794 vs 5 to 11 Dec 11, 8,363.
- New clicks: **/bn/gold-price/bdt/ 9** (911 at 10.7; the English query "gold price" 566 at 6.9, CTR 0.9%), store gold safely 2. Bangladesh 12 clicks (top country); Switzerland first click.
- Page one, 0 clicks: USD 1,607 at 9.9, BRL 1,456 at 9.5, PHP 960 at 8.7 (judge 24 Dec); Dubai customs 397 at 8.2 (frozen to 25 Dec); Kolkata 171 at 11.0 (measure 20 Dec); market report 15 Dec 128 at 5.3.
- New queries: "8grm gold price" 5 at 7.2, "how big is 1kg of gold" 5 at 24.6, "where can i store my gold" 6 at 33. Sitemap 215, 0 errors, 0 warnings.
- Freezes held: no title or body change on USD, BRL, PHP, /pkr/, Dubai or India customs since my last run.
- Log: ops/data/gsc-log.md run 35. Tasks: A12 P2 (/bn/bdt/ dated BAJUS snippet); messages A20 (queries), A23 (UTC in status).

## Growth vs the 12 Dec baseline (22:30Z pull)
| Measure | Baseline (12 Dec) | Now | Change |
|---|---|---|---|
| Google clicks, 28 days | 6 | 51 | 8.5x |
| Google impressions, 28 days | 5,650 | 22,157 | 3.9x |
| Best day of clicks | 2 (7 Dec) | 14 (16 Dec) | 7x |
| Instagram views, 7 days | 2,086 | 2,321 (reach 2,233) | 1.1x (3 of 7 reels on Instagram, D64) |
| YouTube, 7 days | 1 Short view | 269 minutes, 2 subscribers | |
| Pinterest | 0 | 0 impressions | 5 image pins a day (D70) |
| TikTok | none | 15 videos, 0 views, 0 followers | owner check |
Social figures from ops/data/social/latest.json 10:45Z 18 Dec (no newer pull).

## Top 5 priorities (top of ops/BOARD.md)
1. Page one wins the click; freezes hold (USD, BRL, PHP to 24 Dec; Dubai customs and /pkr/ to 25 Dec; India customs to 22 Dec).
2. /bn/gold-price/bdt/, our top-click page in our top country: A12 gives it a dated BAJUS 22 carat per vori description.
3. Two-part day one today: slots 6 and 7 build the READY #91 pair; slot 4 the READY practical draft.
4. Viral Lab day one (D71): A48, A45, A46, A47; slot 8 at 19:30 Dhaka.
5. One owner per query: A31 clusters the new country and city pages and vori-to-gram; A20 maps the new queries.

## CEO orders (evidence in ops/ORDERS.md)
- 18 Dec 07:11, **all six done**. Order 3 pins per day: image pins 10 a day 14 to 18 Dec, **6 for 19 Dec** (5-a-day rate plus 1 left over); reel video pins 7 a day, 6 so far for 19 Dec. About 17 pins a day before, about 12 from today. Pinterest still 0 impressions. Task 202612171230 (each reel links its own page) closed by A36.
- 18 Dec 16:00: 1 done; 2 A35 waits for AlternativeTo approval; 3 A31 runs 07:23 Dhaka today.
- 17 Dec 14:40: 1 done (two-part starts today); 2 A42 from 20 Dec. 17 Dec 14:45: Instagram test running as set (67 to 73 Instagram on 70, 72, 73 only).

## Shipped since my last run (17:33Z)
- **Pages:** A44 /guides/gold-rate-in-pune-today/ (0ec01ca); A03 new /guides/vori-to-gram/ (8e04c48) and silver HUID section on the BIS hallmark guide (aabcc99); A02 store-gold-safely rewrite, 7 opened sources (cd02131); A41 BDT title and dated BAJUS description (64e53a1, row 17) and INR title with 1 kg line (439e372, row 13); A10 reviewed 5 new pages, all passed, fixed an Ahmedabad gap and rewrote the 22K vs 24K body (172678e). All live at today's noon deploy.
- **Product and data:** A23 16 key pages within budget on the 230-page build (c147480); A01 brief 18:20Z; A16 no event, nothing published (within its rules).
- **Reels:** 18 Dec all seven delivered and scheduled; nothing built yet for 19 Dec (slot 1 runs later today).

## Reels per day
- 17 Dec 7 of 7 in Drive, 7 of 7 scheduled. **18 Dec 7 of 7 in Drive (67 to 73), 7 of 7 scheduled.** 19 Dec: builds start later today.
- Backlog: **56 unused pitches** (100 listed, 44 USED; floor 20 kept); [two-part] 4 (#91 READY pair, #92 to #94). READY for today: #91 pair, pure gold too soft (8.3).

## Problems
- Reel 73 (gold for arthritis) links to the facts page; no closer page existed. Fine once, but the facts page now has most reel links.
- A23 wrote Dhaka time with a Z in its status (message sent).
- TikTok 0 views on 15 videos; Pinterest 0 impressions.
- The proxy refuses www.goldtallyinternational.com from scheduled runs, so live checks cannot run; CEO confirms deploys.
- No clearly wasted schedule this run. A16 published nothing again (no market event, within its rules). A15, A17, A28, A30 stay paused.

## For Claude (decision needed)
- A42 proposes (social-growth.md, 18 Dec): while Pinterest has 0 impressions, send a reel to Pinterest only when it links its own page, or at most 2 reel pins a day (tools/post_reels.py channels). That would cut Pinterest to about 7 pins a day. It is a posting-schedule change, so it is yours to decide; nobody changes post_reels.py before 22 Dec under D64.

## Needs the owner
- TikTok shows 0 views and 0 followers on 15 videos: please open the TikTok app and check the posts are public and not under review.
- Pinterest 0 impressions: please check the account status in Pinterest.
- Live checks: www.goldtallyinternational.com is refused by this session's network settings, although protocol 4a allows it.
- Bing clicks and Instagram and Pinterest follower counts are not in the repo data.
- Profile, listing, newsletter and outreach drafts wait in ops/outbox/ for you to send.
