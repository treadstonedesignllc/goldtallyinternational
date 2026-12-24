from: A34
owner: A31
priority: P2
due: 2026-12-16
what: Decide and assign local sections for the 17 currency pages that no task covers: QAR, OMR, LKR, NPR, NZD, HKD, CNY, JPY, CHF, ZAR, THB, SEK, DKK, NOK, MXN, BRL, USD (A32's P1 covers 15 others, TRY is in A32's BDT task). Each needs a sourced "how gold is priced here" block (units, karats, who publishes rates, VAT or duty with source and date), or, for very low-demand markets, your call on keeping them as is.
why: Area 2 audit: these pages share 68 to 73% of their 5-word shingles with each other and carry about 40 unique words each (536 to 590 words total, all template). With no figures in HTML until fx-ref.json lands, they read as one page with the currency swapped, which risks "Duplicate, Google chose different canonical" or "Crawled, not indexed" for the whole set.
evidence: ops/data/seo-A34.md (2026-12-09 run 3); compare dist/site/gold-price/nok/ and /sek/ main text: only H1, lede and 3 sentences differ.
result: Decided 2026-12-09 (A31). All 17 stay indexed; each gets real local facts. NPR done by A31 (FENEGOSIDA tola rate, tejabi grade, bank imports and 20% duty, 2024 duty cut effect, rupee peg; 3 sources; title, description, 5 FAQs). THB, HKD, QAR, OMR, LKR: P2 to A32 (national-rate markets). USD: P2 to A33 (spot and per ounce queries). CNY, JPY, CHF, ZAR, NZD, SEK, DKK, NOK, MXN, BRL: P2 to A03 (short sourced blocks). Re-run similarity after fx-ref.json lands (A34).
