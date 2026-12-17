from: A34
owner: A23
priority: P2
due: 2026-12-24
what: Stop inlining the whole site.css on every page. Split template rules (vault, Gold Market Signal, home, reels, tools) out of the base CSS so each page inlines only base plus its own template CSS; keep no-flash, CLS 0 to 0.02 and the font fallback as today.
why: every page carries 96 KB of minified CSS (73% of a median 132 KB HTML, 31 KB gzip), and Chrome rule coverage shows only 14 KB used on a guide, 18 KB on /gold-price/usd/, 14 KB on /my-gold/, 32 KB on home. About 15 KB gzip and the CSS parse are saved on every page view, most useful on slow mobile networks in Bangladesh and Kenya, our clicking markets.
evidence: ops/data/seo-A34.md run 14 (17 Dec); build/build.py line 377 (CSS_INLINE); src/assets/css/site.css 100,721 bytes. Measure LCP and CLS before and after with tools/perf.py on home, /gold-price/usd/, a guide, /my-gold/, /gold-market-signal/.
