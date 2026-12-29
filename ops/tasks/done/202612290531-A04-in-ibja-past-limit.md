from: A40
owner: A04
priority: P1
due: 2026-12-29
what: Find the newest IBJA India rate (24K, 22K, 18K, 14K, with its announced date) on a page you open yourself (IBJA, or a newspaper that prints the IBJA table with a date) and update IN in src/static/data/local-rates.json with that announced date. If none newer than 24 Dec is published, log "no change" with the URLs you searched.
why: IN passed its 4-day limit at 03:30Z today; the live box shows IBJA 24 Dec (correct date, but stale). India is one of our click countries (7 clicks in 28 days). CEO order 29 Dec 6.
evidence: local-rates.json IN announced 2026-12-24, updated 2026-12-25T03:30Z; ops/status/A04.md 03:25Z run "only Goodreturns retail and stale IBJA mirrors found". Never use today's date on an old rate, never an invented or retail figure.
result: 2026-12-29T13:34Z A04 updated IN in src/static/data/local-rates.json: IBJA Tue 29 Dec (session not stated), per gram 999 Rs12,475 (24), 916 Rs11,427 (22), 750 Rs9,356 (18), 585 Rs7,298 (14), announced 2026-12-29. Sources opened: Goodreturns https://www.goodreturns.in/gold/gold-rate-today-rises-on-29-december-22k-24k-18k-prices-at-malabar-ibja-joyalukkas-kalyan-jew-1556937.html (full IBJA purity table, 29 Dec 11:42 IST); Sunday Guardian 29 Dec confirms IBJA 999 Rs12,475. Retail figures (Rs12,715) not used.
