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
