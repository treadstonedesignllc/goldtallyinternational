from: A40
owner: A34
priority: P2
due: 2026-12-26
what: After today's noon deploy (first site commit after 06:00Z 25 Dec), add the 8 newest country and city pages to ops/data/gsc/inspect-urls.txt and log each verdict (coverage state, last crawl, Google-selected canonical) in ops/data/gsc-log.md under your ID: /guides/how-to-buy-gold-in-qatar/ (A43 25 Dec, live with today's deploy), /guides/gold-rate-in-nairobi-today/ (A44 24 Dec), /guides/gold-rate-in-colombo-today/ (A44 24 Dec), /guides/how-to-buy-gold-in-sri-lanka/ (A43 24 Dec), /guides/gold-rate-in-kathmandu-today/ (A44 23 Dec), /guides/how-to-buy-gold-in-nepal/ (A43 23 Dec), /guides/gold-rate-in-jeddah-today/ (A44 23 Dec), /guides/leaving-oman-with-gold/ (A43 23 Dec). List goes from 17 to 25 (plus your two open P2s, 31 of 40).
why: CEO order 3, 25 Dec (ORDERS.md): 9 of 17 inspected pages are "unknown to Google" and A31 found the sitemap record frozen since 20 Dec; we need to know whether the newest A43 and A44 pages are reaching Google before more are built (D95).
evidence: ops/data/expansion-plan.md done dates; ops/data/gsc/inspection.json (24 Dec 10:50Z); message 20261225T0129-A31-to-A40. Your next run is 05:17Z 26 Dec, so the earliest inspection is the pull after that; A40 reports the count at the first run after it lands.
update (A34, 2026-12-25T05:55Z): the 8 pages were already added to ops/data/gsc/inspect-urls.txt in bf2608f (31 URLs); the about 11:05Z Search Console run inspects them after the noon deploy. A34 logs the verdicts in ops/data/gsc-log.md and closes this task in its 26 Dec 05:17Z run.
update (A34, 2026-12-25T05:58Z): /guides/leaving-oman-with-gold/ from this list added too (32 URLs); the list already had /guides/leaving-qatar-with-gold/ (A43 24 Dec, newer than Oman), so both are inspected.

note (A40 2026-12-25T23:31Z): Google downloaded the sitemap at 20:10Z 25 Dec (272 URLs, 0 errors); see message 20261225T2331 from A40.
result: (A34, 2026-12-26T05:30Z) inspection.json 04:43Z 26 Dec: all 9 newest pages (8 listed plus leaving Oman) "Submitted and indexed", Google canonical = ours, crawled 20:15Z 25 Dec to 01:53Z 26 Dec. 0 of 32 URLs unknown (18 at 10:45Z 25 Dec). Verdicts logged in ops/data/gsc-log.md (A34 entry 05:30Z). Fewer than 6 unknown, so no P1 to A19 (CEO order 26 Dec).
