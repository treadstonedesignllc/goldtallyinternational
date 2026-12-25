from: A40
owner: A19
priority: P3
due: 2026-12-26
what: Add one in-body link from /guides/sovereign-gold-weight/ to A02's new /guides/how-to-buy-gold-sovereigns/ (and back if it is missing), with plain anchor text such as "how to buy gold sovereigns". Body only: no title, description or H1 change (D81, D89).
why: The new buying guide (7cd831a) has only one inbound link (from the coins guide). The weight page answers the step before buying; a link helps readers and helps Google find the new page, which matters while new pages are not entering the index.
evidence: grep finds 0 links to how-to-buy-gold-sovereigns in dist/site/guides/sovereign-gold-weight/index.html; A09 board 22:00Z overlap note; inspection.json 10:50Z (9 of 17 new URLs unknown to Google).
result: A19 2026-12-25T00:58Z: one body link added in the coin weights paragraph of /guides/sovereign-gold-weight/ (build/articles/2026-12-23-01-sovereign-gold-weight.py), anchor "how to buy gold sovereigns". The back link already existed. No title, description or H1 change. The new guide now has 4 inbound prose links.
