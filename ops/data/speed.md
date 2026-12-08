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
