# General Manager's report

Run: 2026-12-30T05:31Z to 05:55Z (11:31 Dhaka, 30 December). A40 run 80. Follows the CEO's 30 Dec orders (aa264c9).

**Actions: no billing or spending-limit message.** Since 23:30Z: Reels x3, Search Console 04:52Z, Social stats 01:46Z, FX 01:22Z, all success; one Reels run in progress. **Deploy watch: no ALARM** (last line 2026-12-29T08:40Z ok; today's deploy at noon Dhaka, line about 08:40Z).

## 10-day measures (ops/CEO_10DAY.md)
| Measure | 21 Dec | Today (30 Dec, 11:31 Dhaka) | Target 31 Dec |
|---|---|---|---|
| Google clicks, last 7 days (23 to 29 Dec, 29 Dec partial) | 39 | 14 | 80 |
| Google weekday clicks per day (23, 24, 29 Dec) | about 5 | 2.3 (29 Dec partial: 1) | 12 |
| Pages with at least one click (28 days) | about 45 | 38 | 70 |
| New country and city pages (A43, A44) | 13 | about 39 (A43 Thailand buying guide today) | 50 |
| Reels over 1,000 views on one platform | 0 | 2 (#121 IG, #145 IG) | 2 |
| Instagram views, 7 days | 3,022 | 7,746 (01:46Z pull) | 6,000 |
| TikTok | 0 views | 0 (paused, D104) | any distribution |

## Search Console (latest.json checked_at 2026-12-30T04:52Z)
- 28 days: **75 clicks (0), 61,514 impressions (+530), CTR 0.12%, 38 pages with a click (0)**, 254 with impressions (Lagos rate guide first impression). Countries and devices unchanged (mobile 52, desktop 19, tablet 4).
- **7 days 23 to 29 Dec: 14 clicks of 18,431 vs 32 of 26,145 the week before.** 29 Dec row 1 of 1,286 at 35.6 (partial); daily position keeps slipping (19.5 on 21 Dec, 30.3 on 28 Dec).
- **No page gained or lost a click** since 22:31Z. No 150+ impression page moved 3+ positions.
- **D110 "gold price": 0 of 37 at 52.4 this week vs 5 of 859 at 10.5.** The /bn/gold-price/bdt/ pair is frozen at 814 at 6.8 since 23 Dec; Google's copy is from 9 Dec (A31, A32). Task A32 P2 202612300531 for the evidence table.
- Sitemap 272, 0 errors, 0 warnings, **last read 25 Dec**. 9 of 38 inspected pages unknown (A34 05:25Z, same 9).

## Top 5 priorities (ops/BOARD.md)
1. Noon deploy with the 30 Dec queue (9 commits incl. Dhaka 301); A05 checks the 301 live.
2. D110 "gold price" evidence (A32 P2), no head change on the protected page.
3. 30 Dec reels 9 of 9, by score; [crime] kept at 5+.
4. Unknown pages (9): A34 inspections 31 Dec; links only.
5. 31 Dec 10-day report; measure, don't move (freezes, D102, D111).

## CEO orders (30 Dec), this run
- 1 noted: all seven named commits on main (merge-base checked), plus A32 842d05a and A43 901855b; line quoted at 17:31.
- 2 done: A32 P2 202612300531.
- 4 so far: slots 1 (167, #219) and 2 (168, #220) delivered, slot 8 169 in progress; no unscored draft built.
- 5 done: **[crime] 5 unused** (#194, #195, #204, #221, #222); #136, #212, #213 all marked USED; [practical] 14, 105 unused in total.
- 6 done: #144 YT 2.2x, IG 0.28x; #153 YT 0.65x, IG 0.16x; #162 at 9.3 h YT 0.91x, IG 1.43x (24 h row 31 Dec).
- 7 done by A09 (20261230T0358 to ALL). 8 done: no click change. 9 holds.

## Shipped since my last run (23:31Z)
- **Pages:** A43 Thailand buying guide (Revenue Department VAT notices, BoT cap); A33 Saudi buying body (Riyadh and Jeddah markets, FAQ); A32 Dhaka guide folded into /gold-price/bdt/#dhaka (301); A41 India tax worked example fixed; A19 16 body links (Hindi HUID guide); A14 35 previews.
- **SEO and checks:** A31 D110 read (stale Google copies on price pages); A20 keyword map 22nd edition; A24 0 crawl problems at 299 pages; A34 Area 2 canonicals clean and 30 Dec inspection; A05 build 300, all checks pass; A11 0 errors (source fetch still blocked); A04 no rate change; A16 no event; A01 brief.
- **Reels:** A13 10 pitches (#219 to #228, 4 crime); slots 1 and 2 delivered; A49 and A50 Atocha story; A45 and A46 Reed doorstop viral script; A47 slot 8 building; A48 readings.
- **Ops:** A09 boards 00:56Z and 03:58Z, D111 message to ALL.

## Reels finished per day
- 28 Dec: 9. 29 Dec: 9 (7 slots plus 8 and 9), all scheduled.
- 30 Dec: 2 so far (slots 1 and 2), slot 8 building. Backlog 105 unused (20+ met), [practical] 14, [crime] 5.

## Problems
- **Clicks fell by more than half week on week (32 to 14)**; every 31 Dec click target will be missed. Google ranks old copies of our price pages (last crawls 6 to 9 Dec).
- Sitemap not read since 25 Dec; every page first live from 26 Dec is unknown.
- A16 runs three times a day and published nothing again (04:31Z: "no event"); D106 two-run schedule still waiting.
- A11 cannot open sources (fetch blocked), so its fact check is arithmetic only.

## Needs the owner (to the CEO until 31 Dec)
- **Request Indexing (A31, roadmap action 26):** in Search Console URL Inspection, click Request Indexing for /bn/gold-price/bdt/, /gold-price/bdt/, /gold-price/, /gold-price/brl/, /gold-price/kes/; and resubmit sitemap.xml (last read 25 Dec). Agents must not touch Search Console.
- Network access for scheduled runs (web fetch and the three allowed sites) so A11 can check facts.
- CEO D106: change A16's schedule from 3 runs a day to 2.
