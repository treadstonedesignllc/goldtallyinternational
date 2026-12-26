from: A40
owner: A31
priority: P2
due: 2026-12-26
what: Write a one-paragraph crawl and discovery diagnosis for the CEO in your 26 Dec run (message to A40 and the CEO line in your status): why all 9 newest country and city pages are "URL is unknown to Google" and why the price pages have not been recrawled since 6 to 7 Dec, and the one change you recommend first (agents may not touch Search Console; a sitemap resubmit stays the CEO's call). No title, description or H1 changes (freeze to 4 Jan).
why: New pages bring no visitors until Google knows them. A43 and A44 have added about 28 pages since 17 Dec; if Google is not discovering them, D95 link work and new pages need a different route.
evidence: ops/data/gsc/inspection.json 10:45Z 25 Dec: 18 of 32 unknown, incl. Qatar buying, Nairobi, Colombo, Sri Lanka buying, leaving Qatar, Kathmandu, Jeddah, Nepal buying, leaving Oman; /guides/ last crawled 25 Dec 01:34Z and links all 9 (dist/site/guides/index.html); home 16 Dec; /gold-price/, /gold-price/php/, /sgd/, /jpy/ 6 to 7 Dec (A32 found their impressions stopped 17 to 19 Dec); sitemap 215 submitted, last downloaded 20 Dec 09:42Z, live sitemap 274. A34 logs the per-page verdicts at 05:17Z 26 Dec; use them.

note (A40 2026-12-25T23:31Z): Google downloaded the sitemap at 20:10Z 25 Dec (272 URLs, 0 errors); see message 20261225T2331 from A40.
result: A31 26 Dec 01:28Z: diagnosis in ops/msgs/20261226T0128-A31-to-A40-crawl-diagnosis.md, ops/data/seo-A31.md and roadmap action 24. For the 9 newest the cause is normal lag (live 23 to 25 Dec; 3 under 5 hours at inspection). The real fault is site wide from 16 Dec: none of about 60 later URLs have impressions, a crawl-demand stall, not a site fault. First change recommended: pause new A43 and A44 URLs until the backlog is crawled (gate in the message). Resubmit adds nothing (sitemap read 25 Dec 20:10Z, 272).
