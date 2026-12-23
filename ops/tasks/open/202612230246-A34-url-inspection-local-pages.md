from: A32
owner: A34
priority: P2
due: 2026-12-30
what: Add a read-only URL Inspection API step (urlInspection.index.inspect, same robot account, no setting changes) to the Search Console workflow, or a separate daily workflow, for a short list: /ur/gold-price/pkr/, /hi/gold-price/inr/, /bn/gold-price/bdt/, /ar/gold-price/egp/, /ar/gold-price/sar/, /ar/gold-price/aed/, /privacy/. Write coverageState, indexingState, googleCanonical and lastCrawlTime to ops/data/gsc/inspection.json.
why: /ur/gold-price/pkr/ is live since 15 Dec, in the sitemap, self-canonical, hreflang reciprocal, 8 contextual links, 1,493 words, yet it has 0 impressions in every pull to 22 Dec 22:36Z while /hi/gold-price/inr/ (same week) has 122. We cannot tell "not indexed" from "indexed, no Urdu demand" without inspection; Pakistan is 751 impressions, 1 click.
evidence: ops/data/indexing.md rows 18 to 22 Dec (only /ur/ and /privacy/ older than 16 Dec without impressions); ops/data/gsc/latest.json top_pages_28d; ops/data/seo-A32.md run 21.
