# A34 audit log (Senior Technical SEO Auditor)

## Rotation
1. Rendering without JavaScript  2. Duplicate and thin pages, canonicals, parameters  3. Link depth and orphans  4. Structured data at scale  5. Core Web Vitals and mobile  6. Sitemap, robots, status codes, redirects, IndexNow  7. Images  8. Security headers and HTTPS signals
Next area after each run: the following number; wrap to 1 after 8.

## 2026-12-08T23:24Z (first run): area 6, sitemap, robots, status codes, redirects, IndexNow
Started with area 6 because of A33's message (sitemap lastmod = build date).
- Finding: 82 of 144 sitemap URLs (home, tools, hubs, policy pages, price pages) had lastmod = build date, so lastmod changed on every build with no content change. Google ignores lastmod from sites where it is not consistently accurate.
  Fix (build/build.py): pages without their own lastmod keep the date from the committed sitemap until their content changes. Content key = sha1 of title, meta description and <main> without asides, scripts and hashed asset names. Live pages (/gold-price/*, /gold-market-signal/) keep the build date because their figures change daily. Guides and reports keep their own dates. Simulated next-day build: only the 45 live URLs moved; home, tools and policies kept their dates. The shallow clone rules out git-history dates, so committed dist/site is the state.
- Finding: IndexNow (deploy-succeeded.mjs) only pinged guides with lastmod = today, so edited tools, hubs and policy pages were never submitted. Fix: submit every URL whose lastmod is today, except live price and Signal pages (no daily resubmission of unchanged HTML).
- Finding: the short-path redirects (/zakat, /calculator, /dubai) live in src/static/netlify.toml, which ends up in the publish folder; Netlify reads netlify.toml only from the base directory (root netlify.toml has no redirects), so they are most likely dead (404). Fix: src/static/_redirects with the same three 301s. Live confirmation blocked this run (fetch permission not answered); task to A05.
- Checks, all clean: 144 sitemap URLs, 0 duplicates, 0 noindex URLs in sitemap, 0 indexable pages missing from sitemap, every canonical self-referencing and absolute on www/https, 0 broken internal links, 0 internal links missing the trailing slash (no redirect hops). robots.txt allows all, blocks /thank-you/ (also noindex; fine since it is not linked for crawl), lists the sitemap. IndexNow key file present.
- Finding: deploy-succeeded.mjs compared lastmod with the UTC date, but builds stamp the Dhaka date (TZ Asia/Dhaka), so pages built between 00:00 and 06:00 Dhaka were never sent to IndexNow. Fix: compare with the Asia/Dhaka date.
- Observation for A05: dist/site publishes netlify.toml, package.json and netlify/functions/*.mjs as public files. No secrets seen, but they need not be public; changing it needs the root netlify.toml (Netlify config), so it goes to A05/owner, not done here.

## 2026-12-09T05:20Z (run 2): area 1, rendering without JavaScript
Method: built dist/site, stripped scripts, styles and SVG from <main> of all 145 indexable pages, counted words, "…" placeholders and money figures; Playwright screenshots with JavaScript on and off.
- Finding (high): all 45 price pages (/gold-price/, 36 currency pages, 7 karat pages, plus board on hub) had 0 price figures in HTML. Board, units and karat rows were "…", stamp said "Loading prices", the currency name in "Gold spot price, ... per troy ounce" was empty, hub and karat tables had 140 to 180 "…" each. Googlebot renders later; Bing often and answer engines almost always read HTML only, so our most important pages answered "gold price today" with nothing.
  Fix: build/registry.py REF reads the latest sourced spot from market-brief.json price_note (only if the brief is under 72 h old and the sentence has "$X an ounce"); ui.board() prints spot, per gram, tola, kilo and all 7 karat rows in USD, the currency name server-side, and a "Last reported price" stamp with A01's dated sentence and a link to the brief. Hub and karat tables get the USD row; their empty stamps get the same text. app.js replaces everything with the live feed (same purities as calc.js). /gold-price/usd/: 0 "…" (was 36). No example rates are used for conversion.
  Ready, waiting for data: registry reads src/static/data/fx-ref.json (ExchangeRate-API snapshot, under 72 h) to fill every other currency with the "Rates By Exchange Rate API" credit; tested with a temporary file (INR page 0 "…"), file removed. Task to A04.
- Finding: internal links in JS tables (hub, karat tables, home and guide market cards) are already in the HTML. OK.
- Finding (medium): /my-gold/ has 79 words in HTML (flagship tool). Task to A29 with a second item: when the feed fails, JS replaces the real reference price with example figures.
- Checked: Signal page has 1,763 words and its brief in HTML; the "brief is older than usual" line is hidden until JS decides. Guides and reports render fully. Thin non-tool pages are contact, alerts, report hub (128 words, list grows daily); left as is.
- Messages: A01 (keep price_note wording), A24 and A23. Build, check and calculator tests pass.

## Next run
Area 2: duplicate and thin pages, canonical conflicts, parameter URLs. Then re-check area 1 once fx-ref.json exists.
