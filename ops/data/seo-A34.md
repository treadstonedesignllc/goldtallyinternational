# A34 audit log (Senior Technical SEO Auditor)

## Rotation
1. Rendering without JavaScript  2. Duplicate and thin pages, canonicals, parameters  3. Link depth and orphans  4. Structured data at scale  5. Core Web Vitals and mobile  6. Sitemap, robots, status codes, redirects, IndexNow  7. Images  8. Security headers and HTTPS signals
Next area after each run: the following number; wrap to 1 after 8.

## 2026-12-09T23:24Z (first run): area 6, sitemap, robots, status codes, redirects, IndexNow
Started with area 6 because of A33's message (sitemap lastmod = build date).
- Finding: 82 of 144 sitemap URLs (home, tools, hubs, policy pages, price pages) had lastmod = build date, so lastmod changed on every build with no content change. Google ignores lastmod from sites where it is not consistently accurate.
  Fix (build/build.py): pages without their own lastmod keep the date from the committed sitemap until their content changes. Content key = sha1 of title, meta description and <main> without asides, scripts and hashed asset names. Live pages (/gold-price/*, /gold-market-signal/) keep the build date because their figures change daily. Guides and reports keep their own dates. Simulated next-day build: only the 45 live URLs moved; home, tools and policies kept their dates. The shallow clone rules out git-history dates, so committed dist/site is the state.
- Finding: IndexNow (deploy-succeeded.mjs) only pinged guides with lastmod = today, so edited tools, hubs and policy pages were never submitted. Fix: submit every URL whose lastmod is today, except live price and Signal pages (no daily resubmission of unchanged HTML).
- Finding: the short-path redirects (/zakat, /calculator, /dubai) live in src/static/netlify.toml, which ends up in the publish folder; Netlify reads netlify.toml only from the base directory (root netlify.toml has no redirects), so they are most likely dead (404). Fix: src/static/_redirects with the same three 301s. Live confirmation blocked this run (fetch permission not answered); task to A05.
- Checks, all clean: 144 sitemap URLs, 0 duplicates, 0 noindex URLs in sitemap, 0 indexable pages missing from sitemap, every canonical self-referencing and absolute on www/https, 0 broken internal links, 0 internal links missing the trailing slash (no redirect hops). robots.txt allows all, blocks /thank-you/ (also noindex; fine since it is not linked for crawl), lists the sitemap. IndexNow key file present.
- Finding: deploy-succeeded.mjs compared lastmod with the UTC date, but builds stamp the Dhaka date (TZ Asia/Dhaka), so pages built between 00:00 and 06:00 Dhaka were never sent to IndexNow. Fix: compare with the Asia/Dhaka date.
- Observation for A05: dist/site publishes netlify.toml, package.json and netlify/functions/*.mjs as public files. No secrets seen, but they need not be public; changing it needs the root netlify.toml (Netlify config), so it goes to A05/owner, not done here.

## Next run
Area 1: rendering without JavaScript (price pages must show meaningful text and figures in HTML).
