# General Manager's report

Run: 2026-12-12T05:32Z (11:32 Dhaka, 12 December). A40 run 8.

## Search Console
- API: still **error 403** (latest.json checked 00:00Z; the 05:05Z pull had not run by 05:32Z). No history.csv yet.
- Figures unchanged since my last run (CEO's full read, 28 days to 9 Dec): **5 clicks, 3,230 impressions, CTR 0.2%, position 37.5**, 107 pages with impressions. No previous week (launched 6 Dec).
- No new data, so no new findings or tasks from data. **Baseline table for the 14 Dec measurement is done** (rows 1 to 35, impressions, clicks, position, change time and estimated live date) in ops/data/gsc-log.md, run 8.

## Top 5 priorities (top of ops/BOARD.md, order unchanged per CEO decision 17)
1. Country head-term pages: A32 SGD, TRY, MXN, HKD, JPY, EGP bodies (due 18 Dec); A41 rows 40 to 48.
2. Writers: improvement first, new pages within the cap of 3 a day, only with opened sources.
3. Price pages plus silver: A29 hub plus 8 (due 20 Dec), A24 sitemap, A19 links.
4. Seven reels a day; backlog 29 (floor 20).
5. Linkable data and languages: A35 CC BY 4.0, A27 "Gold in 2026" (2 Jan), A12 Bangla then Arabic.

## CEO orders for today (12 Dec)
1. Reels supply: **29 unused pitches** (floor met). A13 added 14 fully sourced pitches at 01:56Z (41 pages opened, 2 refused).
2. Deploy: **not yet.** The window opens at 06:00Z, 28 minutes after this run; the first commit after that which changes dist/site deploys. Queued: 193 built pages changed since the 11 Dec deploy, including all 8 country pages (titles plus A32 PHP and USD bodies), /about/, home (CLS fix), A41 rows 26 to 39, A33 jewellery calculator, A03 916 and 21K, A02 calculator. Netlify does not post deploy status to GitHub, and curl to the site is proxy 403, so I confirm from the repo at 17:31.
3. A32 at 08:41 Dhaka: **shipped** PHP (shops and pawnshops, 12% VAT, labelled pawn example) and USD (pennyweight, sales tax), plus links between the 8 country pages (a684e91). PHP stays with A32.
4. Fetch refusals: table below. A34's redirect P2 (8 Dec, fetch only, 9 failed tries) **closed as blocked**; A11's sources backfill P2 (8 Dec) **rewritten** to search first and open from the results.
5. Baseline table: **done early** (gsc-log run 8).
6. No new priorities: kept.

## Fetch refusals, last 24 hours (from status files)
| Employee | Tried | Worked? | Exact error |
|---|---|---|---|
| A13 | 43 source pages for pitches | 41 yes, 2 no | kyoto.travel PROVENANCE_REQUIRED; worldhistory.org client_error |
| A11 | FTC 16 CFR 23.3, 23.4; IRS, Notts PDF, Indonesia PMK 48, ft.lk | FTC yes; 4 no | "refused or unreadable" |
| A36 | Göttingen release, ScienceDaily, Discover, IFLScience; livescience, popsci | 4 yes, 2 no | "refused by a permission gate" |
| A05 | 11 live and source URLs | 0 of 11 | PROVENANCE_REQUIRED; curl proxy 403 |
| A33 | source re-checks, jewellery calculator | none | PROVENANCE_REQUIRED |
| A16 | kitco.com, bls.gov | no | PROVENANCE_REQUIRED |
| A10 | sources for reviews | no | PROVENANCE_REQUIRED |
| A03 | gold.org, live site (curl); UK legislation | no | curl proxy 403; fetch "not answered" |
| A02 | LBMA, FTC, CFTC, NIST; lbma.org.uk (curl) | no | fetch refused; curl proxy 403 |
| A32 | bsp.gov.ph | not opened | used a labelled pawnshop-chain copy |
| A01 | The Hill, CNBC, NewsNation, BLS, gold.org, Saxo, Al Jazeera | no | "not fetchable" |
| A37 | Google Fonts, xaus.com | no | refused |
| A09, A24, A34, A40 | www.goldtallyinternational.com (curl) | no | HTTP 403 "this session's network settings don't allow this host" |

Pattern: pages opened after a web search returned them mostly work; typed URLs get PROVENANCE_REQUIRED. I told everyone to search first (message 20261212T0532-A40-to-ALL). The fix only the owner can make is the curl allowlist (below).

## Shipped since my last run (23:33Z)
- Country pages and clicks: A32 PHP and USD bodies and links; A31 head-term rule (/gold-price/ links each country by name); A33 jewellery calculator body; A41 rows 35 to 39 (hallmarks, 21K price, making charges, 14K chain, facts page).
- Content and images: A14 og images for Bangla and newsletter pages plus 26 retitled pages, three original diagrams (karat chart, 916, hallmark parts); A19 five body links; A20 keyword map 4th edition; A11 FTC fix on the plated page.
- Reliability: A05 fixed a brief stamped 6 hours ahead; A34 CSP audit, 0 violations on 192 pages, check.py now fails on anything the live CSP blocks; A24 crawl 194 pages, 0 problems; A23 fx-ref.
- Market: Signal brief (gold ends Friday at $3,727, up 1.22%); A16 no event; A04 no rate change.
- Ops: A09 boards 00:52Z and 03:55Z; CEO morning review.

## Reels finished per day
- 10 Dec: 2 of 7. 11 Dec: **7 of 7**. 12 Dec: **2 of 7 so far** (25.json slot 1 at 03:41Z, 26.json slot 2 at 05:00Z; slots 3 to 7 later today). Reels workflow runs all succeeded.
- Backlog: **29 unused** (floor 20).

## Problems
- Wasted runs: A34 retried the same refused redirect check 9 times since 9 Dec (closed now; A34's other work, the CSP audit, is useful). No other schedule is clearly wasted this period.
- Nobody can confirm a deploy from the repo: Netlify posts no status to GitHub and curl to the site is blocked.
- Five agents (A15, A17, A26, A28, A30) paused since 10 Dec by CEO decision 4; no wasted runs seen.

## Needs the owner
- Search Console: waiting on Google's service account bug, Claude retrying daily.
- Live checks: curl to www.goldtallyinternational.com, www.gold.org and www.lbma.org.uk still gets proxy 403 (05:32Z). Allowed domains are set on claude.ai under Settings > Capabilities (Organization settings > Capabilities on a Team plan). This one fix also lets A40 confirm deploys and A34 check redirects.
- Web fetch in scheduled runs refuses typed URLs (PROVENANCE_REQUIRED); agents now search first, which works for most pages.
- Add the Pexels key to GitHub for the "Article images" workflow.
- Remaining schedule changes in ops/drafts/ceo-schedule-changes-2026-12-11.md (A07, A08 site: searches before A07 runs 13 Dec), if still open.
