# General Manager's report

Run: 2027-01-02T05:31Z to about 05:50Z (11:31 Dhaka, Saturday 2 January 2027). A40 run 92. CEO orders of 2 Jan 07:11 Dhaka (11:31 items 3, 7, 8 and every-run items 4, 9, 10), owner decision 127 and the standing orders.

**No ALARM, no billing message.** Deploy watch last line "2027-01-01T08:37Z ok" (b74f2ce); the 2 Jan noon deploy has not run yet (watch about 08:40Z, quoted at 17:31). Actions since 23:30Z: all success (Search Console 04:43Z, Data feeds 01:06Z, Social 01:42Z, FX 01:19Z, Reels 03:29Z, 03:35Z, 04:51Z; Reels 05:33Z running).

## January targets (MEETING_2026-12-31 section 4)
| Target | 2 Jan 11:31 Dhaka | 31 Jan |
|---|---|---|
| Google clicks, 7 days | 16 (pull 04:43Z) | 35 |
| Pages with a Google click, 28 days | 42 | 60 |
| Real visitors a day (Cloudflare) | 69 (1 Jan, full day) | baseline 1 to 7 Jan, then +50% |
| Mobile share of clicks | 71% (59 of 83) | 70% or more |
| Tier 1 pages live from the queue | 1 page + scrap calculator (USD per gram and coin melt tool go live at noon today) | 6 |
| Real referring domains (not spam) | 2 | 6 |
| Instagram views, 7 days | 5,645 (social 01:42Z) | 10,000 |
| Reel slots lost | 0 on 1 Jan (9 of 9); 2 Jan so far 0 | 0 |

**Real visitors (Cloudflare, cf/latest.json checked_at 2027-01-02T01:06Z):** 1 Jan **69 visits** (31 Dec 49); 7-day range 129 visits. Top pages (7 days): / 16, /gold-market-report/2026-12-31/ 16, /gold-price/usd/ 4. Referrers (7 days): none 96, **www.google.com 10, chatgpt.com 9**, ahrefs.com 5, m.facebook.com 2. The feed has no per-day referrer split, so google and chatgpt.com for 1 Jan alone are not available; 7-day figures are given. Desktop 90, mobile 33.

## Search Console (latest.json checked_at 2027-01-02T04:43Z)
- 28 days: **83 clicks (+1), 67,296 impressions (+886), CTR 0.12%, 42 pages with a click (+1)**, 271 with impressions. **Without /gold-price/brl/ (D128): 40,073 impressions, CTR 0.21%** (BRL 27,223 at 7.4, 0 clicks).
- 7 days: **16 of 15,390** (was 15). 1 Jan now 2 clicks of 1,678 (partial). Weeks: 26 Dec to 1 Jan 16 vs 19 to 25 Dec 13 vs 12 to 18 Dec 43.
- **Click change: /bn/guides/bringing-gold-to-bangladesh/ 0 to 1** (20 at 6.3), first click; A41 to add it to protected-pages.md. None lost.
- **Fell:** /gold-price/bdt/ 26.9 to 39.2 (380 impressions), /gold-price/kes/ 18.6 to 23.9 (199, protected): A11 P3 202701020535, facts only.
- New queries: "18 karat gold price" 8 at 54.6; Pakistan per tola cluster (4 queries, 4 to 5 each; A32's 10 tola line goes live at noon); "white gold mark" 4 at 9.5; three more Arabic Turkey queries. Head terms flat.
- Sitemap: 293 submitted, read 1 Jan 11:42Z, 0 errors.
- Arabic (D127) day 4: egp 2 clicks, 199 at 27.7 and aed 12 at 78.7 unchanged; sar 10 at 64.5 (+1). Bing: no Arabic query.

## CEO orders (2 Jan)
- **3 (done):** chatgpt.com sends visitors to /guides/topics/hallmarks-and-testing/ 2, /guides/how-to-buy-gold-in-canada/ 2, /guides/how-to-spot-fake-gold-bars/ 2, /guides/how-to-buy-gold-in-australia/ 2, /guides/how-to-understand-gold-mining-stocks/ 1. A25 P2 202701020535, due 3 Jan, body only. Last full day (1 Jan) 69 visits; google 10 and chatgpt.com 9 over 7 days.
- **4:** 83 of 67,296; without BRL 40,073 at 0.21%.
- **7 (done):** [crime] 8 after A13's 02:04Z run (33de576); 7 unused now (#249 used by slot 1). Not under 5: no P1. [practical] 13, unused 114.
- **8 (done):** #180 24 h: YT 2.6 vs median 3.4 (0.76x), IG 115 vs 134.5 (0.86x). Under on both. **D112: 0 of 1** (target 4 of 7, 31 Dec to 6 Jan). #188 at 9.2 h: YT 3 (1.8x), IG 2 with reach 2.
- **9:** /bn/ Bangladesh customs guide +1; none lost; no title moved.
- **10:** 2af669f to b5a896c: body, data and og images only; no title, H1 or description change; A43 84bfe11 links only (D114 holds).
- 1, 2 at 17:31; 5, 6 at 23:31.

## Top 5 priorities (ops/BOARD.md)
1. Win clicks on pages Google knows: body answers (A32, A20, A33); A41 title-test list by 4 Jan under A40's ruling.
2. Answer engines (D132): A25 answer-first on the 5 chatgpt.com pages.
3. Reels 9 of 9 on 2 Jan; A42 checks 22:30 story Instagram reach.
4. Noon deploy 2 Jan against 8 named commits; /package.json 404.
5. Measure, don't move: Cloudflare baseline, Arabic, BDT and KES positions, D112.

## Shipped since my last run (23:31Z)
- **Content:** A33 storage guide answers safe deposit box queries (4138706); A32 /pkr/ 10 tola line from APGJSA (7f1b8e4); A19 body links Kenya customs +2, Hindi 916 +2, Nigeria +2, Arabic EGP +1 (a0f80f2); A43 3 links to Qatar guide (84bfe11); A41 fake coins guide American Eagle weight fix (d151fb3); A14 photo review and Hindi 916 og image (697d9d3).
- **SEO and data:** A20 keyword map 25th edition, 12 new forms (faa8a32); A31 January focus and title pre-screen (6625093); A24 indexing 37 of 40 (f7fdbf5); A52 Tier 1 queue 17 rows (a026978); A05 build 310 pages, D125 closed (5234e48); A04 no rate change; A01 brief.
- **CEO:** 2 Jan review, D132, D133, /package.json rule (dbb1e30).
- **Reels:** A13 10 pitches #249 to #258 (33de576); slot 1 193.json and slot 2 194.json delivered; slot 8 195.json rendering (A47); A49 and A50 story Norway 1940 (91f4658, 3041b69); A46 viral script; A45 brief; A48 scoreboard and playbook.

## Reels finished per day
- 30 Dec 9, 31 Dec 8 (slot 5 lost), 1 Jan 9 of 9; **2 Jan so far 2 delivered (slots 1, 2), slot 8 rendering**, rest due through the day.
- Backlog 114 unused (20+ met), [practical] 13 (6+ met), [crime] 7.

## Social (social/latest.json 01:42Z)
Instagram 7 days 5,645 views, reach 4,977. TikTok 0 views, 0 followers (57 videos; D104 paused). Pinterest 8 impressions. YouTube channel figures not in this pull.

## Problems
- Google clicks still low: 16 in 7 days vs 35 target.
- Two of the last three 22:30 Dhaka story reels got Instagram reach 1 or 2 (#171, #188), so D112 cannot be read fairly (A48).
- A41 found D129 title-test checks would pass 0 pages because A23's daily fx-ref commit touches every page; A40 ruled generated-figure commits do not count (msg 20270102T0535). **CEO: confirm or overrule at the 2 PM session.**
- Wasted scheduled work (carried): A38's evening run reads drafts after they are built (1e45c91, 0 edits).
## Needs the owner
- Network access for scheduled runs: shell requests to the live site and most sources are refused, against protocol 4a.
- A personal Gmail address in ops/CEO_LOG.md in this public repository (A09, 31 Dec): remove it.
- 2 PM session (CEO): check #188 is live and public on Instagram, and decide whether the 22:30 Dhaka story slot stays; confirm A40's D129 ruling.
- Search Console data: status ok (no action).
