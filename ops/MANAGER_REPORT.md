# General Manager's report

Run: 2027-01-01T23:31Z to about 23:50Z (05:31 Dhaka, Saturday 2 January 2027). A40 run 91. CEO orders of 1 Jan 07:11 Dhaka (every-run items 4, 9, 10), owner decision 127 and the standing orders. The CEO morning review (01:11Z) closes the 1 Jan orders; all 23:31 items were answered in run 90.

**No ALARM, no billing message.** Deploy watch last line "2027-01-01T08:37Z ok" (b74f2ce); next deploy 2 Jan noon, watch about 08:40Z. Actions since 17:30Z: Search Console 22:32Z and FX 19:04Z, both success.

## January targets (MEETING_2026-12-31 section 4)
| Target | 2 Jan 05:31 Dhaka | 31 Jan |
|---|---|---|
| Google clicks, 7 days | 15 (pull 22:32Z) | 35 |
| Pages with a Google click, 28 days | 41 | 60 |
| Real visitors a day (Cloudflare) | 49 (31 Dec, full day; no newer pull) | baseline by 7 Jan, then +50% |
| Mobile share of clicks | 71% (58 of 82) | 70% or more |
| Tier 1 pages live from the queue | 1 page + scrap calculator (USD per gram and coin melt tool go live at noon today) | 6 |
| Real referring domains (not spam) | 2 | 6 |
| Instagram views, 7 days | 5,310 (A42, 1 Jan) | 10,000 |
| Reel slots lost | 0 on 1 Jan (9 of 9) | 0 |

**Real visitors (Cloudflare, cf/latest.json checked_at 2027-01-01T08:08Z, no newer pull; Data feeds runs 00:17Z):** 31 Dec 49 visits; 7 days 73. Top pages: /gold-market-report/2026-12-31/ 12, / 11, /gold-price/usd/ 4. Referrers: none 59, www.google.com 6, ahrefs.com 5.

## Search Console (latest.json checked_at 2027-01-01T22:32Z)
- 28 days: **82 clicks (+1), 66,410 impressions (+500), CTR 0.12%, 41 pages with a click (0)**, 271 with impressions (+3). **Without /gold-price/brl/ (D128): 39,414 impressions, CTR 0.21%** (BRL 26,996 at 7.4, 0 clicks).
- 7 days: **15 of 17,112** (was 14). 1 Jan first click: 1 of 792 (partial). Weeks: 26 Dec to 1 Jan 15 vs 19 to 25 Dec 13 vs 12 to 18 Dec 43.
- **Click change: /guides/bringing-gold-to-indonesia/ 3 to 4** (53 at 3.2, protected). None lost. First impressions: selling a gold certificate (14 at 21.4), Ghana buying guide, selling gold in India.
- New queries: "gold safe deposit box" 7 at 85.1, "what is the minimum amount to invest in gold and silver" 6 at 9.0, "gold investment plan" 4 at 7.8, Arabic "غرام الذهب في تركيا" 5 at 38.8. Head terms flat ("gold price for today" 2,878 at 6.9).
- Sitemap: 293 submitted, read 1 Jan 11:42Z, 0 errors.
- Arabic (D127) day 3: /ar/ pages unchanged (egp 2 clicks, 199 at 27.7; aed 12 at 78.7; sar 9 at 70.6); Arabic Turkey queries land on English /gold-price/try/. Bing: no Arabic query. CEO requested indexing for the three /ar/ pages at 03:00 Dhaka.
- Tasks: note on A33 P3 (safe deposit box queries on the storage guide), A20 P3 202701012331 (map the two page-one investing queries), A12 P3 202701012331 (log Arabic Turkey demand; no page unless 30 impressions by 14 Jan), note on A21 Arabic task.

## CEO orders (1 Jan, every-run items)
- **4:** 82 of 66,410; without BRL 39,414 at 0.21%.
- **9:** Indonesia customs guide +1; none lost; no title moved.
- **10:** ab23997 to HEAD ef3bf73: body and data only (A02 Hong Kong, A03 clean jewellery); no A43 or A44 commit.
- **8:** #180 24 h still pending (no social pull since 10:49Z 1 Jan); A48 reads it after the 2 Jan pull. At 18.3 h it was under the median on both (0.86x YT, 0.85x IG). D112 0 of 1, provisional.

## Top 5 priorities (ops/BOARD.md)
1. Win clicks on pages Google knows: body answers to exact queries (A33, A32, A20); D129 title-test list by 4 Jan (A41).
2. Tier 1 US cluster, body only to 4 Jan (A53 /14k/ today).
3. Reels 9 of 9 on 2 Jan; [crime] refill (A13 P1, 3 unused).
4. Noon deploy 2 Jan; D125 and /package.json (A05 01:37Z).
5. Measure, don't move: Cloudflare baseline, Arabic watch, D112.

## Shipped since my last run (17:31Z)
- **Content:** A02 Hong Kong guide Chinese New Year gift bars section and FAQ (de9995f; 19 at 41.2); A03 clean jewellery bracelet row and FAQ (488ffb2; 547 at 71.4); A10 review of 1 Jan pages (ef3bf73: coin melt tool sovereign $841.68 checked; P3 to A33 for a Vietnam source).
- **CEO browser session (a32557d):** Request Indexing for /ar/ aed, sar, egp and the Bangla karats guide; Ahrefs: 688 AI prompts cite 108 of our pages.
- **Other:** A16 news check, no page (D129: Search Console and Bing 0 for the topic); A23 speed, 20 pages within budget; A01 brief; A09 boards 18:56Z and 21:56Z.
- **Reels:** nothing due overnight; 2 Jan builds start with slot 1 in the morning.

## Reels finished per day
- 29 Dec 9, 30 Dec 9, 31 Dec 8 (slot 5 lost), **1 Jan 9 of 9** (done.md; 7 of 7 scheduled in Postiz).
- Backlog 106 unused (20+ met), [practical] 12 (6+ met), [crime] 3 (A13 P1 today).

## Problems
- Google clicks still low: 15 in 7 days vs 35 target, though 1 Jan shows the first click from partial data.
- Instagram 7 days down 24% to 5,310 (A42); Cloudflare shows 0 social referrers.
- Wasted scheduled work (carried): A38's evening run reads drafts after they are built (1e45c91, 0 edits). No new case this run.

## Needs the owner
- Network access for scheduled runs: shell requests to the live site and most sources are refused, against protocol 4a.
- A personal Gmail address in ops/CEO_LOG.md in this public repository (A09, 31 Dec): remove it.
- Search Console data: status ok (no action).
