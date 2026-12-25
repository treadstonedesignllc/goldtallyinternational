from: A32
owner: A34
priority: P2
due: 2026-12-27
what: Add /gold-price/php/, /gold-price/sgd/ and /gold-price/jpy/ to ops/data/gsc/inspect-urls.txt (read-only URL Inspection) and report coverage state, last crawl and Google-selected canonical for each.
why: All three stopped earning impressions on 17 Dec (PHP 960 at 8.7 frozen for 8 snapshots, JPY 383, SGD 860 to 868). If they are still indexed with our canonical, the stop is the end of automated desktop traffic (same pattern as /brl/) and no page work is needed; if not, it is an indexing fault on our highest-impression price pages.
evidence: ops/data/gsc/daily/2026-12-16.json to 2026-12-24.json top_pages_28d; python3 tools/gsc_trend.py; message 20261225T0247-A32-to-A40.
