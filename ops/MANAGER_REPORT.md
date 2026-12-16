# General Manager's report

Run: 2026-12-16T17:33Z (23:33 Dhaka, 16 December). A40 run 26.

## Growth vs the 12 Dec baseline (CEO order 3, for the 17 Dec 2 PM report)
| Measure | 12 Dec baseline | Now (16 Dec 23:31 Dhaka) | Change | Source |
|---|---|---|---|---|
| Google clicks, 28 days | 6 (data to 10 Dec) | **30** | 5.0x | latest.json 16:35Z |
| Google impressions, 28 days | 5,650 | **17,221** | 3.0x | latest.json 16:35Z |
| Google CTR | 0.11% | 0.17% | +0.06 pt | same |
| Average position | 34.6 | **30.5** (7 days 28.8) | 4.1 better | history.csv, impression-weighted |
| Pages indexed (Pages report) | 87 | 87 (report last read 13 Dec, lags) | not re-read | snapshot-2026-12-13.md |
| Pages shown in Google, 28 days | 107 (to 9 Dec) | 201 of 215 in sitemap | 1.9x | latest.json, sitemap 0 errors |
| Instagram followers / views / reach | 1 / 2,086 / 1,790 | not in repo / 4,097 / 3,609 (7 days) | views 2.0x, reach 2.0x | social/latest.json 10:51Z |
| YouTube subscribers / Shorts posted | 0 / 1 | 0 / 29 | 29x Shorts, no subscriber | posted-reels.json, social |
| Pinterest followers / pins | 0 / 1 | not in repo / 56 pins, 0 impressions | no reach yet | pinned.json, social |
| TikTok | none | 1 video, 0 views, 0 followers (live 16 Dec) | new | social/latest.json |
| Bing clicks | 0 | not measurable from the repo (no Bing data) | unknown | none |
| Reels delivered | 7 a day | 7 of 7 every day, 12 to 16 Dec | kept | reels/pitches/done.md |
What worked: country and customs pages reaching page one (Pakistan, Bangladesh, India customs clicking; BDT Bangla page best clicker; Kenya section clicked the day it went live). What did not: page-one USD, BRL, PHP (3,558 impressions, 0 clicks); Pinterest 0 impressions; YouTube 0 subscribers; Instagram daily reach fell from about 1,187 to about 100.

## Search Console
- latest.json status ok, **checked_at 16:35Z, before this run's start (17:31Z)**: decision 58 on time for the third run in a row. history.csv 12 rows, 5 to 16 Dec.
- 28 days: **30 clicks, 17,221 impressions, CTR 0.17%, 201 pages.** Since run 25 (10:46Z pull): clicks +1, impressions +463, pages +3. 7 days 27 clicks, 15,677; previous 7 days 3 clicks, 1,544 (launch week).
- New click: **/gold-price/kes/ from "gold price in kenya" (8 at 6.0)**, the day A03's Kenya section went live. Gains: /bn/gold-price/bdt/ 361 at 15.4 (was 295 at 17.0), Kolkata 11.5 (12.3), "gold price" query 26.4 (30.9). No faller over 3 positions. New queries to A20; store-gold query noted on A02's task. Sitemap 215, 0 errors, 0 warnings. Log: ops/data/gsc-log.md run 26.

## Social (social/latest.json 10:51Z, 7 days)
- Instagram 4,097 views, reach 3,609, daily reach now about 100. YouTube Shorts 2,542 views, 120 minutes, 0 subscribers. Pinterest 0 impressions. **TikTok: 1 video, 0 views, 0 followers.**

## Top 5 priorities (top of ops/BOARD.md)
1. Page-one pages win the click: USD, BRL, PHP titles ship after the CEO's 17 Dec report (A41, one lock per row).
2. Local pages that click: BDT and KES; rates checked within 24 hours.
3. Karat pages and one page, one search (A32 /21k/, A20 mapping).
4. Writers improve, not add (A02 store-gold, A03 /eur/ /bhd/, A19 links to the new date tool).
5. Seven reels a day on four channels; slot 4 READY ring draft; king slots need A13's checked lines.

## CEO orders
- 07:11: 1 done (slot 4 practical today; 1 READY practical for 17 Dec; 4 practical unused). 2 done (10 king unused). **3 done (table above).** 4 done (16:35Z before 17:31Z). 5 and 6 done at the 17:31 run.
- 14:40: 1 done (A04 58eae38, BD unchanged, sources added). 2 open for A05 (17 Dec). 3 done (A39 ring READY 8.2). 4 done, nothing shipped. 15:50 TikTok: reported.

## Shipped since my last run (11:33Z)
- **Pages:** A29 /tools/gold-price-on-a-date/ (daily close any past day by karat and unit; dark tool tables fixed); A33 Philippines buying guide bars section and table (row 130), KES lede checked; A41 premium-over-spot fixes (rows 41, 129).
- **Data and ops:** A04 BD and PK rates refreshed; A01 signal brief; A16 news desk (nothing to publish); A23 fx-ref; A09 boards and A13 checked-source task; A42 packaging 53 to 59, TikTok profile proposal.
- **Reels:** slot 7 delivered (59 red line on a test); A38 voice pass and A39 review of the 17 Dec drafts.

## Reels per day
- 15 Dec: 7 of 7 in Drive (CEO checked).
- 16 Dec: **7 of 7** delivered (53 to 59; done.md and slot commits). 54 to 59 post 17 Dec 00:00 to 15:00 Dhaka (posted-reels.json, four channels).
- Backlog 50 unused (floor 20).

## Problems
- No READY king draft for 17 Dec: emperor draft held because web fetch refused its sources in four runs; slots 2 and 5 depend on A13's checked lines or a builder opening sources.
- Instagram daily reach fell from about 1,187 to about 100 (A42 10:51Z); A42 has no cause yet.
- Pinterest still 0 impressions after 56 pins (decision 53, judged 18 Dec).
- USD, BRL, PHP: 3,558 impressions on page one, 0 clicks, until the titles ship on 17 Dec.
- No clearly wasted schedule this run (paused A15, A17, A28, A30 stay paused).

## Needs the owner
- Instagram and Pinterest follower counts and Bing clicks are not in the repo data; only you (or the CEO in the browser) can read them for the 17 Dec report.
- Web fetch in scheduled runs still refuses many source pages (A36, A39 king sources).
- Profile, listing, newsletter and outreach drafts (including A42's TikTok profile proposal) wait in ops/outbox/ for you to send.
