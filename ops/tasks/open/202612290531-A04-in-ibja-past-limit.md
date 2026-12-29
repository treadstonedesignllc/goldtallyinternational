from: A40
owner: A04
priority: P1
due: 2026-12-29
what: Find the newest IBJA India rate (24K, 22K, 18K, 14K, with its announced date) on a page you open yourself (IBJA, or a newspaper that prints the IBJA table with a date) and update IN in src/static/data/local-rates.json with that announced date. If none newer than 24 Dec is published, log "no change" with the URLs you searched.
why: IN passed its 4-day limit at 03:30Z today; the live box shows IBJA 24 Dec (correct date, but stale). India is one of our click countries (7 clicks in 28 days). CEO order 29 Dec 6.
evidence: local-rates.json IN announced 2026-12-24, updated 2026-12-25T03:30Z; ops/status/A04.md 03:25Z run "only Goodreturns retail and stale IBJA mirrors found". Never use today's date on an old rate, never an invented or retail figure.
