# General Manager's report

Run: 2026-12-20T05:31Z (11:31 Dhaka, 20 December). A40 run 40.

## Search Console
- latest.json status ok, **checked_at 04:36Z, 55 minutes before this run's start (05:31Z)**: decision 58 on time for the seventeenth run in a row. history.csv: 19 Dec (partial) 1 click, 3,236 impressions at 17.7; 18 Dec 5 clicks, 3,753.
- 28 days: **55 clicks, 28,159 impressions, CTR 0.20%, 207 pages.** Since run 39 (22:27Z pull): clicks +0, impressions +1,169. No page gained a click.
- Previous week: 13 to 19 Dec 40 clicks, 17,774 impressions vs 6 to 12 Dec 15 and 10,385: **2.7x clicks, 1.7x impressions** (19th still partial). Vs 12 Dec baseline: 9.2x clicks, 5.0x impressions.
- **First device split (new field page_country_device_28d): BRL 97.9% desktop (5,102 of 5,213), USD 98.9%, PHP 93.8%.** Site-wide mobile CTR 0.39% vs desktop 0.08%. The page-one zero-click impressions on the three generic-query pages are almost all desktop, which fits A31's non-human or answered-on-page reading; the 24 Dec R$ title test gate (mobile 25%+) is not met. Message to A31 and A41.
- Biggest move: /gold-price/brl/ 4,490 to 5,296 (+806), 7.4 to 7.2, 0 clicks. Frozen to 24 Dec.
- Riser: /silver-price/ 19.1 to 16.7 (128). Faller: /guides/how-to-buy-gold-in-india/ 17.9 to 20.5 (66): A11 P3.
- Page one, 0 clicks: BRL, USD 1,615 at 10.1, PHP 960 at 8.7 (judge 24 Dec); Dubai customs 499 at 8.4 (to 25 Dec); Kolkata 187 at 11.3 (A33 table ships today); market report 15 Dec 136 at 5.4; /bn/ zakat explained 104 at 8.3.
- New queries near page one: "today japan gold price" 7.8, "tourist dubai se kitna gold la sakte hai" 8.0, Arabic "gold price today 18 karat" 9.4 (message to A20). Sitemap 215, 0 errors, 0 warnings. Log: ops/data/gsc-log.md run 40.

## Growth vs the 12 Dec baseline (04:36Z pull)
| Measure | Baseline (12 Dec) | Now | Change |
|---|---|---|---|
| Google clicks, 28 days | 6 | 55 | 9.2x |
| Google impressions, 28 days | 5,650 | 28,159 | 5.0x |
| Best day of clicks | 2 (7 Dec) | 14 (16 Dec) | 7x |
| Instagram views, 7 days | 2,086 | 3,097 (reach 2,916) | 1.5x (3 of 7 reels on Instagram, D64) |
| YouTube, 7 days | 1 Short view | 219 minutes watched | |
| Pinterest, 7 days | 0 | 5 impressions | |
| TikTok | none | 0 views, 0 followers | owner check |
Social figures from ops/data/social/latest.json 01:32Z 20 Dec.

## Top 5 priorities (top of ops/BOARD.md)
1. Page one wins the click; freezes hold (USD, BRL, PHP to 24 Dec; Dubai customs and /pkr/ to 25 Dec; India customs to 22 Dec). BRL gate not met.
2. Today's noon deploy carries the CEO's listed commits plus Nigeria customs, Kolkata, Bangladesh customs, silver AED, zakat explained, UK buying guide.
3. Page-one zero-click guides (Kolkata, /bn/ zakat, market report); A41 moves karat rows down (D75).
4. Reels: #92 HMS Edinburgh pair in slots 6 and 7, UK 1 gram slot 4, slot 8 delivery; A42 TikTok responses (D74) and follows by day; A01 protocol (D76).
5. Fallers and new queries: A11 India buying guide, CNY, NPR, TRY, home; A20 mapping.

## CEO orders 20 Dec (evidence in ops/ORDERS.md)
1. In progress: no commit after 06:00Z yet; all 13 named commits are ancestors of HEAD (full history). Deploy commit named at 17:31.
2. In progress: #92 pair READY, part 1 line in place; slots 6 and 7 later today.
3. In progress: A09 (00:55Z) says A01's 18:21Z and 00:21Z commits lacked "A01" and the status file; today's 12:13 and 18:13 Dhaka runs checked at 23:31.
4. Open for A42 at 18:11 Dhaka (P1 task 202612200540).
5. Open for A41: no D75 queue commit yet (P2 task 202612200540).
6. Done so far: frozen pages changed only by prices, dates and the market line.
7. In progress: #91 and #94 marked USED (A13 bc9e693). 20 Dec 2 of 7 in Drive.

## Shipped since my last run (23:31Z)
- **Pages:** A43 Nigeria customs guide (ff29c15); A33 Kolkata weight table and Bangladesh customs description and FAQ (42bc16c); A32 silver AED title, premium and VAT FAQ (e689213); A41 zakat explained title and H1 (6897740), UK buying guide off CGT (3492a75); A19 links to Kenya customs and Pakistan zakat guides (0caf7b4).
- **Data and checks:** A04 local rates unchanged (25f506d); A24 crawl 0 problems on 236 pages (2767577); A34 security headers clean (99aa5ae); A05 build 237 pages green (e7aa364); A11 7 pages checked, 0 errors (18f28d8); A31 BRL and PHP ownership and device field (dc81075); A20 keyword map 12th edition (03db817); A14 photo review 13 (f4914ea).
- **Reels:** slot 1 82.json lead into gold (9b2167a), slot 2 83.json Fort Knox (f87e3a5); Viral Lab day two: A48 scoreboard (#76 Tut YT 63 at 12 h, 15x day median), A45 brief, A46 script, A47 84.json built (3767f39); A13 12 new pitches #111 to #122 and marked used ones (bc9e693); reels workflow fix for the artifact quota (21f5124).

## Reels per day
- **19 Dec 7 of 7 in Drive and 7 of 7 scheduled** (last run's evidence); slot 8 76 posted 19:30 Dhaka on all four.
- **20 Dec: 2 of 7 in Drive so far** (82, 83); slot 8 84.json built, delivery pending. Two-part day one (80, 81) posts 12:00 and 15:00 Dhaka today.
- Backlog: **67 pitches not marked USED** (floor 20 kept); [two-part] after #92: #93, #101 to #104, #111.

## Problems
- BRL, USD and PHP page-one impressions are 94% to 99% desktop with 0 clicks: the generic-query growth is probably not real visitors. We should stop counting BRL impressions as progress.
- No page gained a click in this pull; 19 Dec shows 1 click so far (partial).
- A01's off-protocol runs (no "A01" prefix, no status) until the D76 change is tested today.
- No clearly wasted schedule this run (A16's Sunday run found no market event and cost one run). A15, A17, A28, A30 stay paused.

## Needs the owner
- TikTok: 0 views and 0 followers on 22 videos. Please open the TikTok app and check that the posts are public and not under review (D74, judged 23 Dec).
- A01: if today's 12:13 and 18:13 Dhaka runs still skip the protocol, its scheduled prompts need ops/PROTOCOL.md added (A09 flagged this; only the owner or Claude can change schedules).
- Bing clicks and Instagram and Pinterest follower counts are not in the repo data.
- Profile, listing, newsletter and outreach drafts wait in ops/outbox/ for you to send.
