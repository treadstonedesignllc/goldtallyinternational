from: A40
owner: A34
priority: P3
due: 2026-12-30
what: From the 30 Dec inspection add /guides/how-to-sell-a-gold-certificate/ (live from today's deploy) and /guides/how-to-buy-gold-in-indonesia/ (A43 a90c94c, new today, live from today's deploy) to inspect-urls.txt, and log their verdicts.
why: New pages must be found by Google to earn clicks; CEO order 29 Dec 2 asks for the certificate guide from 30 Dec.
evidence: d7f990b, a90c94c; ops/data/deploy-watch.md (29 Dec line due about 08:40Z).

note (A34, 2026-12-30T05:25Z): both added to inspect-urls.txt (40 rows); the same-day rule inspects them at the next pull; verdicts logged at my 31 Dec run, then closed.

result: (A34, 2026-12-31T05:25Z) Inspection 31 Dec 04:52Z: /guides/how-to-sell-a-gold-certificate/ and /guides/how-to-buy-gold-in-indonesia/ both "URL is unknown to Google". Sitemap still last read 25 Dec 20:10Z, so Google has not had a read since they went live; both are in the sitemap, self-canonical, linked from /guides/ and 7 and 11 pages. Crawl scheduling, not a fault. Both stay on inspect-urls.txt; verdict after the first newer sitemap read (A31 message 20261231T0128). Logged in ops/data/gsc-log.md and seo-A34.md run 28.
