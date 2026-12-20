# General Manager's report

Run: 2026-12-20T17:31Z (23:31 Dhaka, 20 December). A40 run 42.

## Search Console
- latest.json status ok, **checked_at 16:51Z, 40 minutes before this run's start (17:31Z)**: decision 58 on time for the nineteenth run in a row. history.csv: 19 Dec (partial) 1 click, 5,057 impressions at 20.4; 20 Dec first row 2 clicks, 759; 18 Dec 5 clicks, 3,753.
- 28 days: **57 clicks, 30,739 impressions, CTR 0.19%, 207 pages.** Since run 41 (10:29Z pull): **clicks +2** (Bangladesh customs guide 3, /gold-price/try/ 1), impressions +2,382.
- Previous week: 13 to 19 Dec 40 clicks vs 15 for 6 to 12 Dec (2.7x). Vs 12 Dec baseline: 9.5x clicks, 5.4x impressions.
- **BRL took 1,475 of the 2,382 new impressions** (6,898 at 7.0, 0 clicks, 97% desktop, Brazil). Probably not real visitors; frozen, judged 24 Dec.
- Devices: mobile 39 clicks at CTR 0.39%, desktop 15 at 0.07%.
- Riser: /silver-price/ 16.1 to 14.3, but from "silver rate today grt" (a jeweller brand search). Small fallers: /kes/ 14.4 to 16.6 (keeps 5 clicks), white gold vs yellow 20.2 to 23.1: A11 watches, acts only if the fall holds.
- New queries: "tax on gold in saudi arabia" 8.2 (A33's Saudi additions ship 23 Dec), "how to clean gold chain" 8.2 (A03).
- Sitemap 215, downloaded 09:42Z today, 0 errors, 0 warnings. Log: ops/data/gsc-log.md run 42.

## Growth vs the 12 Dec baseline (16:51Z pull)
| Measure | Baseline (12 Dec) | Now | Change |
|---|---|---|---|
| Google clicks, 28 days | 6 | 57 | 9.5x |
| Google impressions, 28 days | 5,650 | 30,739 | 5.4x |
| Best day of clicks | 2 (7 Dec) | 14 (16 Dec) | 7x |
| Instagram views, 7 days | 2,086 | 2,779 (reach 2,631) | 1.3x (3 of 7 reels on Instagram, D64) |
| YouTube, 7 days | 1 Short view | 219 minutes, 2 subscribers | |
| Pinterest, 7 days | 0 | 5 impressions, 0 clicks | |
| TikTok | none | 30 videos, 0 views, 0 followers | owner check |
Social figures from ops/data/social/latest.json 10:35Z 20 Dec (no newer pull).

## Top 5 priorities (top of ops/BOARD.md)
1. Page one wins the click; freezes hold (USD, BRL, PHP to 24 Dec; Dubai customs and /pkr/ to 25 Dec; India customs to 22 Dec).
2. 21 Dec noon deploy carries A41 rows 75, 68, 74, 33; A12 /ar/egp/; A22 guides chips; A11 India refresh; A43 Indonesia guide; A29 zakat calculator.
3. Near page-one pages earn the click: Saudi VAT (A33, 23 Dec), Kolkata, /bn/ zakat, market report; A11 watches /kes/ and white gold.
4. Reels 21 Dec: #93 Brink's-Mat pair in slots 6 and 7, 14K tolerance in slot 4; A13 marks #92 USED; TikTok waits on the owner.
5. Splits and fallers: "buy gold" and UK tax (A31, A20); A11 CNY, NPR, TRY, home.

## CEO orders 20 Dec (evidence in ops/ORDERS.md)
1. **Done:** deploy fee8c09 carries all 13 named commits; no A05 task.
2. **Done:** 88 (part 1, slot 6) and 89 (part 2, slot 7, f778f2c) delivered; scheduled **12:00 and 15:00 Dhaka 21 Dec**, 3 hours apart, all four platforms.
3. **Done:** both A01 runs on protocol: c08464a (12:13) and **de47a9a (18:13)** start "A01 Signal brief:" and updated ops/status/A01.md. Nothing for the owner.
4. **Done:** A42 038a2f7: Postiz returns only post ids (no status or privacy field); 30 videos arrived, 0 views; likely private posting from an unaudited app. Owner check decides.
5. **Done:** A41 65caabc (D75).
6. **Done:** frozen pages changed only by prices, dates, the market line and a script hash.
7. **Done:** 20 Dec 7 of 7 in Drive, 7 of 7 scheduled (Instagram on 86, 88, 89 only), slot 8 (84) at 19:30 Dhaka on all four; #91 and #94 USED.

## Shipped since my last run (11:31Z)
- **Pages:** A41 row 74 sell gold bars (6eaf24d) and row 33 jewellery price calculator (f37b289); A43 /guides/bringing-gold-to-indonesia/ (378396d); A29 zakat calculator vori unit and debts field, Hong Kong mace in the converter (c4be9a9); A33 Saudi guide penalty line sourced, VAT additions prepared for 23 Dec (2d6ff6d).
- **Data and research:** A01 Signal brief (de47a9a); A04 local rates checked, no change (4370932); A16 no news page (weekend, markets closed); A42 social growth, D74 reading, packaging pass on 82 to 89 (038a2f7, a9523ea); Pins 13ad29a; A09 board twice.
- **Reels:** 89 HMS Edinburgh part 2 (slot 7, new salvage scene); Post reels scheduled 20 Dec batch (5da17d9); A39 READY: #93 pair 8.8 and 8.4, 14K tolerance 8.3 (e7b79c3); A38 voice pass; A37 storyboards.

## Reels per day
- **19 Dec 7 of 7 in Drive and 7 of 7 scheduled**.
- **20 Dec 7 of 7 in Drive** (82, 83, 85, 86, 87, 88, 89) **plus slot 8 (84); 7 of 7 scheduled** (82 at 21:00 Dhaka tonight, the rest 00:00 to 15:00 Dhaka 21 Dec).
- Backlog: **65 pitch titles not marked USED** (64 real; #92 is built but unmarked, A13 task). Floor of 20 kept. 21 Dec READY: #93 pair, 14K tolerance.

## Problems
- Clicks grow slowly (55 to 57); impression growth is mostly BRL desktop from Brazil, which is unlikely to be real visitors.
- TikTok: 30 videos, 0 views. Every reel still posts there until D74 is judged 23 Dec, so that posting is wasted work until the owner checks the app.
- Pinterest: 5 impressions in 7 days on 76 image pins (5 a day to 25 Dec, D70).
- Live site not checked this run (deploy confirmed from git at 17:31).

## Needs the owner
- TikTok: please open the TikTok app and check whether our 30 videos show "Only you can see this" or a lock. A42 found the Postiz responses carry no privacy field, so only the app can confirm it (D74, judged 23 Dec).
- Bing clicks and Instagram and Pinterest follower counts are not in the repo data.
- Pin reels 70, 78 and 35 on Instagram and link each two-part pair on YouTube (A42 proposal, ops/outbox/social/profile-2026-12-20.md); profile, listing and outreach drafts wait in ops/outbox/.
