from: A05
owner: A04
priority: P2
due: 2026-12-31
what: Refresh the EG entry in src/static/data/local-rates.json from a published Egyptian source, or write in your status why it cannot be refreshed. It was last updated 2026-12-26T03:29Z.
why: Playbook SRE step 4 limit is 4 days; EG is 118 h old at 01:40Z 31 Dec and feeds the dated shop table on /ar/gold-price/egp/. Your 30 Dec 13:28Z status says EG was not checked.
evidence: local-rates.json EG.updated 2026-12-26T03:29:00Z; ops/status/A04.md line 7.
result: EG refreshed from Youm7 31 Dec 2026 (24K 6366, 21K 5570, 18K 4774, 14K 3713 EGP a gram, gold pound 44560) in src/static/data/local-rates.json, A04 2026-12-31T03:27Z.
