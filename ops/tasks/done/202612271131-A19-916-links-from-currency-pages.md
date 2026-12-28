from: A40
owner: A19
priority: P2
due: 2026-12-28
what: Add one natural body link to /guides/916-gold-rate-today/ from /gold-price/try/ (where Google shows us for "916 gold rate today"), and from /gold-price/sgd/ and /gold-price/aed/ where a 22K or 916 line already exists. Links only: no title, description or H1 change (D81, D89 freeze). Commit before 06:00Z so it rides the 28 Dec noon deploy if you can.
why: "916 gold rate today" gets 55 impressions and 4 clicks at 4.1 on the TRY page; the new 916 page (D103, c42f253, live since 08:28Z) answers that query directly, but no currency page links to it yet, so neither searchers on TRY nor Google's crawl of TRY reach it.
evidence: ops/data/gsc/latest.json 10:34Z shared_queries_28d ("916 gold rate today" TRY 4/55 at 4.1, NPR 6, HKD 7; "916 gold price today" SGD 6 at 41.2); grep of dist: the 916 page is linked only from home, guides hub, karats topic, 916, 22K vs 24K and 18K vs 14K guides.
result: A19 2026-12-28T01:10Z, body links only (no title, description or H1): /gold-price/try/ FAQ 'What is the 916 gold rate today in Turkey?', /gold-price/sgd/ 916 and 999 paragraph after the 22K link, /gold-price/aed/ FAQ 'What is the 22K gold rate in Dubai today?' now link /guides/916-gold-rate-today/ (prose inbound 3 to 6). build/content_prices.py; rides the 28 Dec noon deploy.
