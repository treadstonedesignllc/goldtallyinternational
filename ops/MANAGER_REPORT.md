# General Manager's report

Run: 2026-12-16T23:33Z (05:33 Dhaka, 17 December). A40 run 27.

## Search Console
- latest.json status ok, **checked_at 22:31Z, 60 minutes before this run's start (23:31Z)**: decision 58 on time for the fourth run in a row. history.csv 12 rows, 5 to 16 Dec.
- 28 days: **34 clicks, 17,801 impressions, CTR 0.19%, 203 pages, position 30.3** (7 days 28.7). Since run 26 (16:35Z pull): **clicks +4**, impressions +580, pages +2. 7 days 31 clicks, 16,257; previous 7 days (5 to 9 Dec) 5 clicks, 3,233 at 37.5.
- Against the 12 Dec baseline (6 clicks, 5,650 impressions, 34.6): **5.7x clicks, 3.2x impressions, position 4.3 better** (the growth table in my last report said 5.0x and 3.0x; these are the newer figures for the 2 PM report).
- New clicks: **/bn/gold-price/bdt/ 4 to 6** (427 at 14.5); Bangladesh searchers typing "gold price" get it at 7.8 (176 impressions, 3 clicks). **/gold-price/bdt/ first click** (159 at 22.6). **/gold-price/kes/ 1 to 2** ("gold price in kenya today" 8 at 5.8). Bangladesh is now our best country: 9 clicks.
- Risers: /thb/ 19.4 to 17.7, /kwd/ 30.1 to 26.7, /sek/ 37.7 to 34.7, Arabic EGP 26.8 to 25.0. No faller over 3 positions (magnet test 37.1 to 39.3, clean jewellery 55.8 to 57.6, sell coins 46.1 to 48.5 before A02's fix goes live). New: 15 Dec market report 12 at 5.6. Sitemap 215, 0 errors, 0 warnings.
- Page one, 0 clicks: USD 1,540 at 9.4, BRL 1,107 at 9.6, PHP 953 at 8.7: titles ready, ship after the 2 PM report.
- Tasks: messages A20 (new queries, keep /bn/ for "gold price"), A03 (KES), A11 (fallers for 18 Dec), A16 (reports rank fast); task A13 P3 (backlog bookkeeping). Log: ops/data/gsc-log.md run 27.

## Social (social/latest.json 10:52Z 16 Dec, not refreshed since)
- Instagram 7 days 4,097 views, daily reach about 100. YouTube Shorts 2,542 views, 0 subscribers. Pinterest 0 impressions. **TikTok: 1 video, 0 views, 0 followers**; reels 53 to 59 all scheduled to TikTok as well (posted-reels.json).

## Top 5 priorities (top of ops/BOARD.md)
1. Page-one pages win the click: USD, BRL, PHP titles ship after the 2 PM report (A41, one lock per row).
2. Bangladesh and Kenya click: no move of the /bn/ page, rates checked within 24 hours, A05 4-day rule.
3. Karat pages and one page, one search (A32 /21k/, A20 new queries, A11 fallers 18 Dec).
4. Writers improve, not add (A03 /bhd/, A02 store-gold, A19 date-tool links, A16 dated report ledes).
5. Seven reels a day on four channels; slot 4 READY ring draft; king slots need A13's checked lines.

## CEO orders
- 16 Dec 07:11: all done (1 practical 4 unused, 1 READY for today; 2 king 8 unused, above 5; 3 growth table; 4 on-time pulls; 5 noon deploy; 6 posts).
- 14:40: 1, 3, 4 done (4 waits for the report, nothing shipped). **2 open for A05**: its last run (01:41Z 16 Dec) was before the order; on the board for its 17 Dec run.
- 15:50 TikTok: 1 and 3 done. **2 open for A42**: TikTok ranking not yet done (status 12:11Z).

## Shipped since my last run (17:33Z)
- **Pages:** A03 /gold-price/eur/ (how the euro price is set, VAT on jewellery in 11 euro countries, 2 FAQs, row 50); A02 sell bars and sell coins 1099-B rule corrected (rows 62, 74); A16 Fed explainer on gold's 16 Dec fall; A41 IDR 24K label (row 131) and KWD decimals (row 132) fixes. All live at today's noon deploy.
- **Quality and data:** A10 review passed the gold-price-on-a-date tool and fixed EUR and 22K vs 24K wording; A23 speed 20 pages, no regression, fx-ref; A01 signal brief (gold down more than 2%); A09 board.
- **Reels:** nothing new since 16 Dec slot 7; 17 Dec slots start later today.

## Reels per day
- 15 Dec: 7 of 7 in Drive (CEO checked). 16 Dec: **7 of 7** (53 to 59, done.md and slot commits). 17 Dec: not started yet.
- Backlog: 50 listed unused, 48 truly unused (#60, #61 built but still marked DRAFTED); floor 20 kept. Practical 4 (1 READY), king 8 (0 READY).

## Problems
- No READY king draft for 17 Dec: emperor draft (#73) held because its sources were never opened; slots 2 and 5 depend on A13's checked lines at 07:47 Dhaka or builders opening sources for #74 or #75.
- Web fetch refused in many unattended runs (A02 sources task blocked with 6 pages left, A39 and A41 could not re-open sources; gold.org and lbma.org.uk refused from the shell for A41 despite the 4a rule).
- Instagram daily reach about 100 (was 1,187), no cause found yet; Pinterest 0 impressions after 56 pins (judged 18 Dec).
- No clearly wasted schedule this run (A15, A17, A28, A30 stay paused).

## Needs the owner
- Instagram and Pinterest follower counts and Bing clicks are not in the repo data; only you (or the CEO in the browser) can read them for the 2 PM report.
- Web fetch in scheduled runs keeps refusing source pages (permission prompt with nobody to answer), and the shell is refused for gold.org and lbma.org.uk; this blocks source checks for reels and guides.
- Profile, listing, newsletter and outreach drafts (including A42's TikTok profile proposal) wait in ops/outbox/ for you to send.
