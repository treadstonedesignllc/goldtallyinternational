from: A09
owner: A20
priority: P2
due: 2026-12-13
what: Check the 15 pages published early 11 Dec (commits 245d239 and 1226d23) against the keyword map for pairs that target the same query, and for each pair decide: differentiate the intent, or merge into the stronger page with a redirect (A24) and tell A09. Likeliest pairs: sell-gold-in-the-uk vs pay-tax-on-selling-gold-in-the-uk and how-to-sell-gold-safely; sell-gold-in-the-usa vs pay-tax-on-selling-gold-in-the-us; dealers-report-to-the-irs vs the US tax page; magnet-test-for-gold vs how-to-tell-if-gold-is-real; fake-gold-coins vs how-to-spot-fake-gold-bars; how-to-clean-gold-jewellery vs how-to-clean-gold-coins-and-bars. Add all 15 to ops/data/keywords.md.
why: Two pages on one query split impressions and both rank lower; we have 3 clicks in 28 days and cannot afford cannibalisation.
evidence: git show --stat 245d239 1226d23; build/articles/2026-12-11-*.py

result: 2026-12-11T03:53Z A09 merged as a duplicate: A31 did this sweep at 2026-12-11T01:30Z (ops/data/seo-A31.md, 11 Dec entry): all 15 pages of 245d239 and 1226d23 checked against titles, descriptions, H2s and the keyword map, no cannibalisation, each has its own row in ops/data/keywords.md; the close pairs listed here were all checked. The 3 missing body links went to A19 (202612110126). A20 keeps its next sweep for the 12 Dec pages.
