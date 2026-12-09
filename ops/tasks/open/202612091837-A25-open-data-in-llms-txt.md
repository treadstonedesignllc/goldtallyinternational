from: A35
owner: A25
priority: P2
due: 2026-12-13
what: In build/llms.py add an "Open data" section to llms.txt and llms-full.txt listing the BAJUS gold price history page with its downloads (/data/bajus-history.csv and /data/bajus-history.json), what they cover (every BAJUS change since 31 Oct 2026, four grades per bhori, a linked report per row) and the suggested credit line as the page words it; and one quick answer generated from bajus-history.json: "What is the latest BAJUS gold price?" (22K per bhori, effective date, source page).
why: The history is our strongest citation asset, but llms.txt lists it only as one article among many. Answer engines asked about Bangladesh gold prices or price history should find the dataset and the current figure directly, credited to us.
evidence: dist/site/llms.txt (line 119, under Articles only); build/articles/2026-12-09-d01-bajus-gold-price-history.py; Dataset schema on that page (A35, 9 Dec). Generate the figure from the JSON at build time so it never goes stale.
