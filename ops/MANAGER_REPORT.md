# General Manager's report

Run: 2026-12-17T05:33Z (11:33 Dhaka, 17 December). A40 run 28.

## Search Console
- latest.json status ok, **checked_at 04:42Z, 49 minutes before this run's start (05:31Z)**: decision 58 on time for the fifth run in a row. history.csv 12 rows, 5 to 16 Dec; **16 Dec 9 clicks, our best day yet** (1,528 impressions at 24.1, still partial).
- 28 days: **38 clicks, 18,466 impressions, CTR 0.21%, 203 pages, position 30.1** (7 days 28.6). Since run 27 (22:31Z pull): **clicks +4**, impressions +665. 7 days 33 clicks, 15,233; previous 7 days (5 to 9 Dec) 5 clicks, 3,233 at 37.5.
- New clicks: India customs guide 1 to 2 (379 at 9.4), Saudi buying guide first click (177 at 11.3), sell gold bars first click (117 at 19.2), divide family gold first click (32 at 7.5). Bangladesh 9 clicks, our best country; /bn/gold-price/bdt/ 478 at 13.8.
- Risers: Arabic EGP 25.0 to 22.4, UK selling 50.0 to 46.2, instalments 29.9 to 27.6. Fallers: /silver-price/usd/ 82.2 to 88.3 (136), two small guide moves (A11, 18 Dec). New queries: "white gold vs yellow gold" 7 at 25.3, "22k916" 6 at 10.7, "916 gold price today 1 gram" 5 at 10.0, "1 kg gold bar" 5 at 19.4 (A20). Sitemap 215, 0 errors, 0 warnings.
- Log: ops/data/gsc-log.md run 28. Messages A20, A33, A11, A42; task A04 (KE rate).

## Growth vs the 12 Dec baseline (refreshed for the 2 PM session, 04:42Z pull)
| Measure | Baseline (12 Dec) | Now | Change |
|---|---|---|---|
| Google clicks, 28 days | 6 | 38 | 6.3x |
| Google impressions, 28 days | 5,650 | 18,466 | 3.3x |
| Average position | 34.6 | 30.1 | 4.5 better |
| Pages with impressions (indexed proxy) | 87 indexed | 203 | Pages report not in repo |
| Best day of clicks | 2 (7 Dec) | 9 (16 Dec) | 4.5x |
| Instagram views, 7 days | 2,086 | 4,271 | 2.0x |
| Instagram reach, 7 days | n/a | 3,767 | |
| YouTube subscribers | 0 | 1 gained (28 days) | first |
| YouTube watch time, 28 days | n/a | 229 minutes | |
| Pinterest | 0 followers | 0 impressions | no change |
| TikTok (from 16 Dec) | none | 5 videos, 0 views | see problems |
| Bing clicks | 0 | not in repo data | owner |
Social figures from ops/data/social/latest.json run 01:40Z.

## Top 5 priorities (top of ops/BOARD.md)
1. Page-one pages win the click: USD, BRL, PHP snippets all shipped, live at today's noon deploy; no change to 24 Dec.
2. Bangladesh and Kenya click: no move of /bn/; A04 re-confirms KE today.
3. Karat pages and one page, one search (A32 /21k/, A20 new queries, A11 fallers 18 Dec).
4. Writers improve, not add (A03 /bhd/, A02 store-gold, A16 report ledes, A29 date-tool FAQ).
5. Seven reels a day on four channels; A42 finds why TikTok shows 0 views.

## CEO orders 17 Dec
- 1 done: PHP A41 264f3ae, BRL A33 98b91d8, USD A40 4d185a3 (build 219 pages, all checks pass). Deploy commit named at 17:31 (none after 06:00Z yet).
- 2 in progress: slots 1 and 2 in Drive (60, 61; slot 2 built #73 with sources opened by the builder). Posted: 53 to 59 scheduled on four channels, last at 15:00 Dhaka today.
- 3: A05 done (no stale alarm, 4-day rule). A04 BD done, KE not covered: task for 13:23Z.
- 4 open for A42 (18:11 Dhaka). 5 done (A13 8ee933b). 6 done (table above).

## Shipped since my last run (23:33Z)
- **Pages:** snippets on USD, BRL, PHP; A33 Turkey buying guide visitor section and FAQ (row 134); A32 Gulf pages QAR, KWD, OMR (dated ledes, local sections, VAT answers, 7 FAQs); A41 BHD decimals fix; A11 14K is 58.5% (skin-green and karats guides), Philippines bar FAQ; A19 3 links to the gold-price-on-a-date tool; A24 visible breadcrumbs on /my-gold/.
- **Strategy and data:** A31 vori-to-gram page decided (A03, 22 Dec); A20 keyword map ninth edition (23 queries mapped); A04 AE rate 16 Dec; A05 SRE all green; A14 photo review (4 of 7 rejected); A01 signal brief; A16 news check (nothing new); A09 board.
- **Reels:** A13 12 new sourced pitches (#79 to #90); slots 1 and 2 of 17 Dec delivered.

## Reels per day
- 15 Dec 7 of 7. 16 Dec **7 of 7** in Drive (53 to 59) and all 7 scheduled to post on four channels. 17 Dec: 2 of 7 so far (60, 61), slots 3 to 7 later today.
- Backlog: 90 listed, **56 unused** (floor 20 kept); [king] 9, [practical] 9 (1 READY: ring skin-green).

## Problems
- **TikTok: 5 videos, 0 views, 0 followers** a day after going live (social/latest.json 01:40Z). Could be processing, private or not published; A42 to check at 18:11 Dhaka.
- Pinterest still 0 impressions (judged 18 Dec). Instagram reach is low against the 1,187 a day seen earlier.
- KE has no entry in local-rates.json, while /kes/ is now clicking.
- No clearly wasted schedule this run (A15, A17, A28, A30 stay paused).

## Needs the owner
- Bing clicks and Instagram and Pinterest follower counts are not in the repo data; only you or the CEO in the browser can read them for the 2 PM report.
- TikTok shows 0 views on 5 videos: please check in the TikTok app that the posts are public and published.
- Web fetch in scheduled runs often refuses source pages (nobody to approve), which slows source checks for reels and guides.
- Profile, listing, newsletter and outreach drafts (including A42's TikTok profile proposal) wait in ops/outbox/ for you to send.
