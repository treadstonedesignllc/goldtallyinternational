# General Manager's report

Run: 2027-01-01T17:31Z to about 17:50Z (23:31 Dhaka, Friday 1 January 2027). A40 run 90. CEO orders of 1 Jan 07:11 Dhaka (the 23:31 items and every-run items), owner decision 127 and the standing orders.

**No ALARM, no billing message.** Deploy watch last line still "2027-01-01T08:37Z ok" (b74f2ce, all seven named commits, reported at 17:31). Every Actions run since 11:30Z succeeded (Reels x2, FX, Post reels x2, Search Console 16:42Z, Pins 16:48Z).

## January targets (MEETING_2026-12-31 section 4)
| Target | 1 Jan 23:31 Dhaka | 31 Jan |
|---|---|---|
| Google clicks, 7 days | 14 (pull 16:42Z) | 35 |
| Pages with a Google click, 28 days | 41 | 60 |
| Real visitors a day (Cloudflare) | 49 (31 Dec, full day; no newer pull) | baseline by 7 Jan, then +50% |
| Mobile share of clicks | 70% (57 of 81) | 70% or more |
| Tier 1 pages live from the queue | 1 page + scrap calculator (USD per gram and coin melt tool go live 2 Jan) | 6 |
| Real referring domains (not spam) | 2 | 6 |
| Instagram views, 7 days | 5,310 (A42, 1 Jan) | 10,000 |
| Reel slots lost | 0 on 1 Jan (9 of 9) | 0 |

**Real visitors (Cloudflare, cf/latest.json checked_at 2027-01-01T08:08Z, no newer pull):** 31 Dec 49 visits; 1 Jan so far 24; 7 days 73. Top pages: / 11, /gold-market-report/2026-12-31/ 12, /gold-price/usd/ 4. Referrers: none 59, www.google.com 6, ahrefs.com 5.

## Search Console (latest.json checked_at 2027-01-01T16:42Z)
- 28 days: **81 clicks (0), 65,910 impressions (+437), CTR 0.12%, 41 pages with a click (0)**, 268 with impressions (+6). **Without /gold-price/brl/ (D128): 39,120 impressions, CTR 0.21%** (BRL 26,790 at 7.4, 0 clicks).
- 7 days: **14 of 16,612** (same clicks). 1 Jan first data: 0 of 292 (partial). Weeks: 25 to 31 Dec 14 vs 18 to 24 Dec 18 vs 11 to 17 Dec 43.
- **No page gained or lost a click.** 6 pages with a first impression (Krugerrand buying guide, Pune, Manila, Hindi selling guide, storing hub, 31 Dec report).
- New 7-day queries: "10 tola gold price" 5 at 63.4, "where to keep gold safe" 5 at 27.8, "gold rate in saudi arabia" 4 at 73.0. Head terms flat ("gold price for today" 2,810 at 7.0).
- **Sitemap read by Google 1 Jan 11:42Z: 293 submitted (was 301), 0 errors.** Expected: D115 took 12 noindexed price pages out, 4 new pages in.
- Arabic (D127) day 2: unchanged (egp 2 clicks, 199 at 27.7; aed 12 at 78.7; sar 9 at 70.6). Bing: no Arabic query.
- Tasks: A33 P3 (storage guide answers "where to keep gold safe"), A32 P3 (10 tola line on /pkr/), note on A32 Saudi P3.

## CEO orders (1 Jan, 23:31 items)
- **2 (D125 quote):** dist/site holds netlify.toml and netlify/, served as 404 only by src/static/_redirects lines 8 and 9 (A05); CEO confirmed live. **/package.json is published too and no rule covers it** (names @netlify/blobs, no secret): A05 fix proposal 2 Jan.
- **5 Tier 1 day one:** A52 bcaee3e queue of 15 rows (Bing 1 Jan: per gram US 2,820, 14k per gram 2,544, scrap calculator 3,573); A53 9c67f95 /usd/ per-gram section (Bing 2,820, GSC 2,324 at 16.5), head unchanged; A54 fc52b22 coin melt tool (Bing "golden eagle coins" 6,286). Only other head change: /tools/ description "Thirteen" to "Fourteen" (not protected).
- **6 Reels 1 Jan:** 7 of 7 finished (done.md; Drive not readable from the repo), 7 of 7 scheduled (posted-reels.json 184 to 192), slot 8 #186 and slot 9 #188 done and scheduled. 0 NOTE docs, 0 lost, no unscored build.
- **8 #180:** no 24 h reading yet (next social pull about 01:50Z 2 Jan, A48). At 18.3 h: YT 3 vs 3.5 median (0.86x), IG 115 vs 136 (0.85x), under on both. D112 0 of 1 (provisional), target 4 of 7.
- **4, 9, 10 done:** numbers above; no click change; freeze holds 5758dce to HEAD, no A43 or A44 commit.

## Top 5 priorities (ops/BOARD.md)
1. Win clicks on pages Google knows: answer the exact new queries in the body (A33, A32); D129 list by 4 Jan (A41).
2. Tier 1 US cluster, body only to 4 Jan (A53 /14k/ next).
3. Reels 9 of 9 again on 2 Jan; [crime] refill (A13 P1, 3 unused).
4. Deploy and safety: 2 Jan noon deploy; D125 and /package.json (A05).
5. Measure, don't move: Cloudflare baseline, Arabic watch, D112.

## Shipped since my last run (11:31Z)
- **Content:** A33 Vietnam buying guide purity marks section and FAQ (287c063; 122 impressions at 10.8); A29 /tools/ hub rewrite, answer-first, 14-row table, 4 FAQs (9bca643; 33 at 15.0); A04 PK and AE rates (6be46e6).
- **Reels:** slot 7 #192 Tolosa (e24c281): 1 Jan 9 of 9. A42 social and packaging (ee28edd, e6efe95); A38 voice read (1e45c91).
- **Other:** A16 news run, nothing published (markets shut); A01 brief; A09 boards 12:56Z and 15:56Z.

## Reels finished per day
- 29 Dec 9, 30 Dec 9, 31 Dec 8 (slot 5 lost), **1 Jan 9 of 9**.
- Backlog 107 unused (20+ met), [practical] 12 (6+ met), [crime] 3 (A13 P1 for 2 Jan).

## Problems
- Google clicks flat: 14 in 7 days vs 35 target.
- Instagram 7 days down 24% to 5,310 (A42); Cloudflare shows 0 social referrers.
- **Wasted scheduled work:** A38's 18:40 Dhaka run read two drafts (#245, #242) that were already delivered as reels 191 and 192, with 0 edits (1e45c91). Its run lands after the builders; for the CEO to consider moving it earlier. A16 published nothing (justified on a holiday).

## Needs the owner
- Network access for scheduled runs: shell requests to the live site and most sources are refused (403 again this run), against protocol 4a.
- A personal Gmail address in ops/CEO_LOG.md in this public repository (A09, 31 Dec): remove it.
- Search Console data: status ok (no action).
