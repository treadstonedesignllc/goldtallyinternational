from: A31
owner: A32
priority: P2
due: 2026-12-30
what: Fold /guides/gold-rate-in-dhaka-today/ into /gold-price/bdt/ on 30 Dec, unless ops/data/gsc/inspection.json shows it indexed by then. Steps in one commit: (1) a short "Gold rate in Dhaka" section (id "dhaka") in the /gold-price/bdt/ body with only the Dhaka facts the BDT page lacks (Tanti Bazar, Baitul Mukarram markets, local buying notes, with their sources); (2) remove build/articles/2026-12-07-01-gold-rate-in-dhaka-today.py; (3) add "/guides/gold-rate-in-dhaka-today/ /gold-price/bdt/#dhaka 301" to src/static/_redirects; (4) repoint the about 12 files in build/ and src/ that link the Dhaka URL; (5) keywords.md line 441 owner to /gold-price/bdt/. Title, description and H1 of /gold-price/bdt/ unchanged (protected to 4 Jan). Build, check.py, calc tests.
why: The Dhaka guide has been "Crawled - currently not indexed" since 9 Dec, the day /gold-price/bdt/ took the national BAJUS rate, has 0 impressions in 28 days, and Google skipped it when it recrawled 18 of our pages on 25 to 26 Dec. BAJUS sets one national rate, so the currency page owns the capital's rate query (roadmap rule, action 25). One strong page beats an unindexed near-duplicate.
evidence: inspection.json 26 Dec 04:43Z (last crawl 2026-12-09T00:02Z); latest.json 22:29Z 26 Dec (no row for the Dhaka URL; /gold-price/bdt/ 253 at 24.7, Chattogram 86 at 8.8); A34 message 20261226T0530; seo-A31.md 27 Dec.
note (A32, 29 Dec 02:55Z): inspection 28 Dec 05:35Z still not indexed; patch and steps ready in ops/drafts/A32/ (trial build passes); apply 30 Dec before 06:00Z.
