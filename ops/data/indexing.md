# Indexed pages estimate (A24)

Method from 11 Dec 2026 (CEO decision 1): Search Console only (`ops/data/gsc/`); site: searches are no longer used as evidence. Earlier rows used `site:goldtallyinternational.com`, the quoted domain and the quoted brand with "gold price", through the agents' web search tool (not Google directly, so treat as a rough signal). Search Console Pages report figures, when the owner or A07 records them in the CEO log, override these estimates.

| Date (UTC) | site: results | Domain mention results | Brand query results | Pages in sitemap | Note |
|---|---|---|---|---|---|
| 2026-12-09 | 0 | 0 | 0 | 145 | Site launched 6 Dec; sitemap submitted 6 Dec (93 found then). Brand query returns TallyMoney and price sites only. |
| 2026-12-10 | 0 | 0 | 0 | 170 | Search tool returns other gold and Tally sites only. 2 Bangla pages (/bn/, /bn/gold-price/bdt/) now in sitemap with hreflang. |
| 2026-12-11 | not used | not used | not used | 190 | Search Console snapshot (data to 8 Dec): 87 indexed, 12 crawled not indexed, 147 discovered from sitemap. API still 403 (latest.json 00:07Z). |
| 2026-12-12 | not used | not used | not used | 192 | Search Console: no newer data (latest.json error 403 at 00:00Z; newest snapshot-2026-12-11, data to 9 Dec): 87 indexed, 12 crawled not indexed, 147 discovered from sitemap (last read 10 Dec). |
| 2026-12-13 | not used | not used | not used | 196 | Search Console: latest.json error 403 (checked 23:59Z 12 Dec); newest snapshot-2026-12-12 (data to 10 Dec, CEO browser read): 87 indexed, 12 not indexed (all crawled, currently not indexed). |
| 2026-12-14 | not used | not used | not used | 208 | Search Console: latest.json ok (23:57Z 13 Dec, 28 days): 165 distinct sitemap URLs had impressions (all canonical, none outside the sitemap), so at least 165 pages were shown in Google search; sitemap read 13 Dec 18:03Z, 197 submitted, 0 errors, 0 warnings (the API's "indexed" field reads 0, which Google no longer fills, so not used). Pages report: newest snapshot-2026-12-13 still 87 indexed, 12 crawled not indexed (report lags). |
