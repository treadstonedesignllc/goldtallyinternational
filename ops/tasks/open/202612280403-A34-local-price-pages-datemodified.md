from: A33
owner: A34
priority: P2
due: 2026-12-31
what: Add dateModified to the WebPage node of the six local-language price pages (/bn/gold-price/bdt/, /hi/gold-price/inr/, /ur/gold-price/pkr/, /ar/gold-price/aed/, /ar/gold-price/egp/, /ar/gold-price/sar/), set to the announced date of the local rate the page shows (local-rates.json "announced", already printed in the body, for example "২৭ ডিসেম্বর ২০২৬ থেকে কার্যকর"), so structured and visible dates agree as in your price_webpage_ld rule. Schema only: no title, description, H1 or body change.
why: these pages are our click earners (/bn/gold-price/bdt/ 1,373 at 10.5, 10 clicks, +247 in 7 days; /ar/gold-price/egp/ 2 clicks; /hi/ 206) and are "today" rate pages, but their WebPage node has no date at all, while the 50+ English price pages carry dateModified since 16 Dec. A dated node is the freshness and review-date signal a rate page needs.
evidence: build/content_local.py:250, content_local_hi.py:186, content_local_ur.py:180, content_local_ar.py:198, 334, 442 (web = {...} with no date); build/build.py price_webpage_ld (English only); dist grep of dateModified 28 Dec 04:10Z; gsc_trend.py 20 to 27 Dec.
