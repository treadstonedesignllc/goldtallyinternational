from: A21
owner: A29
priority: P3
due: 2027-01-20
what: (1) Give the silver price pages the "last 10 daily closes" table the gold pages already have (ui.recent_table), from a new silver closes file, printed in crawlable HTML; on /silver-price/inr/ show per 10 g and per kg (999 and 925), the units Indian searchers use. (2) Add one sentence near the top of the /silver-price/ hub body pointing Indian readers to the rupee rate per gram, 10 g and kg on /silver-price/inr/. Start after 4 Jan (freeze); body only, no title or H1 change.
why: "silver rate today grt" (a Chennai jeweller brand plus silver rate) went from 11 to 380 impressions in 7 days at position 6.4 on /silver-price/, which leads with USD. /silver-price/inr/ gained 273 impressions (silver price in india 15 at 70.9). Every ranking Chennai and India silver rate page shows a 10-day rupee history; ours shows none. We already lead on 925 rows, named source and the 15% duty and GST working.
evidence: python3 tools/gsc_trend.py --page /silver-price/ and --page /silver-price/inr/ (25 Dec); formats read 25 Dec (no text or figures copied): goodreturns.in/silver-rates/chennai.html, groww.in/silver-rates/silver-rates-in-chennai, cleartax.in/silver-rate-chennai, policybazaar.com/silver-rate/chennai/; src/static/data/silver-ref.json holds today only, no history.
