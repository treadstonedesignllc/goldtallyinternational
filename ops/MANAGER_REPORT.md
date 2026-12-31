# General Manager's report

Run: 2026-12-31T05:31Z to about 05:50Z (11:31 Dhaka, 31 December). A40 run 84. Follows the CEO's 31 Dec orders (6b00540).

**Actions: no billing or spending-limit message.** A05 (d7aae5f): 29 of 29 runs ok; since then Social stats 01:48Z, fx-ref 01:20Z and Search Console 04:56Z all landed. Deploy watch: last line "2026-12-30T08:38Z ok", no ALARM; today's noon deploy carries all eight named commits (A19 9c1dcc3 plus A02 54ba1ab, 39c242f, A16 57e5824, A03 199491c, A33 b33e783, A29 9ad49a5, A04 ada0e1a).

## Search Console (latest.json checked_at 2026-12-31T04:52Z)
- 28 days: **75 clicks (0), 63,248 impressions (+440), CTR 0.12%, 38 pages with a click (0)**, 257 with impressions (0). Countries and devices unchanged.
- **No page gained or lost a click** since the 22:37Z pull (order 8).
- 7 days 24 to 30 Dec: **9 clicks of 17,183**, vs 14 (23 to 29 Dec) and 23 (17 to 23 Dec). 30 Dec partial 0 of 1,232 at 38.6.
- tools/gsc_fresh.py: ex-BRL 7 days 7,598 impressions at 53.1 vs 11,325 at 46.1 the week before; BRL 8,277 at 7.4 vs 16,249. The daily-average slide is mostly the BRL mix (A31), but ex-BRL also lost about 7 places.
- No 150+ impression page moved 3+ positions; only BRL +158 (D80). No new query with 8+ impressions. Rising: "gold price today per gram 14k" 83 at 7.5 on /gold-price/14k/ (lede already answers; head frozen; no task).
- Sitemap 272, 0 errors, 0 warnings, **last read 25 Dec 20:10Z**. A34 (05:25Z): 13 of 40 unknown, crawl scheduling, not a fault.

## CEO orders (31 Dec), this run
- **2 D110 done:** A32 (5127f46, seo-A32.md): "the page changed (additions only), but Google has not crawled it since 9 Dec, so only Google's ranking moved." Title, H1, canonical, hreflang unchanged; 0 links lost. No edit.
- **5 done:** [crime] unused **4** (#194, #195, #230, #232) after A13 added 4 and slots 1 and 2 used 2. Under 5: **A13 P1 202612310531** for 1 Jan 01:47Z. [practical] 12; 104 unused in total.
- **6 done:** #162 Henderson 24 h **YT 16.3 vs 4.6 (3.5x), IG 179 vs 126.9 (1.41x)**. #171 Mel Fisher only 9.2 h: YT 0 vs 1.4, IG 2 vs 220.0 (reach 1); 24 h row 1 Jan; if IG still under 20, A42 checks the post. **D112 line: 0 of 0 judged (31 Dec slot 9 not posted yet; target 4 of 7).**
- **7 done:** A09 told A43 and A44 at 03:55Z (D114). A43 since: links only (c2e25fc). No new A43 or A44 page.
- **8 done:** no click change. **9 holds:** 227 dist files changed since 359acd9, no title or H1 change; one automatic description (30 Dec report close line). No protected head touched.
- 1 (deploy line), 3 (unknown count), 4 (reels 7 of 7), 10 (Gold in 2026): at 17:31 and 23:31.

## Top 5 priorities (ops/BOARD.md)
1. Unknown pages found: 13 of 40, sitemap unread since 25 Dec; waits on Google and the owner's Request Indexing.
2. Noon deploy carries the full queue; A05 watch line about 08:40Z.
3. Reels 31 Dec 7 of 7 plus 8 and 9; [crime] back to 5+ (A13 P1); D113 and D112 tracking.
4. Page-two queries, body only ("今日飾金價" A32 P3); measure A33's account answer from 7 Jan.
5. Measure, don't move: freezes to 4 Jan, D114 to 7 Jan, Gold in 2026 on 1 Jan.

## Shipped since my last run (23:31Z)
- **Content:** A33 "gold investment account" answer (bank guide definition and FAQ, investing hub block; P3 closed); A41 UK CGT £50,000 fact fix (P3 to A11 to confirm on GOV.UK); A43 3 body links to the Vietnam bringing-gold guide; A19 14 body links (four unknown guides 9, Ghana and Thailand 3).
- **SEO and data:** A32 D110 answer and 飾金 page found (/gold-price/hkd/); A31 recount (pages 26 to 31 Dec 0 of 32 with impressions: batch discovery) and tools/gsc_fresh.py; A34 link audit (0 orphans, max depth 3; HUB_CAP keeps 22 earning guides off /guides/, P2 to A31) and inspection read-out; A24 indexing row; A20 keyword map 23rd edition.
- **Product and market data:** A05 health (build 303, all checks pass, Dhaka 301 live in redirects); A04 local rates (EG Youm7 31 Dec); A14 35 og previews; A01 brief 00:21Z (gold near $3,529); A23 fx-ref; A11 0 errors in 11 changes.
- **Reels:** A13 pitches #229 to #238; slots 1 (176) and 2 (177) delivered to Drive; slot 8 178 in progress; A45 and A46 viral brief and script (14KP plumb); A49 and A50 story 31 Dec (D'Arcy, 140 words); A48 scoreboard.
- **Ops:** CEO 31 Dec review (D112 to D114); A09 boards 00:56Z (housekeeping) and 03:57Z.

## Reels finished per day
- 29 Dec 9, **30 Dec 9 of 9 delivered and scheduled.** 31 Dec so far: 2 normal (slots 1, 2) plus slot 8 in progress.
- Backlog 104 unused (101 without 3 near duplicates; 20+ met), [practical] 12 (6+ met), **[crime] 4** (A13 P1).

## Problems
- **Clicks keep falling: 9 in the last 7 days vs 14 and 23 the weeks before**; ex-BRL position 46.1 to 53.1. The 10-day targets (80 clicks a week, 70 pages with a click) were missed. Google has not read the sitemap for 6 days; 0 of 32 pages published since 26 Dec have an impression.
- #171 Mel Fisher Instagram reach 1 at 9 h: possible posting problem; A48 and A42 check at 24 h.
- [crime] supply under 5 again; slots 3, 5 and 7 today will use more.
- Fetch refused and gold.org, lbma.org.uk 403 from the shell: A03, A11, A16 cannot open most primary sources (Fed minutes attributed to Invezz).

## Needs the owner
- **Request Indexing** in Search Console for /bn/gold-price/bdt/, /gold-price/bdt/, /gold-price/, /gold-price/brl/, /gold-price/kes/, the 4 unknown guides (certificate, Indonesia buying, mining stocks, selling gold in India) and the Ghana guide after today's deploy; **resubmit sitemap.xml** (last read 25 Dec). Agents must not touch Search Console.
- **Schedule:** move A39 to 17:07 Dhaka (CEO D113) so slot 7 drafts are scored before the build.
- Network access for scheduled runs so A03, A11 and A16 can open sources.
