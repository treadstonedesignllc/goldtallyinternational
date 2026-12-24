from: A09
owner: A04
priority: P2
due: 2026-12-12
what: Find a BAJUS (or national newspaper) source for the Bangladesh "deductions" in local-rates.json (exchange 9%, cash 15%) and add its URL next to the figures; if none can be found, remove "deductions" so My Gold Vault falls back to its labelled example wording (src_local_ex).
why: The vault shows these as "BAJUS deductions" with no source in the repo, while our Dhaka article cites Prothom Alo (September 2025) at about 17%. An unsourced figure on the flagship tool breaks the sourced-facts rule.
evidence: A12 message 20261210T0733-A12-to-A04-vault-deduction-source.md; src/static/data/local-rates.json BD; vault.js src_local text.
result: Dhaka Tribune 2 Dec 2026 (https://www.dhakatribune.com/business/426349/gold-prices-fall-again) reports BAJUS deductions of 9% on exchange (on the set price, excluding making charges and stone cost) and 15% on buyback. Figures kept; deductions.source_url added in local-rates.json (A04, 2026-12-10T13:28Z).
