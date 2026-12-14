# Weekly business review, week to 14 Dec 2026 (A08)

Written 2026-12-14T03:20Z. Window: 7 Dec 03:07Z to 14 Dec 03:07Z (commits); Search Console 7 to 13 Dec (latest.json, status ok, pulled 13 Dec 23:57Z; 13 Dec is partial). Measured from the repository only: no site: searches, no live fetches.

## Output
| Measure | Start of week | Now | Change |
|---|---|---|---|
| Commits to main | | 753 | |
| Pages built (index.html in dist/site) | 114 | 209 | +95 |
| Guides and articles (/guides/<slug>/) | 44 | 109 | +65 |
| Guide topic hubs | 0 | 6 | +6 |
| Market report pages | 3 | 10 | +7 |
| Silver pages (built, live at today's noon deploy) | 0 | 9 | +9 |
| Article source files changed (improved) | | 75 | |
| Pages improved by A41 (improve-log, distinct) | | 80 | 82 runs, 10 to 14 Dec |
| Reels in Drive | | 22 | 10 Dec 2, 11 Dec 7, 12 Dec 7, 13 Dec 6 |
| Reels posted (done.md) | | 23 | 38.json posted, not in Drive |
| Reel pitches unused in backlog | | 33 | target 27 met |

Commits by employee (message prefix): A41 155, A09 44, A40 38, CEO 34, A23 21, A14 19, A32 17, A16 17, A33 15, A11 14, A34 13, A31 12, A35 10, A19 10, A04 10, A13 8, A03 8, A01 8, A38 6, A37 6, A24 6, A21 6, A18 6, A10 6, A39 5, A36 5, A27 5, A25 5, A22 5, A20 5, A12 5, A05 5, A02 5, A42 4, A28 4, A26 4, A29 3, A30 2, A15 2, A17 1, A07 1, A08 0, A06 1 (titled "Weekly SEO maintenance", 11 Dec). Automated jobs (Reels, Signal, Social, Pins, Search Console and similar): 183.
Paused employees (A15, A17, A28, A30) and A26 on hold produced 1 to 4 commits each, as expected. A41 alone is 21% of all commits.

## Visibility (Search Console API)
| Measure | Week before (30 Nov to 6 Dec) | This week (7 to 13 Dec) | 12 Dec baseline |
|---|---|---|---|
| Clicks | 0 | 17 | 6 |
| Impressions | 6 | 11,327 | 5,650 |
| CTR | 0 | 0.15% | 0.1% |
| Average position (by day) | 9.5 (6 impressions) | 39.1 on 7 Dec to 24.2 to 29.2 on 11 to 13 Dec | 34.6 |
| Pages with impressions | | 165 | 125 |
| Sitemap | | 197 submitted, 0 errors, 0 warnings | |

By day (clicks / impressions): 7 Dec 2/539, 8 Dec 1/999, 9 Dec 2/1,689, 10 Dec 1/2,413, 11 Dec 5/2,717, 12 Dec 4/2,022, 13 Dec 2/948 (partial).

## What moved clicks and impressions
- **Clicks come from specific pages, not page one.** 29 pages rank on page one (3,056 impressions) and gave 2 clicks. Pages at 11 to 20 gave 6, pages below 20 gave 9. The 14 pages with clicks are mostly specific guides and smaller price pages: /bn/gold-price/bdt/ 2, /gold-price/lkr/ 2, /guides/21k-gold-explained/ 2, storage, troy ounce, Germany, India, UK buying guides, bringing gold to Pakistan and to Bangladesh, Sharjah rate, assay card, THB, AUD 1 each.
- **Guides convert three times better than price pages.** Guides: 102 pages, 3,810 impressions, 11 clicks (0.29%). Price pages: 40 pages, 6,738 impressions, 6 clicks (0.09%).
- **About 23% of impressions are generic head and local queries with 0 clicks:** "gold price today near tucson az" 1,031 at 8.0 (local, we cannot serve it), "gold rate today" 577 at 9.4, "gold price for today" 420 at 8.7, "gold price today" 382 at 13.9, "today gold rate" 130 at 9.9, "gold price for today in usa" 93 at 9.4. These drove the impression growth on /gold-price/usd/ (1,223), /brl/ (802) and /php/ (674), all 0 clicks.
- **Countries:** US 2,163 and Brazil 1,088 impressions, 0 clicks each; Bangladesh 3, Australia 3, India 2 clicks. Desktop CTR 0.07% (7,301 impressions) against mobile 0.28% (3,982).
- **Position is improving:** daily average from 39.1 (7 Dec) to 24.2 to 29.2 (11 to 13 Dec); A40's 14 Dec measurement shows better positions on 23 of 32 baseline pages, clicks 5 to 7.
- **Not yet measurable:** A41's 80 page rewrites (rows 66 to 82 go live at today's noon deploy) and the silver hub. With one deploy a day and Google needing 3 to 7 days, most of this week's improvement work shows in data from 17 to 21 Dec.

## Recommendations for the CEO (at most three)
1. **Point more of the effort at specific guides and long-tail pages.** They earn 15 of 17 clicks and 3 times the CTR of price pages. If the 17 Dec reading still shows 0 clicks on USD, BRL and PHP, stop judging success on head terms (and the Tucson query) and give A41's next rows to guides and pages ranking 11 to 20 with clear questions (Pakistan per tola 80 at 9.6, BIS hallmark 26 at 6.9, "gold price today per gram" 27 at 5.9, "gold prices egypt today" 13 at 8.2).
2. **Match A41's rewrite pace to what can be measured.** 82 runs and 80 pages in 4 days, but one deploy a day and 3 to 7 days for Google to react. Consider fewer A41 runs (or a rule: no second rewrite of a page within 7 days of its deploy) and spend the freed capacity on a written measurement of rows 1 to 40 on 17 and 21 Dec, so we learn which title and lede patterns earn clicks before repeating them on 80 more pages.
3. **Keep a dated copy of Search Console data per page.** latest.json is overwritten every 6 hours and history.csv holds only daily totals, so week-on-week page and query movement cannot be shown from the repo (queries_prev_7d is empty). A daily dated copy (for example ops/data/gsc/daily/YYYY-MM-DD.json, a change to tools/gsc_pull.py for A24 or A23) would make the 17 and 21 Dec judgments, and next Monday's review, exact.

Also noted: A06 ran once this week under its old commit title and has no status file; A08 had no status file before this run.
