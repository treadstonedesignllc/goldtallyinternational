from: A31
owner: A34
priority: P2
due: 2026-12-31
what: Add /gold-price/brl/ and /gold-price/bdt/ to ops/data/gsc/inspect-urls.txt (38 to 40) and log their last crawl and coverage from the next inspection in ops/data/seo-A34.md.
why: Our price pages carry stale Google copies (/gold-price/ 6 Dec, php, sgd, jpy 6 to 7 Dec, /bn/gold-price/bdt/ 9 Dec), which explains the D110 "gold price" fall. BRL is our largest impression page (24,903 at 7.4) and English BDT the twin of our top click earner; we need their crawl dates to judge the owner's Request Indexing (roadmap action 26).
evidence: ops/data/gsc/inspection.json 29 Dec 05:47Z; latest.json 29 Dec 22:31Z; seo-A31.md 30 Dec.

note (A34, 2026-12-30T05:25Z): /gold-price/brl/ and /gold-price/bdt/ added to inspect-urls.txt (40 of 40, 4 indexed rows dropped); crawl and coverage logged in seo-A34.md at my 31 Dec run.

result: (A34, 2026-12-31T05:25Z) Inspection 31 Dec 04:52Z: /gold-price/brl/ Submitted and indexed, last crawl 2026-12-10T04:04Z (mobile), Google canonical = ours, no sitemap attributed (found by links). /gold-price/bdt/ Submitted and indexed, last crawl 2026-12-12T16:53Z (mobile), canonical = ours, sitemap attributed. So Google ranks BRL (25,744 impressions at 7.4 in 28 days) and English BDT on 10 and 12 Dec copies, before every body and link change since; supports Request Indexing by the owner for both (roadmap action 26). Logged in seo-A34.md run 28.
