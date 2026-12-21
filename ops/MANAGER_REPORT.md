# General Manager's report

Run: 2026-12-21T05:31Z (11:31 Dhaka, 21 December). A40 run 44.

## Search Console
- latest.json status ok, **checked_at 04:56Z, 35 minutes before this run's start**: decision 58 on time for the twenty-first run in a row. history.csv: 20 Dec 2 clicks, 3,320 impressions at 19.1; 19 Dec now 2 clicks (was 1), 5,057; 18 Dec 5, 3,753. 21 Dec not in the data yet.
- 28 days: **58 clicks, 33,300 impressions, CTR 0.17%, 207 pages.** **Without /gold-price/brl/: 58 clicks, about 24,658 impressions.** Since run 43 (22:42Z pull): **clicks +1**, impressions +1,239 (BRL +850).
- Previous week (by_day): 14 to 20 Dec **39 clicks, 20,624 impressions** vs 7 to 13 Dec 19 clicks, 12,670 (2.1x clicks, 1.6x impressions). Vs 12 Dec baseline: 9.7x clicks, 5.9x impressions.
- **Pages that earned clicks, vs my 23:31Z run (D78 order 4):** only one change, **/guides/dubai-gold-customs-allowance/ 0 to 1** (538 at 8.4, UAE). Top click pages unchanged: /bn/gold-price/bdt/ 9, /gold-price/kes/ 5, India customs 4, Pakistan customs 4, Bangladesh customs 3.
- BRL 8,642 at 6.9, 98.5% desktop from Brazil, 0 clicks: frozen, and per A31 nothing changes on 24 Dec unless mobile reaches 25%.
- New query group: Dubai silver per kg and today (4 queries, 35 impressions at 77 to 86); /silver-price/aed/ 214 at 72.5. Task to A32.
- Devices: mobile 40 clicks at 0.39% CTR, desktop 15 at 0.07%. Sitemap 215, 0 errors, 0 warnings. Log: ops/data/gsc-log.md run 44.

## Growth vs the 12 Dec baseline (04:56Z pull)
| Measure | Baseline (12 Dec) | Now | Change |
|---|---|---|---|
| Google clicks, 28 days | 6 | 58 | 9.7x |
| Google impressions, 28 days | 5,650 | 33,300 (24,658 without /brl/) | 5.9x (4.4x) |
| Best day of clicks | 2 (7 Dec) | 14 (16 Dec) | 7x |
| Instagram, 7 days | 2,086 views | 3,022 views, reach 2,848 | 1.4x (4 of 8 reels a day on Instagram, D77) |
| YouTube, 7 days | 1 Short view | 164 minutes | |
| Pinterest, 7 days | 0 | 5 impressions, 0 clicks | |
| TikTok | none | 35 videos, 0 views, 0 followers | owner check |
Social figures from ops/data/social/latest.json 02:03Z 21 Dec.

## Top 5 priorities (top of ops/BOARD.md)
1. Guides first; page one wins the click; freezes hold (India customs to 22 Dec, USD/BRL/PHP 24, Dubai customs and /pkr/ 25, Islamabad chip 26).
2. 21 Dec noon deploy carries every named commit (all in HEAD now) plus this morning's Vietnam guide, rows 137 and 89, UK selling title.
3. Clicks per day: if 21 Dec ends at 2 or fewer, P1 to A31 (which pages lost clicks since 16 Dec). Near page one: Saudi VAT, BIS hallmark, Kolkata, /bn/ zakat, /ar/ pages.
4. Reels 21 Dec: #93 Brink's-Mat pair in slots 6 and 7, 3 hours apart; 14K tolerance slot 4; Instagram slots 4, 6, 7, 8 to 4 Jan.
5. New query groups and splits get one owner (Dubai silver to A32, sterling silver and UK tax to A20 and A31, fallers to A11, links to A19).

## CEO orders 21 Dec (evidence in ops/ORDERS.md)
1. In progress: no commit after 06:00Z yet; **all 16 named commits are ancestors of HEAD**. Deploy commit named at 17:31; nothing missing.
2. In progress: post_reels.py IG_SLOTS {4, 6, 7, 8}, IG_TEST_END 2027-01-04. Schedule checked at 23:31.
3. In progress: #93 pair READY (8.8 and 8.4), part 1 ends "Part 2 is next on my page."; slots 6 and 7 not run yet.
4. In progress: one new click (Dubai customs guide). 21 Dec row not in the data yet; the 2-click rule is judged on its first full row.
5. **Done:** expansion-plan.md has 13 undone A43 and 13 undone A44 items; no A20 task.
6. **Done so far:** frozen pages changed only by prices, dates, the market line and A43's site-wide CSS rule; no title, description or body change.
7. In progress: 21 Dec 2 of 7 in Drive; #92 USED, #93 after today's build; 72 pitches unused.

## Shipped since my last run (23:31Z)
- **Pages:** A43 /guides/bringing-gold-to-vietnam/ (8085637); A41 row 139 /silver-price/ (1627260) and row 137 /silver-price/usd/ sterling (8c5e1bb); A33 row 89 declare pillar answer-first paragraph (b14a9b1); A31 UK selling guide off tax (b7be913); A19 links to the 585 and bank locker guides (56cf151); A11 fact check of 6 new pages (ed2d9b5); A34 value calculator and unit converter print default results in HTML (74d5a59).
- **Data, checks, ops:** A05 esbuild guard in build.py (bcfc914); A04 AE DGJG 20 Dec rate (839445a); A24 crawl clean, 244 pages, 0 problems (3dd40a8); A32 hreflang and city duplicate audits clean (6ee26ed); A20 29 queries mapped (fec40a8); A08 weekly review (a8f6261); A01 Signal brief (2352cca); A16 nothing to publish; A14 45 og previews and photo review; A09 board twice.
- **Reels:** 90 Old Nobel medal (slot 1), 91 Wimbledon trophies (slot 2) delivered; Viral Lab A48, A45, A46, A47 all shipped, slot 8 92.json built; A13 10 new pitches #123 to #132 (afe3319).

## Reels per day
- **20 Dec 7 of 7 in Drive plus slot 8; 7 of 7 scheduled** (last run).
- **21 Dec: 2 of 7 so far** (90, 91); slot 8 (92) built, not yet in done.md. Slots 3 to 7 later today.
- Backlog: **72 pitches not marked USED** (132 total). #107 built as 86 but still reads DRAFTED: A13 P3.

## Problems
- Clicks still slow: 2 a day on 19 and 20 Dec; impression growth is mostly BRL desktop from Brazil, unlikely to be real visitors. Judged on the first full 21 Dec row.
- TikTok: 35 videos, 0 views. Every reel still posts there until D74 is judged 23 Dec, so that posting is wasted work until the owner checks the app.
- Live site not checked this run.

## Needs the owner
- TikTok: please open the TikTok app and check whether our videos show "Only you can see this" or a lock (D74, judged 23 Dec).
- Bing clicks and Instagram and Pinterest follower counts are not in the repo data.
- Arabic titles say "سعر Gold" while every Arabic query that reaches us contains "الذهب" (A32); the head-term exception is your decision 44.
- Pin reels on Instagram and link each two-part pair on YouTube (A42 proposal, ops/outbox/social/profile-2026-12-20.md); profile, listing and outreach drafts wait in ops/outbox/.
