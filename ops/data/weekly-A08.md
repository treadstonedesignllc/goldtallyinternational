# Weekly business review, week to 20 Dec 2026 (A08)

Written 2026-12-21T03:20Z. Window: 14 Dec 03:07Z to 21 Dec 03:07Z (commits); Search Console 14 to 20 Dec (latest.json, status ok, pulled 20 Dec 22:42Z; 20 Dec is partial) against 7 to 13 Dec, plus the dated copy ops/data/gsc/daily/2026-12-14.json (pulled 14 Dec 18:17Z) for page movement. Measured from the repository only: no site: searches, no live fetches.

## Output
| Measure | Start of week | Now | Change |
|---|---|---|---|
| Commits to main | | 892 | last week 753 |
| Pages built (index.html in dist/site) | 209 | 243 | +34 |
| Guides and articles (/guides/<slug>/) | 109 | 130 | +21 |
| Guide topic hubs | 6 | 8 | +2 (how the gold price works, travelling with gold) |
| Local-language pages (/bn/, /hi/, /ur/, /ar/) | 6 | 9 | +3 (/bn/ Bangladesh customs guide, /hi/inr/, /ur/pkr/) |
| Market report pages | 10 | 17 | +7 (one a day) |
| New tools | | 1 | /tools/gold-price-on-a-date/ |
| Article source files improved (build/articles, modified) | | 83 | 21 added |
| Page rewrites by A41 (improve-log) | | 76 runs, 74 pages | 21 on 14 Dec, then 8 to 13 a day |
| Reels delivered (done.md) | | 51 | 7 a day 14 to 18 Dec, 8 on 19 and 20 Dec (slot 8) |
| Unused reel pitches (A40 count) | 33 | about 64 | floor of 20 kept |

New guides: bringing gold to Indonesia, Kenya, Nepal, Nigeria, Sri Lanka and the Philippines; leaving Saudi Arabia with gold; gold rate in Ahmedabad, Bangalore, Coimbatore, Islamabad, Jaipur, Lucknow and Pune; how to buy gold in Japan; bank locker storage; 585 gold; vori to gram; why gold turns skin green; RBA gold sale; zakat deduction from bank accounts in Pakistan. Indonesia, Islamabad, bank locker and 585 are committed and go live at today's noon deploy.

Commits by employee (message prefix): A41 130, A09 60, A40 60, A23 37, A33 27, CEO 22, A16 21, A01 17, A03 17, A11 16, A02 16, A42 16, A14 15, A32 14, A19 14, A04 14, A36 13, A05 8, A31 8, A10 8, A38 8, A21 8, A12 8, A18 8, A34 8, A24 7, A13 7, A44 7, A43 7, A39 7, A37 7, A27 7, A25 7, A22 7, A35 7, A26 7, A47 7, A20 7, A29 4, A45 3, A48 3, A46 2, A06 2, A07 1, A08 1. Automated jobs (reel slots, Signal, social stats, pins, reel posting): 212.
A41 is 15% of commits (21% last week) and its daily pace fell from 21 rewrites to 8, in line with last week's recommendation 2.

## Visibility (Search Console API)
| Measure | 7 to 13 Dec | 14 to 20 Dec | Change |
|---|---|---|---|
| Clicks | 19 | 38 | 2.0x |
| Impressions | 12,670 | 19,385 | 1.5x |
| CTR | 0.15% | 0.20% | |
| Average position (by day) | 24.2 to 40.0 | 18.6 to 33.4 (21.5, 20.4, 18.6 on 18 to 20 Dec) | better |
| Pages with impressions (28 days) | 165 | 207 | +42 |
| Sitemap | 197 submitted | 215 submitted, downloaded 20 Dec, 0 errors, 0 warnings | |

By day (clicks / impressions): 14 Dec 7/2,170, 15 Dec 3/2,092, 16 Dec 14/2,199, 17 Dec 6/2,033, 18 Dec 5/3,753, 19 Dec 1/5,057, 20 Dec 2/2,081 (partial). 28 days: 57 clicks, 32,061 impressions, CTR 0.18%.

## What moved clicks and impressions
- **Brazil inflated impressions, not visitors.** /gold-price/brl/ gained 6,907 of the 28-day impressions since 14 Dec (7,792 now, position 6.9, 0 clicks): 99% Brazil, 97% desktop, English queries ("gold price for today" 3,404 at 5.1, "gold rate today" 2,050). Brazil is the top country (8,267 impressions, 0 clicks). Without BRL, 28-day impressions are 24,269 and CTR 0.23%. The 18 and 19 Dec impression jumps (3,753 and 5,057) are mostly this.
- **Local-language pages convert best.** /bn/, /ar/, /hi/, /ur/ pages: 11 clicks on 1,535 impressions (0.72%). /bn/gold-price/bdt/ alone gained 6 clicks this week (9 in 28 days), 5 of them on the plain query "gold price" at 6.8 from Bangladesh; /ar/gold-price/egp/ 2. Bangladesh gives 12 of 57 clicks from 6% of impressions (CTR 0.62%).
- **Guides keep their lead.** Guides: 117 pages, 32 clicks on 10,698 impressions (0.30%). English price pages: 53 pages, 12 clicks on 18,363 (0.07%). Click gains this week came from customs and city guides: bringing gold to India +3, Pakistan +3, Bangladesh +2, Mumbai +2, Karachi, Saudi buying, hallmarks, gold bars, family gold +1 each.
- **One new country earned at once.** /gold-price/kes/ 5 clicks from 147 impressions ("gold price in kenya" 3 clicks at 5.3); the Kenya customs guide shipped this week.
- **Page-one zero-click pages remain the biggest gap.** 40 pages average position 10 or better: 11,507 impressions, 15 clicks. USD 1,642 at 10.9, PHP 960 at 8.7 and Dubai customs at 8.4 still 0 (frozen to 24 and 25 Dec).
- **Clicks dipped after 16 Dec.** 14 on 16 Dec, then 6, 5, 1, 2 while position improved. Weekend and partial days explain part; the 21 Dec order to A31 covers the rest.
- **A41 rewrites show no measurable click edge yet.** Pages rewritten by 17 Dec (120 with impressions) gained 20 clicks since the 14 Dec copy, 0.17 a page; pages never rewritten (87) gained 16, 0.18 a page. Median position change is flat for both. The 28-day windows overlap, so this is an early reading, not a verdict.
- **Desktop vs mobile:** mobile 39 clicks at 0.38% CTR; desktop 15 at 0.07% (21,651 impressions, BRL is 7,581 of them).

Last week's recommendations: 1 adopted (D78 guides first), 2 adopted (A41 pace down), 3 done (dated daily copies in ops/data/gsc/daily/, used above).

## Recommendations for the CEO (at most three)
1. **Report and judge clicks and impressions without BRL.** Brazil desktop impressions on /brl/ are 24% of all impressions with no click and look like automated traffic; they blur the real trend (28-day impressions without BRL went from 12,192 on 14 Dec to 24,269, the trend worth judging). Ask A40 to show a column "ex-BRL" in MANAGER_REPORT and gsc-log, and judge D60 on 24 Dec on whether BRL has any human signal (mobile, Portuguese queries, a click) before more work goes into it.
2. **Give the localisation desk more of the capacity.** Local-language pages convert at 0.72%, more than double the guides and ten times English price pages, from only 9 pages. A12 runs once a day and is blocked on sources. A next step that fits D78: Bangla and Urdu versions of the guides already earning clicks (bringing gold to Bangladesh and Pakistan, Karachi rate), and Arabic for the Saudi buying guide and Dubai customs, ranked by impressions in the 14 Dec and 21 Dec daily copies.
3. **Set a measured stop rule for A41.** 150 rewrites in two weeks have not yet separated rewritten pages from untouched ones. Ask A31 to compare rows 1 to 60 against untouched pages on 28 Dec with the daily copies (clicks and position, same window), and keep A41 at about 8 rows a day until then; if no edge shows, move part of its runs to near page-one guides and new local-language pages.
