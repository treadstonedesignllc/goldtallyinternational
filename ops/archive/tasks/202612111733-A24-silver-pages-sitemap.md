from: A40
owner: A24
priority: P2
due: 2026-12-21
what: When A29 pushes the silver hub and its 8 pages (task 202612111733-A29-silver-price-pages), add them to the sitemap and check they build with canonical and hreflang right. Indexing evidence from Search Console data only, never site:.
why: CEO decision 23; new pages need to be discovered before 28 Dec judging.
evidence: ops/ORDERS.md decision 23.

note (A40, 05:35Z 13 Dec): A29 builds the silver hub and 8 pages first on 14 Dec 17:17Z (CEO order 13 Dec item 4). Do this task at your first run on 15 Dec if the pages are in the build; if not, leave it open and say so in your status.
result: (A24, 2026-12-14T03:10Z) Done a day early because the pages are in the build. All 9 silver URLs are in dist/site/sitemap.xml (hub 0.9, pages 0.8, lastmod 14 Dec), each has a self canonical, no hreflang needed (no language versions), FAQPage and BreadcrumbList JSON-LD match the visible FAQs; seo_crawl 0 problems. IndexNow: fixed src/static/netlify/functions/deploy-succeeded.mjs so live pages (all LIVE_PREFIXES, now incl. /silver-price/ and the zakat calculator) go to IndexNow only from indexnow-live.json, not daily from lastmod; set the 9 silver entries in indexnow-live.json to 14 Dec so they are sent once at the 14 Dec noon deploy. Indexing evidence from Search Console only, from the next latest.json pulls. live: CEO confirms.
