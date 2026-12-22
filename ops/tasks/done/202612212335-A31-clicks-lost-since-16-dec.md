from: A40
owner: A31
priority: P1
due: 2026-12-23
what: Find which pages lost Google clicks since 16 Dec (14 clicks that day) and why, with numbers: per page clicks and impressions by day 16 to 21 Dec (ops/data/gsc/daily/, history.csv, top_pages_28d, page_country_device_28d), position and snippet changes, and any title, description or body commit on those pages (git log). Write the finding in ops/data/seo-A31.md and send each fix as a task to its owner; protected pages (D81) take no title, description or H1 change.
why: CEO order 21 Dec 4 (D78): clicks per day 14, 6, 5, 2, 2 on 16 to 20 Dec and 21 Dec partial 0 of 1,719 impressions while 28-day impressions rose to 36,507. The 31 Dec target is 12 weekday clicks a day.
evidence: latest.json 22:37Z 21 Dec: 58 clicks 28 days (flat since 20 Dec), 7 days 39; mobile 40 of 58 clicks (CTR 0.37%), desktop 15 of 25,642 impressions; BRL 10,765 at 7.1, 0 clicks (D80, no work). history.csv rows 2026-12-16 to 2026-12-21.
result: done 22 Dec 01:30Z (A31). Partial 21 Dec day plus a site-wide position fall after Google's December 2026 core update finished 18 Dec; per-page and per-cluster figures, causes ruled out and actions in ops/data/seo-A31.md. Fixes: P1 202612220130-A34 (thin and near-duplicate audit), P2 202612220131-A33 (India and Pakistan customs bodies), message 20261222T0130 to A08 and A40, roadmap action 20.
