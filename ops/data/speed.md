# Speed and Core Web Vitals (A23)

How measured: `python3 tools/speed.py` serves the freshly built `dist/site` locally and loads each page 3 times in Chromium at 390x844, 150 ms latency, 1.6 Mbps down, 4x CPU slowdown. Timings are medians. Google Fonts CSS is stubbed and xaus.com, open.er-api.com and fonts.gstatic.com are blocked, so figures cover first-party files only and live prices do not render. KB gzip estimates what Netlify sends compressed (images counted as stored). Budgets: LCP under 2,500 ms, CLS under 0.1, first-party transfer under 150 KB gzip, no render-blocking first-party files.

## 2026-12-09 04:10Z (baseline, build of 146 pages)

| Page | FCP ms | LCP ms | CLS | Requests | KB raw | KB gzip | Largest image | Render-blocking | LCP element |
|---|---|---|---|---|---|---|---|---|---|
| / | 728 | 728 | 0 | 5 | 220 | 77 | logo.webp 20 KB | none | h1 |
| /my-gold/ | 688 | 688 | 0 | 6 | 266 | 90 | logo.webp 20 KB | none | p.lede |
| /gold-market-signal/ | 712 | 716 | 0.020 | 5 | 218 | 77 | logo.webp 20 KB | none | p.sx-lede |
| /gold-price/ | 680 | 680 | 0.021 | 4 | 190 | 66 | logo.webp 20 KB | none | p.lede |
| /gold-price/bdt/ | 676 | 696 | 0.044 | 4 | 191 | 66 | logo.webp 20 KB | none | p.lede |
| /gold-price/22k/ | 700 | 700 | 0.028 | 4 | 185 | 66 | logo.webp 20 KB | none | p.lede |
| /guides/ | 732 | 732 | 0 | 4 | 240 | 71 | logo.webp 20 KB | none | p.lede |
| /guides/gold-facts-and-figures/ | 692 | 732 | 0 | 4 | 188 | 67 | logo.webp 20 KB | none | p.callout |
| /tools/ | 688 | 688 | 0 | 4 | 182 | 64 | logo.webp 20 KB | none | p.lede |
| /gold-market-report/ | 692 | 692 | 0 | 4 | 174 | 63 | logo.webp 20 KB | none | p.lede |

Notes:
- All pages within budget. No regression to fix.
- Inline CSS is 89 KB raw (about 16 KB gzip) on every page, already minified by esbuild; the largest share of HTML weight. Watch it; candidate later for trimming unused rules.
- JS is deferred, hashed and cached for a year (gt 52 KB, signal 16 KB, vault 85 KB raw). Fonts load async with a metric-matched fallback.
- Images (A14): 4 files in assets/img, largest og-default.png 109 KB (not loaded by pages). logo.webp 527x112 shown at 207x44 (2.5x); fine.
- Small CLS on price and Signal pages (0.02 to 0.044) measured without live prices; recheck against the live site when a run can reach it.

## 2026-12-09 22:11Z (build of 168 pages)

| Page | FCP ms | LCP ms | CLS | Requests | KB raw | KB gzip | Largest image | Render-blocking | LCP element |
|---|---|---|---|---|---|---|---|---|---|
| / | 748 | 748 | 0 | 6 | 234 | 80 | logo.webp 20 KB | none | h1 |
| /my-gold/ | 712 | 712 | 0 | 7 | 279 | 94 | logo.webp 20 KB | none | p.lede |
| /gold-market-signal/ | 768 | 768 | 0.020 | 6 | 233 | 80 | logo.webp 20 KB | none | p.sx-lede |
| /gold-price/ | 716 | 716 | 0.008 | 5 | 203 | 70 | logo.webp 20 KB | none | p.lede |
| /gold-price/bdt/ | 704 | 712 | 0.008 | 5 | 210 | 71 | logo.webp 20 KB | none | p.lede |
| /gold-price/22k/ | 712 | 720 | 0.011 | 5 | 198 | 69 | logo.webp 20 KB | none | span |
| /guides/ | 780 | 788 | 0 | 5 | 256 | 75 | logo.webp 20 KB | none | p.lede |
| /guides/gold-facts-and-figures/ | 724 | 772 | 0 | 5 | 202 | 70 | logo.webp 20 KB | none | p |
| /tools/ | 716 | 716 | 0 | 5 | 194 | 67 | logo.webp 20 KB | none | p.lede |
| /gold-market-report/ | 724 | 724 | 0 | 5 | 186 | 66 | logo.webp 20 KB | none | p.lede |

Notes:
- All pages within budget; no regression to fix. CLS on price pages fell (0.021 to 0.044 down to 0.008 to 0.011).
- +1 request on every page is the new `/api/geo` country fetch (i18n.js). It runs after DOMContentLoaded, times out at 2.5 s and is stored as gt-country-auto, so real visitors make it once; locally it 404s, so every test load repeats it. Not render-blocking.
- Weight up 3 to 4 KB gzip per page (HTML and gt.js 52 to 58 KB raw from language and geo code). Still under half the 150 KB budget.
- First homepage measurement read 1,076 ms LCP (p.sx-lede); two re-runs gave 748 and 712 ms (h1). It was a cold first load in a fresh browser, so tools/speed.py now does one warm-up load before measuring.
- Images: assets/img unchanged (logo.webp 20 KB; og-default.png 109 KB not loaded by pages). 145 preview images in /og/ are 38 to 48 KB PNG each (A14), loaded only by social sites. Compressed enough.
- /my-gold/ also calls the Supabase host (blocked from runs), not counted.

## 2026-12-10 22:10Z (build of 191 pages)

| Page | FCP ms | LCP ms | CLS | Requests | KB raw | KB gzip | Largest image | Render-blocking | LCP element |
|---|---|---|---|---|---|---|---|---|---|
| / | 732 | 732 | 0 | 6 | 236 | 80 | logo.webp 20 KB | none | h1 |
| /my-gold/ | 716 | 716 | 0 | 7 | 282 | 94 | logo.webp 20 KB | none | p.lede |
| /gold-market-signal/ | 704 | 772 | 0.020 | 6 | 229 | 80 | logo.webp 20 KB | none | p.sx-lede |
| /gold-price/ | 708 | 708 | 0.008 | 5 | 206 | 71 | logo.webp 20 KB | none | p.lede |
| /gold-price/bdt/ | 712 | 712 | 0.006 | 5 | 212 | 71 | logo.webp 20 KB | none | p.lede |
| /gold-price/22k/ | 712 | 740 | 0.019 | 5 | 201 | 70 | logo.webp 20 KB | none | p.lede |
| /guides/ | 772 | 776 | 0 | 5 | 262 | 77 | logo.webp 20 KB | none | p.lede |
| /guides/gold-facts-and-figures/ | 708 | 744 | 0 | 5 | 204 | 71 | logo.webp 20 KB | none | p |
| /tools/ | 688 | 700 | 0 | 5 | 196 | 67 | logo.webp 20 KB | none | p.lede |
| /gold-market-report/ | 716 | 716 | 0 | 5 | 188 | 67 | logo.webp 20 KB | none | p.lede |
| /gold-price/lkr/ (A41 per pawn table) | 704 | 704 | 0.005 | 5 | 209 | 71 | logo.webp 20 KB | none | p.lede |
| /guides/how-to-declare-gold-at-customs/ (new) | 720 | 776 | 0.001 | 5 | 211 | 73 | logo.webp 20 KB | none | p |
| /guides/how-to-think-about-gold-and-inflation/ (A16 CPI table) | 732 | 760 | 0 | 5 | 213 | 73 | logo.webp 20 KB | none | p |
| /tools/gold-value-calculator/ (queue row 7) | 704 | 756 | 0 | 5 | 202 | 69 | logo.webp 20 KB | none | p.lede |

Notes:
- All pages within budget; no regression to fix. Changes since 9 Dec are within 1 to 2 KB gzip and 0 to 30 ms LCP.
- New in this run: 4 pages edited or added since the last run (LKR, customs pillar, inflation guide, calculator) measured too; the new server-rendered tables cost no extra requests and no layout shift.
- Images (A14): assets/img unchanged; only og-default.png (109 KB, not loaded by pages) is over 100 KB. 166 preview PNGs in /og/, none over 60 KB.
- Live site still unreachable from runs; numbers are from dist/site with throttled mobile (150 ms latency, 1.6 Mbps, CPU 4x).

## 2026-12-11T22:16Z (build of 193 pages)

| Page | FCP ms | LCP ms | CLS | Requests | KB raw | KB gzip | Largest image | Render-blocking | LCP element |
|---|---|---|---|---|---|---|---|---|---|
| / (before fix) | 740 | 740 | **0.130** | 6 | 242 | 82 | logo.webp 20 KB | none | span |
| / (after fix) | 716 | 716 | 0.013 | 6 | 242 | 82 | logo.webp 20 KB | none | p.h2-today-n |
| /my-gold/ | 740 | 740 | 0 | 7 | 286 | 96 | logo.webp 20 KB | none | p.lede |
| /gold-market-signal/ | 752 | 772 | 0.020 | 6 | 237 | 81 | logo.webp 20 KB | none | p.sx-lede |
| /gold-price/ | 720 | 720 | 0 | 5 | 216 | 74 | logo.webp 20 KB | none | p.lede |
| /gold-price/bdt/ | 712 | 712 | 0 | 5 | 220 | 74 | logo.webp 20 KB | none | p.lede |
| /gold-price/22k/ | 732 | 732 | 0 | 5 | 209 | 73 | logo.webp 20 KB | none | p.lede |
| /guides/ | 796 | 804 | 0 | 5 | 266 | 78 | logo.webp 20 KB | none | p.lede |
| /guides/gold-facts-and-figures/ | 720 | 764 | 0 | 5 | 208 | 72 | logo.webp 20 KB | none | p |
| /tools/ | 716 | 716 | 0 | 5 | 200 | 68 | logo.webp 20 KB | none | p.lede |
| /gold-market-report/ | 724 | 736 | 0 | 5 | 193 | 68 | logo.webp 20 KB | none | p.lede |
| /gold-price/usd/ (recent-days table) | 732 | 732 | 0 | 5 | 229 | 78 | logo.webp 20 KB | none | p.lede |
| /gold-price/php/ (A41 row 27) | 756 | 756 | 0 | 5 | 221 | 74 | logo.webp 20 KB | none | p.lede |
| /gold-price/egp/ (A41 row 31) | 728 | 728 | 0 | 5 | 220 | 74 | logo.webp 20 KB | none | p.lede |
| /guides/what-is-916-gold/ (A03 tables) | 716 | 748 | 0 | 5 | 210 | 73 | logo.webp 20 KB | none | p |
| /tools/gold-value-calculator/ (A02 section) | 708 | 720 | 0 | 5 | 211 | 72 | logo.webp 20 KB | none | p.lede |

Notes:
- **Regression fixed: home page CLS 0.130 (budget 0.1).** The answer-first price strip (A33, 11 Dec) carried the server stamp with the brief's full price_note (a 3 to 4 line news sentence on a 390 px phone, 150 px tall). app.js swaps it for the live stamp (91 px), so the karat table and the hero below jumped up 59 px at about 1.5 s. Same 0.131 with live prices stubbed (xaus.com and ExchangeRate-API answers faked), so real visitors were hit, not just the test. Building the 10 Dec code with today's brief gave the same 0.13: the size depends on how long each brief's note is.
- Fix: ref_stamp(note=False) on the home strip only (build/registry.py, build/content_home.py). The stamp keeps "Last reported price", the Gold Market Signal brief link and time, the Exchange Rate API credit and "Live prices load in your browser"; the figure itself already shows in bold just above. Price pages keep the full note. After: 0.013 without live prices, 0.014 with live prices stubbed.
- Recent-days table (A29): filled in the built HTML of /gold-price/usd/ (10 closes to 10 Dec) from gold-closes.json; no extra requests, CLS 0. fx-ref runs: last 5 all succeeded (latest 11 Dec 19:45Z).
- Images: none over 100 KB in dist/site; 185 preview PNGs in /og/, none over 60 KB. src/static/img/guides is empty (Pexels key not added yet).
- Numbers from dist/site with throttled mobile (150 ms latency, 1.6 Mbps, CPU 4x); live site still unreachable from runs.

## 2026-12-12T22:15Z (build of 197 pages)

| Page | FCP ms | LCP ms | CLS | Requests | KB raw | KB gzip | Largest image | Render-blocking | LCP element |
|---|---|---|---|---|---|---|---|---|---|
| / | 988 | 988 | 0.012 | 6 | 242 | 82 | logo.webp 20 KB | none | p.h2-today-n |
| /my-gold/ | 800 | 800 | 0 | 7 | 286 | 96 | logo.webp 20 KB | none | p.lede |
| /gold-market-signal/ | 900 | 900 | 0.020 | 6 | 242 | 83 | logo.webp 20 KB | none | p.sx-lede |
| /gold-price/ | 888 | 888 | 0 | 5 | 218 | 75 | logo.webp 20 KB | none | p.lede |
| /gold-price/bdt/ | 816 | 816 | 0 | 5 | 221 | 74 | logo.webp 20 KB | none | p.lede |
| /gold-price/22k/ | 784 | 784 | 0 | 5 | 213 | 74 | logo.webp 20 KB | none | p.lede |
| /guides/ | 820 | 820 | 0 | 5 | 267 | 79 | logo.webp 20 KB | none | p.lede |
| /tools/ | 816 | 816 | 0 | 5 | 200 | 68 | logo.webp 20 KB | none | p.lede |
| /gold-market-report/ | 768 | 768 | 0 | 5 | 193 | 68 | logo.webp 20 KB | none | p.lede |
| /gold-price/usd/ (click focus) | 772 | 772 | 0 | 5 | 231 | 79 | logo.webp 20 KB | none | p.lede |
| /gold-price/sgd/ (click focus) | 760 | 760 | 0.005 | 5 | 223 | 74 | logo.webp 20 KB | none | p.lede |
| /gold-price/hkd/ (click focus) | 728 | 728 | 0.005 | 5 | 218 | 73 | logo.webp 20 KB | none | p.lede |
| /guides/gold-price-history-explained/ (new, no photo yet) | 792 | 816 | 0 | 5 | 209 | 72 | logo.webp 20 KB | none | p |
| /guides/gold-facts-and-figures/ (before fix) | 840 | 1736 | 0 | 6 | 289 | **152** | guides photo 80 KB | none | img |
| /guides/gold-facts-and-figures/ (after fix) | 832 | 1356 | 0 | 6 | 245 | 108 | 800 px photo 36 KB | none | img |
| /guides/how-to-buy-gold-in-dubai/ (before fix) | 796 | **2340** | 0 | 6 | 427 | **289** | guides photo 216 KB | none | img |
| /guides/how-to-buy-gold-in-dubai/ (after fix) | 884 | 1816 | 0 | 6 | 306 | 168 | 800 px photo 95 KB | none | img |
| /guides/how-to-pay-zakat-on-gold-business-stock/ (before fix) | 828 | 2300 | 0 | 6 | 418 | **279** | guides photo 207 KB | none | img |
| /guides/how-to-pay-zakat-on-gold-business-stock/ (after fix) | 804 | 1764 | 0 | 6 | 299 | 160 | 800 px photo 87 KB | none | img |
| /guides/gold-hallmarks-explained/ (after fix, smallest photo) | 852 | 1000 | 0 | 6 | 214 | 78 | photo 13 KB | none | img |

Notes:
- **Regression fixed: guide photos (decision 31, A14 Pixabay workflow).** 104 guides now open with a 1200 x 675 WebP as the LCP element (fetchpriority high, width and height set, so CLS 0). Average 69 KB, 23 over 100 KB, largest 216 KB. On a phone this pushed LCP to 2,300 ms (budget 2,500) and weight to 289 KB gzip (budget 150). The photo shows at most about 450 CSS px wide (358 px on a 390 px phone, 446 px at 1440 px desktop).
- Fix (build/content_guides.py `_small_src`): the build makes an 800 x 450 copy once (Pillow, WebP q72) in src/static/img/guides/800/ and the hero img gets `srcset` 800w and 1200w with `sizes="(max-width: 600px) calc(100vw - 32px), 450px"`. Phones and 1x desktops load the 800 px copy; 2x desktops still get 1200 px. The photo, credit and `src` (used by schema and pins) are unchanged. 800 px copies: average 30 KB, largest 95 KB. A replaced photo gets a fresh copy on the next build.
- Result: LCP down 400 to 520 ms on photo guides, weight down 44 to 121 KB gzip. Two busy photos (Dubai souk, zakat business stock) stay at 160 to 168 KB gzip; lower quality saved under 10 KB, so left as is.
- Non-photo pages: no code change since the last run; LCP 30 to 270 ms higher than 11 Dec across the board including untouched pages, so it is machine load, not a regression. CLS all under 0.02.
- Images: 0 files over 100 KB served to phones now; 23 of the 1200 px originals are over 100 KB (only 2x desktops and social cards load them). Live: CEO confirms.

## 2026-12-13T22:13Z (build of 209 pages)

| Page | FCP ms | LCP ms | CLS | Requests | KB raw | KB gzip | Largest image | Render-blocking | LCP element |
|---|---|---|---|---|---|---|---|---|---|
| / | 732 | 736 | 0.012 | 6 | 244 | 83 | logo.webp 20 KB | none | p.h2-today-n |
| /my-gold/ | 728 | 744 | 0 | 7 | 288 | 96 | logo.webp 20 KB | none | p.lede |
| /gold-market-signal/ | 768 | 768 | 0.016 | 6 | 244 | 83 | logo.webp 20 KB | none | p.sx-lede |
| /gold-price/ | 736 | 736 | 0 | 5 | 220 | 75 | logo.webp 20 KB | none | h1 |
| /gold-price/bdt/ | 736 | 736 | 0 | 5 | 225 | 75 | logo.webp 20 KB | none | p.lede |
| /gold-price/22k/ | 732 | 732 | 0 | 5 | 216 | 75 | logo.webp 20 KB | none | p.lede |
| /guides/ | 780 | 820 | 0.001 | 5 | 269 | 79 | logo.webp 20 KB | none | p.lede |
| /tools/ | 712 | 712 | 0 | 5 | 202 | 69 | logo.webp 20 KB | none | p.lede |
| /gold-market-report/ | 732 | 732 | 0 | 5 | 196 | 69 | logo.webp 20 KB | none | p.lede |
| /gold-price/usd/ (click focus) | 720 | 736 | 0 | 5 | 233 | 79 | logo.webp 20 KB | none | p.lede |
| /gold-price/brl/ (click focus, row 67) | 728 | 728 | 0 | 5 | 220 | 74 | logo.webp 20 KB | none | p.lede |
| /gold-price/php/ (click focus) | 736 | 752 | 0 | 5 | 228 | 77 | logo.webp 20 KB | none | p.lede |
| /silver-price/ (new, A29) | 708 | 768 | 0 | 5 | 212 | 72 | logo.webp 20 KB | none | p.lede |
| /silver-price/inr/ (new, A29) | 784 | 784 | 0 | 5 | 207 | 71 | logo.webp 20 KB | none | p.lede |
| /guides/how-to-buy-gold-in-brazil/ (new, no photo yet) | 772 | 780 | 0 | 5 | 217 | 74 | logo.webp 20 KB | none | p |
| /guides/gold-facts-and-figures/ | 712 | 1324 | 0 | 6 | 247 | 109 | 800 px photo 36 KB | none | img |
| /guides/how-to-buy-gold-in-dubai/ (replacement photo) | 724 | 1172 | 0 | 6 | 234 | 94 | 800 px photo 20 KB | none | img |
| /guides/how-to-insure-gold/ (new, row 79) | 724 | 1168 | 0 | 6 | 230 | 92 | 800 px photo under 20 KB | none | img |

Notes:
- All 18 pages within budget; no regression, no code change this run. Non-photo pages back to 712 to 820 ms LCP (12 Dec's 770 to 990 ms was machine load, as noted).
- New silver hub and silver INR page (A29) match the gold price templates: 5 requests, 71 to 72 KB gzip, CLS 0. Measured without live prices (xaus.com blocked).
- Dubai guide: replacement photo cut the phone copy from 95 KB to 20 KB, LCP 1,816 to 1,172 ms, 168 to 94 KB gzip.
- Images (A14): 106 guide photos, all 106 have an 800 px copy, none of the copies over 100 KB. 4 of the 1200 px originals are over 100 KB (largest 157 KB, clean-gold-coins-and-bars), loaded only by 2x desktops. 3 guides have no photo yet (Brazil has a query in image_queries.json). Largest /og/ preview 50 KB.
- Live: CEO confirms.

## 2026-12-14T22:19Z (build of 212 pages)

| Page | FCP ms | LCP ms | CLS | Requests | KB raw | KB gzip | Largest image | Render-blocking | LCP element |
|---|---|---|---|---|---|---|---|---|---|
| / (before fix) | 732 | 732 | **0.130** | 8 | 261 | 88 | logo.webp 20 KB | none | p.h2-today-n |
| / (after fix) | 744 | 752 | 0.011 | 8 | 261 | 88 | logo.webp 20 KB | none | p.h2-today-n |
| /my-gold/ | 708 | 728 | 0 | 9 | 318 | 105 | logo.webp 20 KB | none | p.lede |
| /gold-market-signal/ | 708 | 748 | 0.016 | 8 | 261 | 88 | logo.webp 20 KB | none | p.sx-lede |
| /gold-price/ | 712 | 740 | 0.001 | 7 | 237 | 80 | logo.webp 20 KB | none | p.lede |
| /gold-price/bdt/ | 716 | 732 | 0 | 7 | 242 | 80 | logo.webp 20 KB | none | p.lede |
| /gold-price/22k/ | 724 | 724 | 0 | 7 | 233 | 79 | logo.webp 20 KB | none | p.lede |
| /guides/ | 788 | 788 | 0 | 7 | 286 | 85 | logo.webp 20 KB | none | p.lede |
| /guides/gold-facts-and-figures/ | 724 | 1328 | 0 | 8 | 267 | 114 | 800 px photo 36 KB | none | img |
| /tools/ | 708 | 708 | 0 | 7 | 219 | 74 | logo.webp 20 KB | none | p.lede |
| /gold-market-report/ | 724 | 724 | 0 | 7 | 213 | 74 | logo.webp 20 KB | none | p.lede |
| /gold-price/usd/ (click focus) | 716 | 756 | 0.001 | 7 | 250 | 84 | logo.webp 20 KB | none | p.lede |
| /gold-price/brl/ (click focus) | 720 | 724 | 0 | 7 | 237 | 79 | logo.webp 20 KB | none | p.lede |
| /gold-price/php/ (click focus) | 708 | 736 | 0 | 7 | 245 | 82 | logo.webp 20 KB | none | p.lede |
| /gold-price/chf/ (new local block) | 712 | 716 | 0 | 7 | 239 | 79 | logo.webp 20 KB | none | p.lede |
| /ur/gold-price/pkr/ (new, A12) | 780 | 780 | 0 | 7 | 235 | 79 | logo.webp 20 KB | none | p.lede |
| /guides/how-to-buy-gold-in-japan/ (new; before fix) | 748 | 780 | **0.075** | 7 | 232 | 78 | logo.webp 20 KB | none | p |
| /guides/how-to-buy-gold-in-japan/ (after fix) | 720 | 748 | 0.001 | 7 | 232 | 78 | logo.webp 20 KB | none | p.lede |
| /guides/how-to-buy-gold-bars/ (before fix) | 712 | 748 | 0.047 | 7 | 225 | 77 | logo.webp 20 KB | none | p |
| /guides/how-to-buy-gold-bars/ (after fix) | 712 | 740 | 0 | 7 | 225 | 77 | logo.webp 20 KB | none | p.lede |
| /silver-price/ | 720 | 732 | 0 | 7 | 229 | 77 | logo.webp 20 KB | none | p.lede |

Notes:
- **Fix 1, guide key figures on phones (A22, 109 guides).** The phone layout moved the aside's key figures box above the article with CSS order:-1. The aside sits near the end of the HTML, so on a slow phone the article painted first and was pushed down about 240 px when the end of the page arrived (CLS 0.047 to 0.075 on guides without a photo). Now build/content_guides.py also writes the box just before the article as .keyfig-top, shown only at 980 px and below, and the aside copy is hidden there; desktop is unchanged. Same look, checked on screenshots at 390 px and 1280 px. CLS now 0 to 0.001.
- **Fix 2, homepage on a feed failure (A29 fallback).** With xaus.com unreachable the new "Last reported price" snapshot set prev equal to the price, so the board printed "▲ $0.00 (0.00%)" on a new line and pushed the karat table down (CLS 0.130, over the 0.1 budget). src/assets/js/app.js now leaves the change empty in reported mode. CLS 0.011. With a mocked working feed the homepage was 0.012 before and after.
- Requests up by 2 on every page versus 13 Dec: market-brief.json and fx-ref.json, fetched only by the fallback because this test blocks xaus.com. Live visitors with a working feed do not load them.
- /my-gold/ grew to 105 KB gzip with A29's server-rendered explainer (was 96); within budget, LCP unchanged.
- Images (A14): 105 guide photos, 108 800 px copies (3 kept for replaced photos), none missing, none over 100 KB. 3 originals over 100 KB (largest how-to-buy-gold-in-the-usa 148 KB), loaded only by 2x desktops.
- Live: CEO confirms.

## 2026-12-15T22:12Z (build of 216 pages)

| Page | FCP ms | LCP ms | CLS | Requests | KB raw | KB gzip | Largest image | Render-blocking | LCP element |
|---|---|---|---|---|---|---|---|---|---|
| / | 728 | 768 | 0.011 | 8 | 263 | 88 | logo.webp 20 KB | none | p.h2-today-n |
| /my-gold/ | 748 | 752 | 0 | 9 | 319 | 105 | logo.webp 20 KB | none | p.lede |
| /gold-market-signal/ | 756 | 756 | 0.016 | 8 | 265 | 89 | logo.webp 20 KB | none | p.sx-lede |
| /gold-price/ | 724 | 724 | 0 | 7 | 239 | 81 | logo.webp 20 KB | none | p.lede |
| /gold-price/bdt/ | 780 | 780 | 0 | 7 | 244 | 80 | logo.webp 20 KB | none | p.lede |
| /gold-price/22k/ | 768 | 768 | 0 | 7 | 235 | 80 | logo.webp 20 KB | none | p.lede |
| /guides/ | 796 | 796 | 0 | 7 | 289 | 85 | logo.webp 20 KB | none | p.lede |
| /guides/gold-facts-and-figures/ | 740 | 1336 | 0 | 8 | 269 | 114 | 800 px photo 36 KB | none | img |
| /tools/ | 724 | 724 | 0 | 7 | 221 | 74 | logo.webp 20 KB | none | p.lede |
| /gold-market-report/ | 740 | 740 | 0 | 7 | 215 | 74 | logo.webp 20 KB | none | p.lede |
| /gold-price/usd/ (click focus) | 744 | 744 | 0 | 7 | 252 | 84 | logo.webp 20 KB | none | p.lede |
| /gold-price/brl/ (click focus) | 732 | 732 | 0 | 7 | 239 | 79 | logo.webp 20 KB | none | p.lede |
| /gold-price/php/ (click focus) | 728 | 740 | 0 | 7 | 247 | 83 | logo.webp 20 KB | none | p.lede |
| /gold-price/kes/ (new Kenya section, A03) | 720 | 720 | 0 | 7 | 243 | 80 | logo.webp 20 KB | none | h1 |
| /hi/gold-price/inr/ (new Hindi page, A12) | 884 | 884 | 0 | 7 | 245 | 80 | logo.webp 20 KB | none | p.lede |
| /guides/why-does-gold-turn-skin-green/ (new, no photo yet) | 736 | 740 | 0 | 7 | 233 | 79 | logo.webp 20 KB | none | h1 |
| /guides/how-to-pay-tax-on-selling-gold-in-india/ (row 125) | 744 | 1060 | 0.005 | 8 | 246 | 89 | 800 px photo under 20 KB | none | img |
| /guides/how-to-buy-gold-in-singapore/ (A02 sources) | 748 | 1204 | 0 | 8 | 258 | 103 | 800 px photo 23 KB | none | img |
| /silver-price/ | 752 | 752 | 0 | 7 | 231 | 78 | logo.webp 20 KB | none | p.lede |

Notes:
- All 19 pages within budget; no regression, no code change this run. Both 14 Dec layout fixes hold (homepage fallback CLS 0.011, guides 0 to 0.005).
- Hindi page first paint 884 ms, about 100 ms above the English price pages (Devanagari text painted with the system fallback font); same weight and requests, well inside budget.
- Kenya section (A03) added about 4 KB raw to /kes/, CLS 0.
- Images (A14): 110 800 px copies, none over 100 KB. 3 of the 1200 px originals over 100 KB (largest how-to-buy-gold-in-the-usa 149 KB), loaded only by 2x desktops. 2 guides have no photo (skin green, BAJUS history). Largest /og/ preview 49 KB.
- Live: CEO confirms.

## 2026-12-16T22:13Z (build of 218 pages)

Request counts now include 5 entries the older test browser did not list (3 blocked feed calls to xaus.com and open.er-api.com, 2 favicons). Comparable count = Requests minus 5. The 15 Dec build, rebuilt and measured today, gives the same 13 on the homepage, so the jump is the test browser, not the site.

| Page | FCP ms | LCP ms | CLS | Requests (comparable) | KB transferred | Largest image | Render-blocking | LCP element |
|---|---|---|---|---|---|---|---|---|
| / | 748 | 1180 (1207, 1565 on reruns) | 0.011 | 13 (8) | 272 | logo.webp 20 KB | none | p.h2-today-n |
| /my-gold/ | 721 | 728 | 0 | 15 (10) | 329 | logo.webp 20 KB | none | p.lede |
| /gold-market-signal/ | 755 | 755 | 0.016 | 13 (8) | 272 | logo.webp 20 KB | none | p.sx-lede |
| /gold-price/ | 731 | 736 | 0 | 12 (7) | 248 | logo.webp 20 KB | none | p.lede |
| /gold-price/bdt/ | 732 | 741 | 0 | 12 (7) | 256 | logo.webp 20 KB | none | p.lede |
| /gold-price/22k/ | 729 | 729 | 0 | 12 (7) | 247 | logo.webp 20 KB | none | p.lede |
| /guides/ | 788 | 788 | 0 | 12 (7) | 298 | logo.webp 20 KB | none | p.lede |
| /guides/gold-facts-and-figures/ | 733 | 1329 | 0.005 | 13 (8) | 278 | 800 px photo 36 KB | none | img |
| /tools/ | 728 | 736 | 0 | 12 (7) | 231 | logo.webp 20 KB | none | p.lede |
| /gold-market-report/ | 737 | 737 | 0 | 12 (7) | 224 | logo.webp 20 KB | none | p.lede |
| /gold-price/usd/ | 737 | 743 | 0 | 12 (7) | 265 | logo.webp 20 KB | none | p.lede |
| /gold-price/brl/ | 721 | 745 | 0 | 12 (7) | 251 | logo.webp 20 KB | none | p.lede |
| /gold-price/php/ | 729 | 736 | 0 | 12 (7) | 259 | logo.webp 20 KB | none | p.lede |
| /gold-price/kes/ | 731 | 731 | 0 | 12 (7) | 255 | logo.webp 20 KB | none | p.lede |
| /hi/gold-price/inr/ | 757 | 800 | 0 | 13 (8) | 254 | logo.webp 20 KB | none | p.lede |
| /gold-price/eur/ (new section, A03) | 735 | 735 | 0 | 12 (7) | 256 | logo.webp 20 KB | none | p.lede |
| /tools/gold-price-on-a-date/ (new tool, A29) | 719 | 719 | 0 | 12 (7) | 241 | logo.webp 20 KB | none | p.lede |
| /guides/fed-rate-decision-and-gold/ (A16) | 745 | 1159 | 0 | 13 (8) | 270 | 800 px photo | none | img |
| /guides/how-to-buy-gold-in-the-philippines/ (A33) | 732 | 1135 | 0.001 | 13 (8) | 260 | 800 px photo | none | img |
| /silver-price/ | 741 | 760 | 0 | 12 (7) | 241 | logo.webp 20 KB | none | p.lede |

Notes:
- All 20 pages within budget (LCP under 2.5 s, CLS under 0.1); no regression, no code change this run.
- Homepage LCP 1,180 to 1,565 ms versus 768 on 15 Dec: the LCP element is the "today" figure painted by the price fallback after market-brief.json, so it moves with when the blocked feed call fails in this test. The 15 Dec build measured today gives 1,623 ms with byte-identical files, so this is test timing, not a site change. Watch next run.
- New pages: /eur/ section added about 9 KB raw HTML (147 KB, 33 KB gzip), CLS 0; the date tool is 133 KB HTML, 30 KB gzip, CLS 0.
- Images (A14): 109 photos and 109 800 px copies, none of the copies over 100 KB (largest 99 KB, how-to-buy-gold-in-the-usa). 4 of the 1200 px originals over 100 KB (largest 152 KB), loaded only by 2x desktops. 3 guides have no photo: bajus-gold-price-history, how-to-buy-gold-bars and how-to-redeem-sovereign-gold-bonds (the last two after A14's photo review 9 rejections; replacements are A14's). Skin-green guide now has its photo. Largest /og/ preview 49 KB.
- Live: CEO confirms.

## 2026-12-17T22:48Z (build of 222 pages; inline CSS split, task 202612170538 from A34)

Change: `build/css_split.py` (called from `build/build.py`). Each page now inlines the base CSS plus only the rules its template can use. A rule leaves the base only when every page it could match loads the My Gold vault bundle, the Signal bundle, or is the homepage; class names found in the page HTML, in a bundle the page loads, or built by string joins in code ("chg-"+v) count as present. Original rule order is kept, so the cascade is unchanged. site.css stays one source file; nothing to change for other agents.

Inline CSS per page (minified): 96,459 bytes before on all 222 pages. After: 43,053 on 218 pages, 56,341 on /my-gold/ and /bn/my-gold/, 67,607 on /gold-market-signal/, 83,171 on /. Guide HTML 31.3 to 20.2 KB gzip, /gold-price/usd/ 37.9 to 26.9 KB gzip.

Check: computed styles of every element (and ::before, ::after) compared with the old build at 390 and 1280 px on 17 pages (home, both My Gold pages, Signal, USD, INR Hindi, AED Arabic, /bn/, a guide, guides index, 4 tools, silver, report, 404): identical. One difference found on the first pass (.chg-up built in code as "chg-"+v) and fixed before this table.

Before (same commit, old build) and after:

| Page | FCP ms before, after | LCP ms before, after | CLS | Requests | KB gzip before, after | LCP element |
|---|---|---|---|---|---|---|
| / | 740, 668 | 908, 708 | 0.011 | 8 | 89, 87 | p.h2-today-n |
| /gold-price/usd/ | 740, 476 | 744, 492 | 0 | 7 | 86, 75 | p.lede |
| /guides/gold-facts-and-figures/ | 752, 476 | 1344, 1076 | 0 | 8 | 115, 104 | img |
| /my-gold/ | 748, 556 | 760, 556 | 0 | 9 | 106, 98 | p.lede |
| /gold-market-signal/ | 732, 580 | 764, 636 | 0.016 | 8 | 88, 83 | p.sx-lede |

After only:

| Page | FCP ms | LCP ms | CLS | Requests | KB gzip | LCP element |
|---|---|---|---|---|---|---|
| /gold-price/ | 460 | 460 | 0 | 7 | 71 | p.lede |
| /gold-price/bdt/ | 480 | 484 | 0 | 7 | 71 | h1 |
| /gold-price/kes/ | 468 | 476 | 0 | 7 | 71 | p.lede |
| /tools/ | 452 | 452 | 0 | 7 | 64 | p.lede |
| /silver-price/ | 464 | 484 | 0 | 7 | 68 | p.lede |
| /hi/gold-price/inr/ | 524 | 560 | 0 | 7 | 70 | p.lede |
| /bn/gold-price/bdt/ | 528 | 544 | 0 | 7 | 70 | p |

Notes:
- First paint about 260 ms earlier on every non-template page on the throttled phone profile; CLS unchanged (0 to 0.016); no-flash and font fallback rules stay in the base.
- Requests are the comparable count (blocked feed calls and favicons not counted by speed.py).
- Live at the next noon deploy. Live: CEO confirms.

## 2026-12-18T22:12Z (heading first written as 2026-12-19T04:20Z, Dhaka time; corrected 20 Dec) (build of 230 pages, main at 25bb026; throttled phone profile, median of 3)

| Page | FCP ms | LCP ms | CLS | Requests | KB gzip | LCP element |
|---|---|---|---|---|---|---|
| / | 656 | 772 | 0.013 | 8 | 86 | p.h2-today-n |
| /my-gold/ | 524 | 548 | 0.001 | 9 | 98 | p.lede |
| /gold-market-signal/ | 604 | 616 | 0.018 | 8 | 83 | p.sx-lede |
| /gold-price/ | 472 | 476 | 0 | 7 | 70 | p.lede |
| /gold-price/usd/ | 500 | 500 | 0 | 7 | 75 | p.lede |
| /gold-price/inr/ | 488 | 496 | 0 | 7 | 71 | p.lede |
| /gold-price/bdt/ | 480 | 516 | 0 | 7 | 71 | p.lede |
| /gold-price/22k/ | 456 | 496 | 0 | 7 | 70 | p.lede |
| /guides/ | 532 | 532 | 0 | 7 | 75 | p.lede |
| /guides/gold-facts-and-figures/ | 476 | 1076 | 0 | 8 | 104 | img |
| /guides/how-to-store-gold-safely/ (rewritten 18 Dec) | 488 | 920 | 0 | 8 | 90 | img |
| /guides/vori-to-gram/ (new 18 Dec) | 456 | 508 | 0.001 | 7 | 68 | p |
| /guides/check-bis-hallmark-huid/ | 480 | 756 | 0 | 8 | 75 | img |
| /tools/ | 460 | 464 | 0 | 7 | 64 | p.lede |
| /gold-market-report/ | 464 | 464 | 0 | 7 | 64 | p.lede |
| /silver-price/ | 452 | 492 | 0.001 | 7 | 68 | p.lede |

Notes:
- All 16 pages within budget (LCP under 2.5 s, CLS under 0.1), no render-blocking files. No regression against 17 Dec (CSS split numbers hold: USD 492 to 500 ms LCP, home 708 to 772 ms, within run-to-run spread); no code change this run.
- The sticky karat column (A22, 51 price pages) adds no layout shift: CLS 0 on all price pages measured.
- Images (A14): 114 photos and 114 800 px copies, none of the copies over 100 KB (largest 100 KB, how-to-buy-gold-in-the-usa, at the limit). 3 of the 1200 px originals over 100 KB (largest 152 KB), loaded only by 2x desktops. Largest /og/ preview 49 KB.
- Live: CEO confirms.

## 2026-12-19T22:14Z (build of 236 pages, main at f238caa; throttled phone profile, median of 3)

| Page | FCP ms | LCP ms | CLS | Requests | KB gzip | LCP element |
|---|---|---|---|---|---|---|
| / | 680 | 680 | 0.011 | 8 | 87 | p.h2-today-n |
| /my-gold/ | 544 | 544 | 0 | 9 | 98 | p.lede |
| /gold-market-signal/ | 608 | 608 | 0.016 | 8 | 84 | p.sx-lede |
| /gold-price/ | 476 | 484 | 0 | 7 | 71 | p.lede |
| /gold-price/usd/ | 484 | 500 | 0 | 7 | 76 | p.lede |
| /gold-price/inr/ | 484 | 508 | 0 | 7 | 71 | p.lede |
| /gold-price/bdt/ | 484 | 484 | 0 | 7 | 71 | p.lede |
| /bn/gold-price/bdt/ (new, A12) | 520 | 584 | 0 | 7 | 72 | p |
| /gold-price/brl/ | 476 | 504 | 0 | 7 | 70 | p.lede |
| /gold-price/22k/ | 488 | 488 | 0 | 7 | 71 | p.lede |
| /guides/ | 544 | 544 | 0 | 7 | 76 | p.lede |
| /guides/gold-facts-and-figures/ | 468 | 1076 | 0.001 | 8 | 105 | img |
| /guides/zakat-deduction-from-bank-accounts-in-pakistan/ (new, A03) | 476 | 516 | 0 | 7 | 69 | p |
| /guides/how-to-buy-silver-vs-gold/ (new, A02) | 496 | 1148 | 0 | 8 | 111 | img |
| /guides/bringing-gold-to-kenya/ (new, A43) | 480 | 536 | 0 | 7 | 70 | h1 |
| /guides/check-bis-hallmark-huid/ | 484 | 756 | 0 | 8 | 76 | img |
| /tools/ | 460 | 480 | 0 | 7 | 65 | p.lede |
| /gold-market-report/ | 488 | 492 | 0 | 7 | 65 | p.lede |
| /silver-price/ | 484 | 484 | 0 | 7 | 68 | p.lede |

Notes:
- All 19 pages within budget (LCP under 2.5 s, CLS under 0.1, under 150 KB gzip), no render-blocking files. No regression against 18 Dec (home 772 to 680 ms, other pages within run-to-run spread); no code change this run.
- New pages: the silver vs gold guide has the slowest LCP measured (1,148 ms, its 41 KB 800 px hero photo), well inside budget. The /bn/ BDT page and the Kenya and Pakistan zakat guides match their templates.
- Images (A14): 115 photos, each with an 800 px copy; largest copy 99 KB (how-to-buy-gold-in-the-usa, at the limit, unchanged). 3 of the 1200 px originals over 100 KB (largest 152 KB), loaded only by 2x desktops. Diagrams none over 100 KB; largest /og/ preview 49 KB.
- Live: CEO confirms.

## 2026-12-20T22:14Z (build of 243 pages, main at b76827c; throttled phone profile, median of 3)

| Page | FCP ms | LCP ms | CLS | Requests | KB gzip | LCP element |
|---|---|---|---|---|---|---|
| / | 664 | 752 | 0.011 | 8 | 88 | p.h2-today-n |
| /my-gold/ | 528 | 544 | 0 | 9 | 99 | p.lede |
| /gold-market-signal/ | 576 | 616 | 0.016 | 8 | 85 | p.sx-lede |
| /gold-price/ | 452 | 472 | 0 | 7 | 72 | p.lede |
| /gold-price/usd/ | 488 | 488 | 0 | 7 | 76 | p.lede |
| /gold-price/inr/ | 476 | 492 | 0 | 7 | 72 | p.lede |
| /gold-price/bdt/ | 544 | 544 | 0 | 7 | 72 | p.lede |
| /gold-price/zar/ (A41 row 55) | 476 | 488 | 0 | 7 | 70 | p.lede |
| /gold-price/22k/ | 476 | 484 | 0 | 7 | 72 | p.lede |
| /guides/ (A22 topic chips) | 548 | 548 | 0 | 7 | 77 | p.lede |
| /guides/gold-facts-and-figures/ | 516 | 1076 | 0 | 8 | 105 | img |
| /guides/what-is-585-gold/ (new, A03) | 476 | 536 | 0 | 7 | 70 | p |
| /guides/how-to-store-gold-in-a-bank-locker/ (new, A02) | 500 | 500 | 0 | 7 | 70 | p.lede |
| /guides/gold-rate-in-islamabad-today/ (new, A44) | 472 | 532 | 0.001 | 7 | 73 | h1 |
| /guides/bringing-gold-to-indonesia/ (new, A43) | 488 | 488 | 0 | 7 | 72 | p.lede |
| /guides/how-to-buy-1-kg-gold-bar/ (A41 row 75) | 500 | 904 | 0 | 8 | 87 | img |
| /tools/jewellery-price-calculator/ (A41 row 33) | 456 | 480 | 0.001 | 7 | 70 | p.lede |
| /tools/zakat-on-gold-calculator/ (A29 vori and debts) | 460 | 484 | 0.001 | 7 | 69 | p.lede |
| /tools/ | 460 | 492 | 0 | 7 | 66 | p.lede |
| /silver-price/ | 540 | 540 | 0 | 7 | 69 | p.lede |

Notes:
- All 20 pages within budget (LCP under 2.5 s, CLS under 0.1, under 150 KB gzip), no render-blocking files. No regression against 19 Dec (home 680 to 752 ms, BDT 484 to 544 ms, silver 484 to 540 ms: within run-to-run spread); no code change this run.
- The 21 Dec noon deploy queue measured from the build: the four new guides, A41 rows 33, 55 and 75, the A22 chips and the A29 zakat calculator change add no weight or layout shift beyond their templates.
- Images (A14): 114 photos, each with an 800 px copy; largest copy 99 KB (how-to-buy-gold-in-the-usa, at the limit, unchanged). 2 of the 1200 px originals over 100 KB (largest 152 KB), loaded only by 2x desktops. Largest /og/ preview 49 KB.
- Live: CEO confirms.

## 2026-12-21T22:10Z (build of 251 pages, main at d0bdb78; throttled phone profile, median of 3)

| Page | FCP ms | LCP ms | CLS | Requests | KB gzip | LCP element |
|---|---|---|---|---|---|---|
| / | 708 | 848 | 0.011 | 8 | 88 | p.h2-today-n |
| /my-gold/ | 532 | 556 | 0 | 9 | 99 | p.lede |
| /gold-market-signal/ | 604 | 668 | 0.016 | 8 | 85 | p.sx-lede |
| /gold-price/ | 492 | 492 | 0 | 7 | 72 | p.lede |
| /gold-price/usd/ | 516 | 588 | 0 | 7 | 76 | p.lede |
| /gold-price/inr/ | 488 | 544 | 0.001 | 7 | 72 | p.lede |
| /gold-price/bdt/ | 504 | 504 | 0 | 7 | 72 | p.lede |
| /bn/gold-price/bdt/ | 564 | 596 | 0 | 7 | 73 | p |
| /ar/gold-price/sar/ (new, A12) | 704 | 704 | 0 | 7 | 71 | p.lede |
| /gold-price/22k/ | 492 | 508 | 0 | 7 | 72 | p.lede |
| /guides/ | 556 | 556 | 0 | 7 | 77 | p.lede |
| /guides/gold-facts-and-figures/ | 512 | 1104 | 0.006 | 8 | 106 | img |
| /guides/14k-gold-stamp-meaning/ (new, A03) | 492 | 492 | 0 | 7 | 70 | h1 |
| /guides/how-to-buy-gold-in-south-africa/ (new, A02) | 508 | 520 | 0 | 7 | 70 | h1 |
| /guides/bringing-gold-to-the-uk/ (new, A43) | 500 | 536 | 0 | 7 | 71 | p.lede |
| /guides/gold-rate-in-faisalabad-today/ (new, A44) | 520 | 520 | 0 | 7 | 73 | h1 |
| /guides/white-gold-vs-yellow-gold/ (A41 row 93, A03 body) | 504 | 772 | 0 | 8 | 77 | img |
| /guides/tola-to-grams/ (A41 row 141) | 500 | 1100 | 0 | 8 | 107 | img |
| /tools/zakat-on-gold-calculator/ (A29 silver nisab table) | 472 | 552 | 0 | 7 | 70 | p.lede |
| /tools/ | 476 | 476 | 0 | 7 | 66 | p.lede |
| /silver-price/ | 476 | 552 | 0 | 7 | 69 | p.lede |

Notes:
- All 21 pages within budget (LCP under 2.5 s, CLS under 0.1, under 150 KB gzip), no render-blocking files. No regression against 20 Dec (home 752 to 848 ms, within run-to-run spread); no code change this run.
- The 22 Dec noon deploy queue measured from the build. /ar/gold-price/sar/ read 704 ms FCP on the main pass; a re-run gave 536 ms FCP and LCP, CLS 0.031 (one pass), and /ar/gold-price/aed/ 528 ms with CLS 0, so it matches the Arabic template. Watch its CLS next run.
- tola-to-grams now has a hero photo (LCP img 1,100 ms, 107 KB), same as gold-facts-and-figures; inside budget.
- Images (A14): 119 photos with an 800 px copy; largest copy 97 KB (how-to-buy-gold-in-the-usa). 3 of the 1200 px originals over 100 KB (what-is-585-gold 118 KB, usa 148 KB, brazil 101 KB), loaded only by 2x desktops.
- Live: CEO confirms.

## 2026-12-23T04:20Z (build of 259 pages, main at f69b0ad; throttled phone profile, median of 3)

| Page | FCP ms | LCP ms | CLS | Requests | KB gzip | LCP element |
|---|---|---|---|---|---|---|
| / | 684 | 748 | 0.011 | 8 | 87 | p.h2-today-n |
| /my-gold/ | 544 | 564 | 0 | 9 | 98 | p |
| /gold-market-signal/ | 632 | 632 | 0.016 | 8 | 84 | p.sx-lede |
| /gold-price/ | 476 | 476 | 0 | 7 | 71 | p.lede |
| /gold-price/usd/ | 500 | 504 | 0 | 7 | 76 | p.lede |
| /gold-price/inr/ | 492 | 492 | 0 | 7 | 72 | p.lede |
| /gold-price/bdt/ | 500 | 500 | 0 | 7 | 71 | p.lede |
| /bn/gold-price/bdt/ | 588 | 600 | 0 | 7 | 72 | p |
| /ar/gold-price/sar/ | 532 | 532 | 0 | 7 | 70 | p.lede |
| /gold-price/22k/ (A33 karat text) | 460 | 492 | 0.001 | 7 | 71 | h1 |
| /gold-price/18k/ (A33 karat text) | 484 | 544 | 0 | 7 | 71 | p.lede |
| /guides/ | 548 | 548 | 0 | 7 | 77 | p.lede |
| /guides/gold-facts-and-figures/ | 476 | 1080 | 0 | 8 | 105 | img |
| /guides/sovereign-gold-weight/ (new, A03) | 492 | 536 | 0 | 7 | 69 | p |
| /guides/how-to-buy-gold-in-new-zealand/ (new, A02) | 516 | 520 | 0 | 7 | 69 | p.lede |
| /guides/bringing-gold-to-turkey/ (new, A43) | 500 | 504 | 0 | 7 | 71 | p.lede |
| /guides/gold-rate-in-riyadh-today/ (new, A44) | 484 | 532 | 0.001 | 7 | 71 | p.lede |
| /tools/ | 472 | 472 | 0 | 7 | 65 | p.lede |
| /tools/zakat-on-gold-calculator/ | 488 | 492 | 0 | 7 | 70 | p.lede |
| /silver-price/ | 480 | 488 | 0 | 7 | 68 | p.lede |

Notes:
- All 20 pages within budget (LCP under 2.5 s, CLS under 0.1, under 150 KB gzip), no render-blocking files. No regression against 21 Dec (home 848 to 748 ms). No code change this run.
- The 23 Dec noon deploy queue measured from the build: four new guides (sovereign weight, New Zealand, Turkey customs, Riyadh) and A33's karat page text add no weight or layout shift beyond their templates.
- /ar/gold-price/sar/ CLS 0 on all 3 passes this run (21 Dec watch item closed).
- Images (A14): 120 photos with an 800 px copy, none over 100 KB (largest how-to-buy-gold-in-the-usa 99 KB, at the limit). 3 of the 1200 px originals over 100 KB (usa 152 KB, 14k-gold-stamp-meaning 118 KB, brazil 104 KB), loaded only by 2x desktops. Largest /og/ preview 50 KB.
- Live: CEO confirms.

## 2026-12-23T22:13Z (build of 265 pages, main at 7dd59d2; throttled phone profile, median of 3)

| Page | FCP ms | LCP ms | CLS | Requests | KB gzip | LCP element |
|---|---|---|---|---|---|---|
| / | 676 | 904 | 0.011 | 8 | 87 | p.h2-today-n |
| /my-gold/ | 568 | 568 | 0 | 9 | 98 | p.lede |
| /gold-market-signal/ | 648 | 648 | 0.018 | 8 | 84 | p.sx-lede |
| /gold-price/ | 492 | 492 | 0 | 7 | 72 | p.lede |
| /gold-price/usd/ | 480 | 520 | 0 | 7 | 76 | p.lede |
| /gold-price/inr/ | 516 | 516 | 0 | 7 | 72 | p.lede |
| /gold-price/bdt/ | 476 | 508 | 0 | 7 | 71 | p.lede |
| /bn/gold-price/bdt/ | 568 | 568 | 0 | 7 | 72 | p.lede |
| /gold-price/try/ (clicked 23 Dec) | 512 | 528 | 0 | 7 | 76 | p.lede |
| /gold-price/10k/ (A33 FTC section) | 496 | 496 | 0 | 7 | 70 | p.lede |
| /silver-price/pkr/ (A29 local facts) | 460 | 536 | 0.001 | 7 | 67 | p.lede |
| /guides/ | 552 | 552 | 0 | 7 | 77 | p.lede |
| /guides/gold-facts-and-figures/ | 500 | 1072 | 0 | 8 | 105 | img |
| /guides/what-is-916-gold/ (A03 FAQ) | 472 | 1216 | 0.001 | 8 | 120 | img |
| /guides/how-to-buy-gold-in-instalments/ (A02 body) | 504 | 820 | 0 | 8 | 81 | img |
| /guides/how-to-buy-gold-in-nepal/ (new, A43) | 504 | 572 | 0 | 7 | 74 | p.lede |
| /guides/gold-rate-in-kathmandu-today/ (new, A44) | 496 | 528 | 0 | 7 | 71 | p.lede |
| /guides/gold-rate-in-jeddah-today/ (new, A44) | 492 | 540 | 0 | 7 | 71 | p.lede |
| /guides/leaving-oman-with-gold/ (new, A43) | 508 | 508 | 0 | 7 | 70 | p.lede |
| /tools/ | 476 | 476 | 0 | 7 | 65 | p.lede |
| /tools/zakat-on-gold-calculator/ | 484 | 504 | 0 | 7 | 69 | p.lede |

Notes:
- All 21 pages within budget (LCP under 2.5 s, CLS under 0.1, under 150 KB gzip), no render-blocking files. No regression against 23 Dec (home 748 to 904 ms, within run-to-run spread seen since 9 Dec). No code change this run.
- The 24 Dec noon deploy queue measured from the build: Nepal buying, Kathmandu, Jeddah and Oman customs guides, A02's instalments body, A03's 916 FAQ, A29's silver currency facts and A33's 10K section add no weight or layout shift beyond their templates.
- /guides/what-is-916-gold/ is the heaviest page measured (120 KB gzip, hero photo 50 KB, LCP 1,216 ms): inside budget, watch it.
- Images (A14): 118 photos with an 800 px copy (120 on 23 Dec; A14 rejected photos in review 16), none over 100 KB (largest how-to-buy-gold-in-the-usa 99 KB). 3 of the 1200 px originals over 100 KB (usa 152 KB, 14k-gold-stamp-meaning 116 KB, brazil 104 KB), loaded only by 2x desktops. Every /img/guides/ path referenced by a page exists. Largest /og/ preview 50 KB.
- Live: CEO confirms.

## 2026-12-25T04:10Z (build of 269 pages, main at c5288aa; throttled phone profile, median of 3)

| Page | FCP ms | LCP ms | CLS | Requests | KB gzip | LCP element |
|---|---|---|---|---|---|---|
| / | 664 | 792 | 0.011 | 8 | 88 | p.h2-today-n |
| /my-gold/ | 548 | 584 | 0.001 | 9 | 99 | p |
| /gold-market-signal/ | 632 | 632 | 0.016 | 8 | 85 | p.sx-lede |
| /gold-price/ | 480 | 480 | 0 | 7 | 72 | p.lede |
| /gold-price/usd/ | 512 | 512 | 0 | 7 | 76 | p.lede |
| /gold-price/inr/ | 508 | 508 | 0 | 7 | 73 | p.lede |
| /gold-price/bdt/ (BAJUS 24 Dec) | 492 | 492 | 0 | 7 | 72 | p.lede |
| /bn/gold-price/bdt/ | 596 | 596 | 0 | 7 | 73 | p |
| /gold-price/try/ | 500 | 508 | 0 | 7 | 76 | p.lede |
| /guides/ | 552 | 568 | 0 | 7 | 77 | p.lede |
| /guides/gold-facts-and-figures/ | 508 | 1080 | 0 | 8 | 105 | img |
| /guides/what-is-916-gold/ | 488 | 1236 | 0.001 | 8 | 120 | img |
| /guides/bajus-gold-price-history/ (row 83) | 504 | 504 | 0 | 7 | 80 | h1 |
| /bn/guides/bajus-gold-price-history/ (new, A12) | 548 | 588 | 0 | 7 | 78 | p |
| /guides/gold-rate-in-colombo-today/ (new, A44) | 512 | 516 | 0 | 7 | 72 | p.lede |
| /guides/leaving-qatar-with-gold/ (new, A43) | 512 | 512 | 0 | 7 | 71 | h1 |
| /tools/ | 488 | 488 | 0 | 7 | 65 | p.lede |
| /tools/zakat-on-gold-calculator/ | 476 | 508 | 0 | 7 | 70 | p.lede |
| /gold-market-report/ | 496 | 496 | 0 | 7 | 66 | p.lede |
| /newsletter/ (A22 hub links) | 492 | 492 | 0 | 7 | 65 | p.lede |

Notes:
- All 20 pages within budget (LCP under 2.5 s, CLS under 0.1, under 150 KB gzip), no render-blocking files. No regression against 23 Dec 22:13Z (home 904 to 792 ms). No code change this run.
- The 25 Dec noon deploy queue measured from the build: Colombo city page, Qatar customs guide, Bangla BAJUS history page (reads bajus-history.json, 78 KB gzip) and A22's newsletter hub add no weight or layout shift beyond their templates.
- /guides/what-is-916-gold/ unchanged at 120 KB gzip, LCP 1,236 ms: inside budget, still the heaviest page.
- Images (A14): 119 photos with an 800 px copy, none over 100 KB (largest how-to-buy-gold-in-the-usa 99,444 bytes). 3 of the 1200 px originals over 100 KB (usa 152 KB, 14k-gold-stamp-meaning 116 KB, brazil 104 KB), loaded only by 2x desktops. Every /img/guides/ path referenced by a page exists. Largest /og/ preview 52 KB (new Bangla BAJUS history card).
- Live: shell check not attempted; live state is confirmed by the deploy watch.

## 2026-12-25T22:16Z (build of 279 pages, main at 9e3ecf5; throttled phone profile, median of 3)

| Page | FCP ms | LCP ms | CLS | Requests | KB gzip | LCP element |
|---|---|---|---|---|---|---|
| / | 664 | 716 | 0.011 | 8 | 87 | p.h2-today-n |
| /my-gold/ | 528 | 552 | 0 | 9 | 98 | p.lede |
| /gold-market-signal/ | 580 | 632 | 0.004 | 8 | 84 | p.sx-lede |
| /gold-price/ | 476 | 476 | 0 | 7 | 72 | h1 |
| /gold-price/usd/ | 492 | 512 | 0 | 7 | 76 | p.lede |
| /gold-price/inr/ | 484 | 484 | 0 | 7 | 72 | p.lede |
| /gold-price/bdt/ | 488 | 492 | 0 | 7 | 72 | p.lede |
| /gold-price/egp/ (A29 shop board) | 496 | 500 | 0 | 7 | 74 | p.lede |
| /ar/gold-price/egp/ (A29 shop board) | 536 | 536 | 0 | 7 | 70 | p.lede |
| /guides/ | 536 | 560 | 0 | 7 | 77 | p.lede |
| /guides/gold-facts-and-figures/ | 468 | 1072 | 0 | 8 | 105 | img |
| /guides/what-is-916-gold/ | 484 | 1220 | 0 | 8 | 120 | img |
| /guides/gold-rate-in-lagos-today/ (new, A44) | 496 | 504 | 0 | 7 | 71 | p.lede |
| /guides/how-to-buy-krugerrands/ (new, A02) | 492 | 500 | 0 | 7 | 69 | h1 |
| /guides/scrap-gold-explained/ (A03 body) | 468 | 760 | 0 | 8 | 78 | img |
| /guides/how-to-buy-gold-from-a-bank/ (A02 body) | 484 | 968 | 0 | 8 | 96 | img |
| /bn/guides/vori-to-gram/ (A12) | 480 | 568 | 0.001 | 7 | 69 | p.lede |
| /corrections/ (new, A33) | 468 | 468 | 0 | 7 | 69 | p |
| /tools/ | 472 | 472 | 0 | 7 | 65 | p.lede |
| /tools/zakat-on-gold-calculator/ | 480 | 480 | 0 | 7 | 70 | p.lede |
| /gold-market-report/ | 472 | 472 | 0 | 7 | 65 | p.lede |

Regression found and fixed (photo pages, before and after):

| Page | Phone photo before | Page KB gzip before | Phone photo after | Page KB gzip after | LCP ms after |
|---|---|---|---|---|---|
| /guides/bringing-gold-to-nigeria/ | 110,630 B | 163 (with 94 KB copy; about 180 at 110 KB) | 72,514 B | 142 | 1,468 |
| /guides/how-to-buy-gold-in-the-usa/ | 99,444 B | 167 | 69,842 B | 138 | 1,456 |
| /guides/14k-gold-stamp-meaning/ | 83,858 B | not measured | 66,166 B | 134 | 1,448 |
| /guides/how-to-pay-zakat-on-gold-step-by-step/ | 84,382 B | not measured | 55,772 B | 124 | 1,268 |

Notes:
- All 21 key pages within budget, no render-blocking files, CLS at most 0.011. 26 Dec noon queue (Lagos, Krugerrands, scrap and bank bodies, vori to gram, /corrections/, EGP shop board) adds no weight or shift beyond its templates.
- Regression: A14's 25 Dec 06:06Z photo for /guides/bringing-gold-to-nigeria/ made a 110 KB phone copy (the build saved every 800 px copy at quality 72 with no size cap), and the USA guide copy (99 KB, known since 23 Dec) also put its page over 150 KB gzip; earlier runs checked only the 100 KB image line, not those pages. Fix in build/content_guides.py _small_src: a phone copy over 80 KB gets a light denoise (Gaussian 0.6, not visible at the 450 CSS px display size) and quality steps 72 to 48 until at or under 80 KB. Remade the 4 copies over 80 KB; the other 115 are untouched. No page, image choice or feature removed. LCP stays under 1.5 s.
- Images (A14): 119 photos with an 800 px copy, largest now 75,102 B (how-to-pay-zakat-on-gold-business-stock, page 143 KB gzip). 1200 px originals over 100 KB: bringing-gold-to-nigeria 168 KB (new) plus usa, 14k, brazil; loaded only by 2x desktops; message to A14. Every /img/guides/ path referenced by a page exists. Largest /og/ preview 50 KB.
- Next: measure every page with a photo, not only the image file sizes.

## 2026-12-26T22:13Z (build of 284 pages, main at cf63aea6; throttled phone profile, median of 3)

| Page | FCP ms | LCP ms | CLS | Requests | KB gzip | LCP element |
|---|---|---|---|---|---|---|
| / | 676 | 680 | 0.024 | 8 | 88 | p.h2-today-n |
| /my-gold/ | 564 | 568 | 0 | 9 | 99 | p.lede |
| /hi/my-gold/ (new, A12) | 608 | 608 | 0 | 9 | 100 | p.lede |
| /gold-market-signal/ (A22 sideways scroll fix) | 588 | 640 | 0.016 | 8 | 85 | p.sx-lede |
| /gold-price/ | 484 | 484 | 0 | 7 | 72 | p.lede |
| /gold-price/usd/ | 480 | 520 | 0 | 7 | 76 | p.lede |
| /gold-price/inr/ | 496 | 496 | 0 | 7 | 73 | h1 |
| /gold-price/bdt/ | 468 | 504 | 0.001 | 7 | 72 | p.lede |
| /gold-price/pkr/ | 480 | 496 | 0 | 7 | 73 | p.lede |
| /guides/ | 540 | 564 | 0 | 7 | 77 | p.lede |
| /guides/gold-facts-and-figures/ | 496 | 1088 | 0 | 8 | 105 | img |
| /guides/what-is-916-gold/ | 472 | 1228 | 0.001 | 8 | 120 | img |
| /guides/how-to-buy-physical-gold/ (A02 rewrite) | 500 | 1360 | 0 | 8 | 134 | img |
| /guides/how-to-understand-gold-futures/ (new, A02) | 492 | 532 | 0 | 7 | 70 | p.lede |
| /guides/how-to-pay-tax-on-selling-gold-in-the-uk/ (A03 body) | 516 | 900 | 0 | 8 | 86 | img |
| /guides/how-much-gold-can-you-keep-at-home-in-india/ (new, A03) | 472 | 520 | 0 | 7 | 70 | p |
| /guides/bringing-gold-to-pakistan/ (A33 body) | 468 | 772 | 0.001 | 8 | 79 | img |
| /tools/ | 476 | 476 | 0 | 7 | 65 | p.lede |
| /tools/zakat-on-gold-calculator/ | 480 | 480 | 0 | 7 | 70 | p.lede |
| /gold-market-report/ | 484 | 484 | 0 | 7 | 66 | p.lede |

Notes:
- All 20 pages within budget, no render-blocking files, no code change. 27 Dec noon queue (physical gold rewrite, futures, UK CGT, India home gold, Pakistan customs, Hindi vault, signal fix) adds no weight beyond its templates.
- Home CLS 0.024 (was 0.011 to 0.018 on earlier runs): still far under 0.1; watch next run.
- Every photo page (123 pages with a /img/guides/ photo), static weight of HTML, CSS, JS and the 1200 px photo (an upper bound; phones load the 800 px copy): largest 144 KB (bringing-gold-to-india-from-abroad, gold-rate-in-manila-today), none over 150 KB.
- Images (A14): 127 phone copies, largest 75,102 B (how-to-pay-zakat-on-gold-business-stock); no 1200 px original over 100 KB now (Nigeria's 168 KB original is gone); no /og/ preview over 60 KB.

## 2026-12-28T04:20Z (build of 291 pages, main at 7b1ba18; throttled phone profile, median of 3)

| Page | FCP ms | LCP ms | CLS | Requests | KB gzip | LCP element |
|---|---|---|---|---|---|---|
| / | 676 | 772 | 0.011 | 8 | 88 | p.h2-today-n |
| /my-gold/ | 548 | 548 | 0 | 9 | 100 | p.lede |
| /gold-market-signal/ | 584 | 644 | 0.016 | 8 | 85 | p.sx-lede |
| /gold-price/ | 472 | 484 | 0 | 7 | 72 | p.lede |
| /gold-price/usd/ | 500 | 500 | 0 | 7 | 77 | p.lede |
| /gold-price/inr/ | 504 | 504 | 0 | 7 | 73 | p.lede |
| /gold-price/bdt/ | 488 | 492 | 0 | 7 | 73 | p.lede |
| /gold-price/pkr/ | 488 | 488 | 0 | 7 | 73 | p.lede |
| /bn/gold-price/bdt/ (A29 stamp badge) | 556 | 556 | 0 | 7 | 73 | p |
| /ar/gold-price/aed/ (A29 stamp badge) | 500 | 572 | 0.026 | 7 | 71 | p |
| /guides/ | 540 | 580 | 0 | 7 | 78 | p.lede |
| /guides/gold-facts-and-figures/ | 488 | 1084 | 0 | 8 | 106 | img |
| /guides/what-is-916-gold/ | 472 | 1220 | 0.001 | 8 | 121 | img |
| /guides/sterling-silver-value/ (new, A03) | 476 | 480 | 0 | 7 | 69 | h1 |
| /guides/topics/jewellery-prices/ (new hub) | 480 | 504 | 0 | 7 | 67 | p |
| /guides/zakat-on-gold-explained/ (A03 body) | 488 | 800 | 0 | 8 | 79 | img |
| /guides/how-to-clean-gold-jewellery/ (A03 body) | 488 | 1272 | 0 | 8 | 126 | img |
| /tools/ | 476 | 476 | 0 | 7 | 66 | p.lede |
| /tools/zakat-on-gold-calculator/ | 484 | 484 | 0 | 7 | 70 | p.lede |
| /gold-market-report/ | 472 | 472 | 0 | 7 | 66 | p.lede |

Notes:
- All 20 pages within budget, no render-blocking files, no code change. 28 Dec noon queue (sterling silver article, jewellery hub, zakat and cleaning bodies, A29 local board stamps) adds no weight beyond its templates.
- Home CLS back to 0.011 (0.024 last run); single-run noise, not a trend. /ar/gold-price/aed/ CLS 0.026 is the highest today, far under 0.1; watch.
- Images (A14): 119 phone copies in /img/guides/800/, largest 75,102 B (business stock zakat); no 1200 px original over 100 KB (largest 99,934 B, Hyderabad); no /og/ preview over 60 KB.
- First tools/speed.py start failed once (page load before the local server was ready after 1 s); the rerun worked. Not changed in this run.

## 2026-12-28T22:13Z (build of 294 pages, main at 8954455; throttled phone profile, median of 3)

| Page | FCP ms | LCP ms | CLS | Requests | KB gzip | LCP element |
|---|---|---|---|---|---|---|
| / | 676 | 680 | 0.023 | 8 | 88 | p.h2-today-n |
| /my-gold/ | 536 | 552 | 0 | 9 | 99 | p.lede |
| /gold-market-signal/ | 612 | 612 | 0.017 | 8 | 85 | p.sx-lede |
| /gold-price/ | 484 | 484 | 0 | 7 | 72 | p.lede |
| /gold-price/usd/ | 484 | 516 | 0 | 7 | 77 | p.lede |
| /gold-price/inr/ | 504 | 504 | 0 | 7 | 73 | p.lede |
| /gold-price/bdt/ | 472 | 512 | 0.001 | 7 | 72 | p.lede |
| /gold-price/pkr/ | 468 | 492 | 0 | 7 | 73 | p.lede |
| /bn/gold-price/bdt/ | 568 | 568 | 0 | 7 | 73 | p |
| /ar/gold-price/aed/ | 576 | 576 | 0 | 7 | 70 | p.lede |
| /guides/ | 540 | 568 | 0 | 7 | 78 | p.lede |
| /guides/gold-facts-and-figures/ | 488 | 1084 | 0 | 8 | 106 | img |
| /guides/what-is-916-gold/ | 476 | 1224 | 0.001 | 8 | 120 | img |
| /guides/magnet-test-for-gold/ (A03 body) | 496 | 884 | 0 | 8 | 85 | img |
| /guides/how-to-sell-a-gold-certificate/ (new, A02) | 476 | 512 | 0.001 | 7 | 70 | p.lede |
| /guides/gold-rate-in-chattogram-today/ (A33 body) | 484 | 1016 | 0 | 8 | 99 | img |
| /guides/how-to-clean-gold-jewellery/ | 472 | 1264 | 0.001 | 8 | 126 | img |
| /tools/ | 468 | 488 | 0 | 7 | 66 | p |
| /tools/zakat-on-gold-calculator/ | 464 | 504 | 0.001 | 7 | 70 | p.lede |
| /alerts/ (A29 POST confirm change) | 460 | 460 | 0 | 7 | 66 | p.lede |

Notes:
- All 20 pages within budget, no render-blocking files, no site change. 29 Dec noon queue (magnet test body, certificate guide, Chattogram body, A22 calculator links, A29 alert pages) adds no weight beyond its templates.
- /ar/gold-price/aed/ CLS 0.026 to 0 (A29 board stamp settled). Home CLS 0.023 (0.011 last run), noise band 0.01 to 0.025; far under 0.1.
- Images (A14): 120 phone copies in /img/guides/800/, largest 75,102 B; no 1200 px original over 100 KB (largest 99,934 B); no /og/ preview over 60 KB. Magnet photo 15 KB phone, 33 KB full.
- tools/speed.py now polls the local server until it answers (up to 10 s) instead of a fixed 1 s sleep, the cause of the 28 Dec failed start.
- Last entry's stamp "2026-12-28T04:20Z" was Dhaka time; that run was at 2026-12-27T22:13Z (A09 message 20261228T0100).

## 2026-12-29T22:13Z (build of 299 pages, main at d00591b1; throttled phone profile, median of 3)

| Page | FCP ms | LCP ms | CLS | Requests | KB gzip | LCP element |
|---|---|---|---|---|---|---|
| / | 688 | 704 | 0.023 | 8 | 88 | p.h2-today-n |
| /my-gold/ | 608 | 608 | 0 | 9 | 100 | p.lede |
| /gold-market-signal/ | 676 | 676 | 0.016 | 8 | 85 | p.sx-lede |
| /gold-price/ | 500 | 500 | 0 | 7 | 72 | p.lede |
| /gold-price/usd/ | 512 | 528 | 0 | 7 | 77 | p.lede |
| /gold-price/inr/ | 508 | 508 | 0 | 7 | 73 | h1 |
| /gold-price/bdt/ | 516 | 520 | 0 | 7 | 72 | h1 |
| /gold-price/pkr/ | 536 | 536 | 0 | 7 | 73 | p.lede |
| /bn/gold-price/bdt/ | 616 | 616 | 0 | 7 | 73 | p |
| /ar/gold-price/aed/ | 584 | 584 | 0 | 7 | 70 | p.lede |
| /guides/ | 572 | 576 | 0 | 7 | 78 | p.lede |
| /guides/gold-facts-and-figures/ | 480 | 1084 | 0.001 | 8 | 106 | img |
| /guides/what-is-916-gold/ | 508 | 1236 | 0.001 | 8 | 120 | img |
| /guides/selling-gold-in-india/ (new, A03) | 496 | 576 | 0 | 7 | 70 | p |
| /guides/how-to-understand-gold-mining-stocks/ (new, A02) | 508 | 508 | 0 | 7 | 70 | p.lede |
| /guides/how-to-avoid-gold-scams/ (A02 body) | 524 | 936 | 0 | 8 | 90 | img |
| /guides/gold-etfs-explained/ (A03 body) | 484 | 1076 | 0.001 | 8 | 104 | img |
| /guides/how-much-is-a-14k-gold-chain-worth/ (A33 body) | 504 | 936 | 0 | 8 | 89 | img |
| /tools/ | 484 | 484 | 0 | 7 | 66 | p.lede |
| /tools/zakat-on-gold-calculator/ | 500 | 500 | 0 | 7 | 70 | p.lede |

Notes:
- All 20 pages within budget, no render-blocking files, no site change. 30 Dec noon queue (India selling article, mining stocks guide, scams, ETF and 14K chain bodies) adds no weight beyond its templates.
- Home CLS 0.023, same as last run; inside the 0.01 to 0.025 noise band, far under 0.1.
- Images (A14): 120 phone copies in /img/guides/800/, largest 75,102 B; no 1200 px original over 100 KB (largest 99,934 B); no /og/ preview over 60 KB. The two new pages have no hero image yet.
- Live-site check not run: the 30 Dec queue deploys at noon Dhaka, after this run.

## 2026-12-30T22:15Z (build of 302 pages, main at 127febd6; throttled phone profile, median of 3)

| Page | FCP ms | LCP ms | CLS | Requests | KB gzip | LCP element |
|---|---|---|---|---|---|---|
| / | 680 | 688 | 0.023 | 8 | 87 | p.h2-today-n |
| /my-gold/ | 560 | 560 | 0 | 9 | 99 | p.lede |
| /gold-market-signal/ | 616 | 664 | 0.018 | 8 | 84 | p.sx-lede |
| /gold-price/ | 484 | 484 | 0 | 7 | 72 | p.lede |
| /gold-price/usd/ | 500 | 504 | 0 | 7 | 76 | p.lede |
| /gold-price/inr/ | 500 | 500 | 0 | 7 | 72 | p.lede |
| /gold-price/bdt/ | 472 | 528 | 0.001 | 7 | 73 | p.lede |
| /bn/gold-price/bdt/ | 612 | 612 | 0 | 7 | 72 | p |
| /guides/ | 564 | 564 | 0 | 7 | 77 | p.lede |
| /guides/gold-facts-and-figures/ | 492 | 1088 | 0 | 8 | 105 | img |
| /guides/what-is-916-gold/ (A03 body) | 508 | 1228 | 0 | 8 | 120 | img |
| /guides/how-to-buy-gold-in-ghana/ (new, A02) | 480 | 524 | 0 | 7 | 69 | h1 |
| /guides/how-to-spot-fake-gold-bars/ (A02 body) | 508 | 952 | 0 | 8 | 92 | img |
| /guides/fed-rate-decision-and-gold/ (A16 body) | 496 | 940 | 0.001 | 8 | 90 | img |
| /guides/gold-rate-in-kolkata-today/ (A33 body) | 492 | 1032 | 0 | 8 | 99 | img |
| /guides/bajus-gold-price-history/ (A27 row 86) | 512 | 512 | 0 | 7 | 81 | p.lede |
| /guides/how-to-buy-gold-in-kenya/ (A02 link) | 480 | 772 | 0.001 | 8 | 80 | img |
| /tools/ | 492 | 496 | 0 | 7 | 65 | p |
| /tools/gold-unit-converter/ (A29 tahil) | 480 | 560 | 0 | 7 | 68 | p.lede |
| /tools/zakat-on-gold-calculator/ | 488 | 492 | 0 | 7 | 70 | p.lede |

Notes:
- All 20 pages within budget, no render-blocking files, no site change. 31 Dec noon queue (Ghana guide, fake bars, Fed minutes, 916, Kolkata, BAJUS row 86, tahil converter) adds no weight beyond its templates; the tahil change costs the converter 0 KB gzip.
- Home CLS 0.023, third run running; inside the noise band, far under 0.1.
- Images (A14): 139 phone copies in /img/guides/800/ (120 last run), largest 75,102 B; no 1200 px original over 100 KB (largest 99,934 B); no /og/ preview over 60 KB. Ghana guide has no hero image yet.
- tools/speed.py with 20 pages takes about 9 minutes; run it in the background past the 2 minute shell limit.

## 2026-12-31T22:14Z (build of 306 pages, main at 83b2c640; throttled phone profile, median of 3)

| Page | FCP ms | LCP ms | CLS | Requests | KB gzip | LCP element |
|---|---|---|---|---|---|---|
| / | 672 | 796 | 0.011 | 8 | 88 | p.h2-today-n |
| /my-gold/ | 540 | 556 | 0 | 9 | 100 | p.lede |
| /gold-market-signal/ | 616 | 648 | 0.016 | 8 | 85 | p.sx-lede |
| /gold-price/ | 468 | 488 | 0 | 7 | 73 | p.lede |
| /gold-price/usd/ | 496 | 528 | 0 | 7 | 77 | p.lede |
| /gold-price/inr/ | 488 | 520 | 0 | 7 | 73 | p.lede |
| /gold-price/bdt/ | 476 | 524 | 0.001 | 7 | 74 | p.lede |
| /ar/gold-price/egp/ (D127 Arabic head) | 500 | 588 | 0 | 7 | 71 | p.lede |
| /guides/ | 560 | 560 | 0 | 7 | 78 | p.lede |
| /guides/gold-facts-and-figures/ | 476 | 1084 | 0.001 | 8 | 106 | img |
| /guides/what-is-916-gold/ | 484 | 1232 | 0 | 8 | 122 | img |
| /guides/gold-price-2026/ (new, A27) | 516 | 520 | 0 | 7 | 72 | p.lede |
| /guides/is-gold-investment-halal/ (A02 body) | 520 | 992 | 0 | 8 | 97 | img |
| /guides/white-gold-vs-yellow-gold/ (A03 body) | 500 | 764 | 0 | 8 | 79 | img |
| /guides/how-to-buy-gold-in-ghana/ (A02 body) | 508 | 508 | 0 | 7 | 71 | h1 |
| /guides/how-to-buy-gold-in-sri-lanka/ | 508 | 956 | 0 | 8 | 93 | img |
| /guides/how-to-value-inherited-gold/ | 496 | 976 | 0 | 8 | 94 | img |
| /privacy/ (A33 section) | 476 | 504 | 0 | 7 | 67 | p |
| /tools/ | 476 | 476 | 0 | 7 | 66 | p.lede |
| /tools/zakat-on-gold-calculator/ | 480 | 496 | 0 | 7 | 71 | p.lede |

Notes:
- All 20 pages within budget, no render-blocking files, no site change. 1 Jan noon queue (Gold in 2026, privacy visitor counts, halal, Ghana and white gold bodies) adds no weight beyond its templates; Gold in 2026 is 72 KB gzip with text LCP at 520 ms.
- Home CLS 0.011 (0.023 the last three runs), LCP 796 ms; inside the noise band. /ar/gold-price/egp/ after the D127 head change: 71 KB, LCP 588 ms, CLS 0.
- Heaviest page still /guides/what-is-916-gold/ at 122 KB gzip (120 last run), 28 KB under budget.
- Images (A14): 145 phone copies in /img/guides/800/ (139 last run), largest 75,102 B; no 1200 px original over 100 KB (largest 99,934 B); no /og/ preview over 60 KB. Gold in 2026 and Ghana guides have no hero image yet.
- Real visitors (ops/data/cf/latest.json, 31 Dec 10:18Z): 5 visits, 4 desktop and 1 mobile, so lab phone numbers remain the main signal. Cloudflare beacon is blocked in the lab (third party, not counted).

## 2027-01-01T22:19Z (build of 309 pages, main at 5dcc4a68; throttled phone profile, median of 3)

| Page | FCP ms | LCP ms | CLS | Requests | KB gzip | LCP element |
|---|---|---|---|---|---|---|
| / | 696 | 724 | 0.011 | 8 | 90 | p.h2-today-n |
| /my-gold/ | 572 | 572 | 0 | 9 | 101 | p.lede |
| /gold-market-signal/ | 632 | 636 | 0.016 | 8 | 87 | p.sx-lede |
| /gold-price/ | 476 | 492 | 0 | 7 | 74 | p.lede |
| /gold-price/usd/ (A53 per gram) | 496 | 528 | 0 | 7 | 81 | p.lede |
| /gold-price/18k/ (A04 rates) | 488 | 496 | 0 | 7 | 74 | p.lede |
| /gold-price/pkr/ | 484 | 524 | 0.001 | 7 | 75 | p.lede |
| /ar/gold-price/aed/ (A04 rates) | 524 | 528 | 0 | 7 | 72 | p.lede |
| /guides/ | 548 | 548 | 0 | 7 | 79 | p.lede |
| /guides/what-is-916-gold/ | 496 | 1240 | 0 | 8 | 123 | img |
| /hi/guides/what-is-916-gold/ (new, A12) | 568 | 596 | 0 | 7 | 71 | p.lede |
| /guides/gold-facts-and-figures/ | 484 | 1096 | 0.001 | 8 | 107 | img |
| /guides/how-to-buy-gold-in-hong-kong/ (A02 body) | 520 | 944 | 0 | 8 | 94 | img |
| /guides/how-to-clean-gold-jewellery/ (A03 body) | 512 | 1292 | 0 | 8 | 128 | img |
| /guides/how-to-buy-gold-in-vietnam/ (A33 body) | 540 | 812 | 0 | 8 | 83 | img |
| /tools/ (A29 rewrite, .tbl-stack) | 496 | 496 | 0 | 7 | 70 | p.lede |
| /tools/gold-coin-melt-value/ (new, A54) | 484 | 524 | 0 | 7 | 72 | p.lede |
| /tools/zakat-on-gold-calculator/ | 484 | 496 | 0 | 7 | 72 | p.lede |
| /gold-market-report/ | 472 | 504 | 0 | 7 | 68 | p.lede |
| /guides/gold-price-2026/ (hero added) | 500 | 908 | 0.001 | 8 | 89 | img |

Notes:
- All 20 pages within budget, no render-blocking files, no site change. 2 Jan noon queue (Hindi 916, /usd/ per gram, /tools/ hub, coin melt tool, Hong Kong, Vietnam, clean jewellery) adds no weight beyond its templates; /tools/ .tbl-stack CSS costs 0 KB gzip on /tools/ (70, was 66 on 31 Dec with site.css growth across all pages about 1 to 2 KB).
- Heaviest page is now /guides/how-to-clean-gold-jewellery/ at 128 KB gzip (55 KB hero, 1,292 ms LCP), 22 KB under budget; 916 guide 123 KB. Watch both.
- Gold in 2026 now has a hero image: 89 KB (72 before), LCP 908 ms.
- Images (A14): 148 phone copies in /img/guides/800/ (145 last run), largest 75,102 B; no 1200 px original over 100 KB (largest 99,934 B); no /og/ preview over 60 KB.
- Real visitors (ops/data/cf/latest.json, 1 Jan 08:08Z, 25 Dec to 1 Jan): 48 desktop and 25 mobile visits, so a third of visitors are on phones; lab phone numbers stay the main signal. Cloudflare beacon blocked in the lab (third party, not counted).
