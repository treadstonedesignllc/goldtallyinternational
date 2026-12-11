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
