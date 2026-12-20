# Growth review (A07 Growth Analyst)

## 2026-12-20 (Sunday, run 11:22Z)

### Method
No Claude in Chrome in this run, so no live Search Console read and no fresh Pages (indexing) report. Source: `ops/data/gsc/latest.json` (API, status ok, pulled 10:29Z 20 Dec, data to 19 Dec, newest days partial) and `ops/data/gsc/history.csv`. Indexed count is the CEO's 17 Dec Pages report read (202). No site: searches and no search rankings used.

### Totals
| Measure | 20 Dec | 13 Dec review | 12 Dec baseline |
|---|---|---|---|
| Clicks, 28 days | 55 | 15 | 6 |
| Impressions, 28 days | 28,357 | 10,160 | 5,650 |
| CTR, 28 days | 0.19% | 0.15% | 0.1% |
| Clicks, week (13 to 19 Dec vs 6 to 12 Dec) | 40 | 15 | |
| Impressions, week | 17,972 | 10,385 | |
| Pages with impressions | 207 | 162 | 125 |
| Indexed (Pages report) | 202 (17 Dec read) | 87 | 87 |
| Sitemap | 215 submitted, 0 errors, downloaded 20 Dec 09:42Z | 192 | |

Best day 16 Dec: 14 clicks. Average position by day improved from 29 to 33 in the week of 13 Dec to 18.1 on 19 Dec (partial).
Devices: mobile 9,856 impressions, 38 clicks, CTR 0.39%, position 20.6; desktop 18,339, 14 clicks, 0.08%, 31.1.
Countries: Brazil 5,841 impressions, 0 clicks, position 8.9; US 4,297 (2); UK 2,270 (3, position 59.8); India 2,015 (6); Bangladesh 1,824 (12, most clicks); Singapore 1,212 (0, 47.2); Philippines 1,205 (0, 10.6).

### Top queries (28 days)
"gold price for today" 2,470 at 6.0; "gold rate today" 2,052 at 7.9; "gold price today near tucson az" 1,368 at 7.9; "today gold rate" 904 at 8.4; "gold price" 901 at 13.6 (6 clicks); "gold price today" 593 at 14.0. All 0 clicks except "gold price"; /gold-price/brl/ takes 2,199 of the "gold price for today" impressions at 5.5.
Rising week on week: "gold price for today" 389 to 2,081; "gold rate today" 525 to 1,527; "gold price" 99 to 802; "today gold rate" 128 to 776; Arabic Egypt 21K and 24K gram queries 25 to 141.
Falling: 14K queries 114 to 47; "999" price queries 97 to 22.

### Top pages (28 days)
/gold-price/brl/ 5,423 at 7.2 (0 clicks); /usd/ 1,615 at 10.1 (0); /bn/gold-price/bdt/ 1,081 at 10.3 (9 clicks, top clicked page); /php/ 960 at 8.7 (0); /sgd/ 864 at 50.2; /guides/bringing-gold-to-india-from-abroad/ 647 at 9.1 (4); /guides/what-is-916-gold/ 547 at 30.5; /guides/dubai-gold-customs-allowance/ 500 at 8.4 (0); /hkd/ 473 at 31.0; /guides/how-to-buy-1-kg-gold-bar/ 453 at 23.2.

### Findings
1. Growth held: 28-day clicks 15 to 55 and impressions 10,160 to 28,357 in a week; week clicks 15 to 40.
2. The click gap is still the page-one head-term pages: BRL, USD, PHP have 8,000 impressions together and 0 clicks (frozen to 24 Dec, D60). Mobile clicks at five times the desktop rate.
3. Kenya is the best click rate on the site: 5 clicks from 23 impressions at position 5.3.
4. UK tax queries (about 320 impressions, "is gold tax free uk", "do you pay tax on gold uk", capital gains) are split between how-to-pay-tax-on-selling-gold-in-the-uk and how-to-buy-gold-in-the-uk, both at positions 75 to 90. Not a new topic: sent to A31 and A20.
5. Singapore "999" and "14K" price queries (about 250 impressions) and UAE silver queries (about 70, /silver-price/aed/ 134 at 69.0) land on price pages at positions 45 to 80: price page bodies, not new topics (head-term rule). Sent to A31.
6. Last week's moves: 3 of 25 written (vori-to-gram, how-to-buy-gold-in-brazil, how-to-buy-gold-in-japan; Brazil guide 10 impressions at 7.6). Writers are capped at 3 pages a day (decision 3), so the queue moves slowly.

### What I changed
- CONTENT_PLAN.md: what-is-585-gold stays first with new 14K figures; egyptian-gold-pound moved up to sixth (Arabic Egypt queries rising); chuk-kam-gold moved behind it (Hong Kong 352 impressions); new topic sterling-silver-value ("how much is sterling silver worth", first seen this week) behind chuk-kam-gold; growth line on ten-tola-bar-guide. Each carries a "Growth (A07 2026-12-20)" line.
- GUIDES_PLAN.md: how-to-buy-gold-in-kenya moved to the top, how-to-buy-gold-in-sri-lanka second, growth line on how-to-store-gold-in-a-bank-locker (safe deposit box queries).
- Not added: UK tax, Singapore 999 and UAE silver pages (existing owners), Arabic head terms (/ar/gold-price/egp/ owns them).

## 2026-12-13 (Sunday, run 11:22Z)

### Method
No Claude in Chrome in this run, so no live Search Console read. Sources: `ops/data/gsc/latest.json` (API, status ok, pulled 09:39Z, data to 12 Dec, newest day partial), `ops/data/gsc/snapshot-2026-12-13.md` (CEO browser read, data to 11 Dec; top queries and indexing) and `ops/data/gsc/full-2026-12-11.md` (page-filter reads). No site: searches and no search rankings used.

### Totals (28 days, API)
| Measure | Now | 12 Dec baseline |
|---|---|---|
| Clicks | 15 | 6 |
| Impressions | 10,160 | 5,650 |
| CTR | 0.15% | 0.1% |
| Pages with impressions | 162 | 125 |
| Indexed (Pages report, snapshot 13 Dec) | 87, plus 12 crawled not indexed | 87 |
| Sitemap | 192 submitted, 0 errors, 0 warnings, read 12 Dec 19:54Z | |

By day (impressions, clicks, position): 7 Dec 539/2/39.1; 8 Dec 999/1/32.6; 9 Dec 1,689/2/40.0; 10 Dec 2,413/1/30.7; 11 Dec 2,717/5/24.2; 12 Dec 1,797/4/29.6 (partial). Impressions rose five times in five days; clicks per day rose from 1 or 2 to 4 or 5.
Devices: desktop 6,632 impressions, 5 clicks, position 30.1; mobile 3,495, 9 clicks, 32.3 (mobile CTR is three times desktop).

### Top queries (snapshot to 11 Dec; the API list was cut short, see "Data fix")
gold price today near tucson az 752 (0 clicks); gold rate today 425; gold price for today 319; gold price today 286; today gold rate 112; gold price 81 to 96 (1 click). Google answers these with the searcher's country page (/gold-price/usd/, /php/), as the 11 Dec page filter showed.
From the API sample (250 rows): the 14K cluster is the largest long-tail theme, about 90 impressions ("14k gold price singapore" 37 at 47.1, "14k gold price" 17, "14k gold price per gram" 11, white gold and chain variants). Smaller themes with no page: tola and TT bars ("10 tola gold price" at 6.5), vori, sovereign and pavan, odd karats in Pakistan (16K, 12K at positions 6.5 to 8), carat vs karat.

### Top pages (API, 28 days)
/gold-price/usd/ 1,112 at 9.3; /brl/ 755 at 9.7; /php/ 617 at 9.6; /sgd/ 611 at 48.5; /tools/gold-value-calculator/ 256 at 50.5; /hkd/ 247 at 30.5; /guides/what-is-916-gold/ 241 at 34.7; /jpy/ 232 at 19.1; /aud/ 205 at 69.2 (1 click); /guides/how-to-store-gold-safely/ 204 at 43.1 (1); /egp/ 201 at 20.0. All 15 clicks came from 13 pages; the three page-one price pages (USD, BRL, PHP: 2,484 impressions) have 0 clicks.

### Countries (API, partial list)
Brazil 1,031 impressions, 0 clicks, position 17.6 (largest country in the list); UK 581 (1); India 495 (2); Bangladesh 399 (1); Australia 341 (3, most clicks); UAE 211 (2); Canada 204; Saudi Arabia 177; Sri Lanka 163 (2). The US and the Philippines are missing because the pull kept only 30 rows.

### Findings
1. Growth is real: impressions 5,650 to 10,160 and clicks 6 to 15 against the 12 Dec baseline, position by day improving (39 to 24 on 11 Dec).
2. The click gap is on page-one country price pages (USD, BRL, PHP): titles and first lines decide it (A41, A32 already on it).
3. Brazil has the most impressions of any listed country and no guide, so a Brazil buying guide is the strongest new topic.
4. 14K is the main karat demand: answered by /gold-price/14k/ for price (decision 43) and by the 585 and 14K-stamp pages for the mark.

### What I changed
- CONTENT_PLAN.md: moved 13 topics to the top of the priority queue, each with a "Growth (A07 2026-12-13)" evidence line: what-is-585-gold, us-gold-jewellery-marks, sovereign-coin-and-pawn, ten-tola-bar-guide, vori-to-gram, carat-vs-karat, egyptian-gold-pound, gold-price-in-cairo-today, 9k-gold-explained, chuk-kam-gold, gold-price-in-istanbul-today, thai-gold-baht-weight, gold-rate-in-jeddah-today. New: 20k-16k-12k-gold (small, write only if sourced).
- GUIDES_PLAN.md: new topic how-to-buy-gold-in-brazil first; moved 10 up: Sri Lanka, Japan, Mexico, bank locker, sovereigns, Thailand, choosing a gold chain, New Zealand, Nepal, South Africa.
- Data fix (clear breakage, smallest change): tools/gsc_pull.py asked for 250 query rows and 30 country rows. The API orders by clicks, then by name, so the list held clicked queries and then zero-click queries alphabetically from "+916" to "160 gram..." (469 of 10,160 impressions) and dropped the biggest queries and the US. It now fetches all rows and keeps the top 250 by impressions (countries too). Takes effect at the next pull.
- Not added: city or country "gold price today" pages (head-term rule, decision 22); "near tucson az" stays with /gold-price/usd/.
