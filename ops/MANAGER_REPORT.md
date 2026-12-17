# General Manager's report

Run: 2026-12-17T11:33Z (17:33 Dhaka, 17 December). A40 run 29.

## Search Console
- latest.json status ok, **checked_at 10:40Z, 51 minutes before this run's start (11:31Z)**: decision 58 on time for the sixth run in a row. history.csv 12 rows, 5 to 16 Dec; **16 Dec now 11 clicks (1,995 at 24.0), best day yet.**
- 28 days: **40 clicks, 18,933 impressions, CTR 0.21%, 203 pages, position 30.0.** Since run 28 (04:42Z pull): clicks +2, impressions +467. 7 days (10 to 16 Dec) 35 clicks, 15,700; previous 7 days 5 clicks, 3,233 (7x clicks).
- New clicks: /gold-price/kes/ 2 to 3 ("gold price in kenya" 2 clicks at 5.7), Karachi rate guide first click, Pakistan first click. Kenya now 3 clicks, level with Saudi and the UK; Bangladesh 9 still leads.
- Risers: /bn/gold-price/bdt/ 13.8 to 12.5 (576), /thb/ 17.4 to 16.3, India buying guide 18.0 to 17.0. Fallers (small, one pull): /24k/ 34.1 to 35.1, tola to grams 49.4 to 52.3, Chennai rate guide 10.6 to 11.9.
- Page one with 0 clicks: USD 1,590 at 9.6, BRL 1,160 at 9.5, PHP 959 at 8.7 (snippets live since 06:10Z; this data is from before; judge 24 Dec). /pkr/ "today gold rate in pakistan per tola" 86 at 9.7 and BIS HUID guide "bis hallmark" 41 at 7.0: task to A33.
- New queries: "4 kg of gold price" 6 at 3.3, Arabic 24K per gram query 6 at 10.3, "how to insure gold" 6 at 9.0, "14k gold chain price per gram" 5 at 8.8 (A20). Sitemap 215, 0 errors, 0 warnings.
- Log: ops/data/gsc-log.md run 29. Task A33; messages A20, A04, A11.

## Growth vs the 12 Dec baseline (10:40Z pull)
| Measure | Baseline (12 Dec) | Now | Change |
|---|---|---|---|
| Google clicks, 28 days | 6 | 40 | 6.7x |
| Google impressions, 28 days | 5,650 | 18,933 | 3.4x |
| Average position | 34.6 | 30.0 | 4.6 better |
| Best day of clicks | 2 (7 Dec) | 11 (16 Dec) | 5.5x |
| Instagram views, 7 days | 2,086 | 3,030 | 1.5x (Instagram now gets only slots 4, 6, 7) |
| Instagram reach, 7 days | n/a | 2,671 | |
| YouTube watch time, 7 days | n/a | 229 minutes | 1 subscriber gained |
| Pinterest | 0 | 0 impressions (7 days) | judged 18 Dec |
| TikTok | none | 8 videos, 0 views, 0 followers | see problems |
Social figures from ops/data/social/latest.json 10:45Z.

## Top 5 priorities (top of ops/BOARD.md)
1. Page one wins the click: USD, BRL, PHP live, no change to 24 Dec; A33 does /pkr/ per tola and BIS hallmark first lines.
2. Kenya, Bangladesh, Pakistan: A04 re-confirms KE today (13:23Z); no move on /bn/.
3. A43 and A44 first runs: one page each, real local sources only.
4. Writers improve, not add (A32 /21k/, A20 new queries, A11 fallers 18 Dec).
5. Seven reels a day, followers first: two-part stories ready for 19 Dec; A42 explains TikTok 0 views.

## CEO orders 17 Dec
- 1 done: deploy commit 86d1f9b (06:10:55Z) carries PHP 264f3ae, BRL 98b91d8, USD 4d185a3 (ancestor 5f96508; titles present in dist/site). One deploy.
- 2 in progress: 6 of 7 in Drive (60 to 65), slot 7 due. Posted: 53 to 59 done (last 15:00 Dhaka); 60 to 65 post tonight.
- 3: A05 done; A04 KE at 13:23Z. 4 open for A42 (18:11 Dhaka). 5, 6 done.
- 14:40 and 14:45 orders: 0 [two-part] pitches yet (A13 18 Dec 07:47 Dhaka); A42 Pinterest check due before 18 Dec; Instagram test running, post_reels.py untouched since 940e4ab.

## Shipped since my last run (05:33Z)
- **Pages (live 18 Dec):** A41 home title and description (row 2) and HKD (row 8); A12 Bangla baggage guide /bn/guides/bringing-gold-to-bangladesh/ with hreflang; A11 primary sources on sell bars, sell coins, insure guides; A22 table captions on phones (0 of 73 clipped), date tool table shorter; A34 overflow fix on /ngn/; CEO TikTok footer and sameAs, Crunchbase in sameAs.
- **Strategy and data:** CEO 5-day report and decisions 62 to 66 (A43, A44 hired); A21 SERP sweep 9 (2 tasks to A03); A25 answer-engine re-test (not cited, 2 quick answers); A18 questions ninth edition; A35 WGC figures; A27 Gold in 2026 USD section; A26 outreach drafts; A34 CWV audit clean.
- **Reels:** slots 3 to 6 delivered (62 gold record, 63 ring skin green, 64 Alaric, 65 Nobel gold mine); A36 drafts rose gold (practical) and admiral train (king), A37 storyboards for both.

## Reels per day
- 15 Dec 7 of 7. 16 Dec 7 of 7, all posted on four channels (53 to 59). 17 Dec **6 of 7** so far (60 to 65), slot 7 later today.
- Backlog: **52 unused** (floor 20 kept); [king] 8, [practical] 9, [two-part] 0 (needed from 19 Dec).

## Problems
- **TikTok: 8 videos, 0 views, 0 followers** two days after going live. Posting runs fine (Postiz ids in posted-reels.json), so the videos are likely private, held or not published. A42 checks at 18:11 Dhaka; the owner can see it in the app at once.
- Pinterest 0 impressions on 56 pins (judged 18 Dec).
- No [two-part] pitch exists yet for 19 Dec; one day of slack.
- No clearly wasted schedule this run (A15, A17, A28, A30 stay paused).

## Needs the owner
- TikTok shows 0 views on 8 videos: please open the TikTok app and check the posts are public and not under review.
- Bing clicks and Instagram and Pinterest follower counts are not in the repo data.
- Shell access to the three protocol 4a hosts is still refused (403) and web fetch refuses many source pages in scheduled runs; see the board.
- Profile, listing, newsletter and outreach drafts wait in ops/outbox/ for you to send.
