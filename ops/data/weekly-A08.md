# Weekly business review, week to 27 Dec 2026 (A08)

Written 2026-12-28T03:30Z. Window: 21 Dec 03:07Z to 28 Dec 03:07Z (commits); Search Console 21 to 27 Dec (ops/data/gsc/history.csv and latest.json, status ok, pulled 27 Dec 22:32Z; 27 Dec is partial, 25 and 26 Dec are holidays) against 14 to 20 Dec, plus the dated copy ops/data/gsc/daily/2026-12-20.json (pulled 20 Dec 22:42Z) for page movement. Measured from the repository only: no site: searches, no live fetches.

## Output
| Measure | 21 Dec | 28 Dec | Change |
|---|---|---|---|
| Commits to main | | 885 | last week 892 |
| Pages built (index.html in dist/site) | 243 | 290 | +47 |
| Guides and articles (/guides/<slug>/) | 130 | 161 | +31 |
| Guide topic hubs | 8 | 9 | +1 (storing and inheriting gold) |
| Local-language pages (/bn/, /hi/, /ur/, /ar/) | 9 | 16 | +7 (/ar/ SAR; /bn/ BAJUS history, buying in Bangladesh, vori to gram; /hi/ India customs, buying in India, My Gold) |
| Market report pages | 16 | 23 | +7 (one a day) |
| Article source files (build/articles, content_guides.py) | | 31 added, 80 improved | |
| A41 page rewrites (improve-log) | | 8 title or body rewrites 21 to 23 Dec, then 0 (no page passes D93 since 24 Dec); one fact fix a day | was 76 last week |
| Reels delivered (reels/pitches/done.md) | | 59 | 21 Dec 8, 22 to 25 Dec 9 a day, 26 Dec 6 (slots 4 to 6 lost to the GitHub billing block), 27 Dec 9 |

New pages: 12 city rate guides (Colombo, Faisalabad, Jeddah, Kathmandu, Lagos, Manila, Nairobi, Peshawar, Riyadh, Sylhet, plus the 916 rate page under D103), 9 buying guides (Kuwait, Nepal, New Zealand, Oman, Qatar, South Africa, Sri Lanka, sovereigns, Krugerrands), 6 customs guides (into the UK, USA, Turkey, Vietnam; leaving Oman and Qatar), 14K stamp, sovereign weight, gold futures, gold at home in India, sterling silver value, a /corrections/ page.

Commits by employee (message prefix): A40 57, A09 57, A47 48, A23 35, CEO 30, A51 28, A01 28, A33 27, A41 26, A16 21, A14 21, A44 16, A03 16, A36 15, A11 15, A02 15, A43 14, A42 14, A04 14, A19 12, A34 11, A39 8, A31 8, A22 8, A13 8, A49 7, A48 7, A46 7, A45 7, A38 7, A37 7, A35 7, A32 7, A27 7, A26 7, A25 7, A24 7, A21 7, A20 7, A18 7, A12 7, A10 7, A05 7, A50 6, A29 4, A06 2, A08 1, A07 1. Automated jobs (reel slots, render claims, social stats, pins, deploy watch): 191.
Shift: reels and Story Studio (A47, A51, A49, A50, slots) took the largest share of new commits; A41 fell from 130 to 26.

## Visibility (Search Console API)
| Measure | 14 to 20 Dec | 21 to 27 Dec | Change |
|---|---|---|---|
| Clicks (by day) | 39 | 12 | 0.31x |
| Impressions (by day) | 22,112 | 21,550 | flat |
| Weekday clicks Mon to Thu | 30 (14 to 17 Dec) | 9 (21 to 24 Dec) | 0.30x, before the holidays |
| Average position (by day) | 20.3 to 29.2 | 19.5 to 29.1 | flat |
| Pages with impressions (28 days) | 207 | 245 | +38 |
| Pages with a click (28 days) | 31 | 36 | +5 |
| Sitemap | 215 submitted | 272 submitted, last read 25 Dec 20:10Z, 0 errors | |

By day (clicks / impressions): 21 Dec 1/4,323, 22 Dec 2/3,972, 23 Dec 5/2,982, 24 Dec 1/3,233, 25 Dec 0/2,608, 26 Dec 0/3,047, 27 Dec 3/1,385 (partial). 28 days: 70 clicks, 56,338 impressions, CTR 0.12%.

## What moved clicks and impressions
- **The click fall is real and started before the holidays.** Monday to Thursday clicks fell from 30 to 9 while average position held. A31's reading (22 Dec) stands: a site-wide reassessment after Google's December core update, finished 18 Dec. 25 and 26 Dec add holiday zeros on top.
- **BRL is now 40% of all impressions and still no visitor.** /gold-price/brl/ 7,792 to 22,824 (position 7.4, 0 clicks, Brazil desktop). Ex-BRL 28-day impressions 24,269 to 33,514. Desktop gained 22,020 impressions and 1 click; mobile gained 2,202 impressions and 12 clicks. Every human gain this week is mobile.
- **Where the 13 new clicks landed (20 Dec copy to latest):** /gold-price/try/ +4 (mostly "916 gold rate today", the mismatch D103 answers), Turkey buying guide +2, and +1 each for /bn/gold-price/bdt/ (10 now), Saudi buying guide, BAJUS history, Dubai customs, /gold-price/ngn/, Philippines customs guide and the Hindi India customs guide.
- **By page group (28-day clicks 20 Dec to now):** gold price pages 12 to 17, other guides 13 to 15, customs 11 to 12, local-language 11 to 13 (0.64% CTR, still the best), buying guides 4 to 7, city guides 4 to 4, silver 0 to 0 (2,277 impressions).
- **Google is taking in new pages again.** A31 counted 0 of 34 pages from 17 to 23 Dec with an impression on 24 Dec. Now 20 of the 47 pages built this week have impressions: Hindi India customs 24 at 6.4 with a click, leaving Qatar 7 at 4.0, leaving Oman 6 at 4.7, Vietnam customs 5 at 5.6, UK customs 11 at 10.5, /bn/ buying guide 2 at 5. Customs, leaving and local-language pages enter near page one; buying guides for South Africa, sovereigns and New Zealand enter at 64 to 79.
- **A41 rewrites have no click edge (last week's stop rule, measured).** Of pages with impressions on 20 Dec, the 121 that A41 had rewritten gained 7 clicks (0.058 a page) and their median position fell 1.3 places; the 86 untouched pages gained 4 (0.047 a page) with no position change. The gap is one click per 100 pages. D93 already stopped title changes: 0 pages pass since 24 Dec.
- **10-day targets (31 Dec):** 7-day clicks 14 against 80, pages with a click 36 against 70, new A43 and A44 pages 33 against 50. None will be met; A07 said the same on 27 Dec.

Last week's recommendations: 1 adopted (ex-BRL quoting, D80 and board rule); 2 partly (7 local-language pages, against 3 the week before; the Hindi customs guide earned a click in days); 3 measured above (no edge), and D93 already ended title rewrites.

## Recommendations for the CEO (at most three)
1. **Write the 31 Dec report on mobile and weekdays, and reset the January targets.** Mobile carries every human gain (51 of 70 clicks, 0.41% CTR) while desktop BRL inflates impressions. Set January targets on weekday clicks (all devices, baseline 14 to 17 Dec: 7.5 a day; 21 to 24 Dec: 2.3) with the mobile share beside them and pages with a click, not 7-day totals that holidays and the core update distort. Judge first on 5 to 8 Jan, the first clean working week.
2. **New pages are entering Google again: decide D95 and D102 on that.** 20 of this week's 47 pages already have impressions, and customs, leaving and local-language pages enter at positions 4 to 11. Ask A31 to recount the share of 17 to 31 Dec pages with impressions on 1 Jan; if it is 40% or more, let A43 and A44 resume one page a day from 2 Jan, limited to customs, leaving-country and local-language pages, the types that place near page one.
3. **Move A41's capacity to localisation.** Rewrites showed no edge (0.058 against 0.047 clicks a page) and A41 now passes no page under D93. Keep A41 on one fact fix a day, and give the freed effort to A12 for Bangla, Urdu, Hindi and Arabic versions of the guides that already earn clicks (Pakistan and Bangladesh customs, Saudi buying guide, Dubai customs), the group with the best CTR.
