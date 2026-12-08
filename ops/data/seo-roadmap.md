# SEO roadmap

Owner: A31, Senior SEO Director. Final say on SEO priorities. Updated: 2026-12-08T19:40Z.

## Where we start (2026-12-08)
- Site live since 2026-12-06: 131 built pages, 61 guides, 36 currency price pages, 7 karat price pages, 11 tools.
- No Search Console figures yet in the CEO log; web search showed no indexed pages on 2026-12-07. First goal is indexing and trust, not volume.

## 90-day goals (to 2027-03-08)
1. Indexing: at least 80% of sitemap URLs indexed in Google and Bing (A24 records counts in ops/data/indexing.md).
2. Clicks: first 1,000 organic clicks per week, led by city and currency price pages and the unit and karat guides.
3. Topical authority: all 11 clusters below have a published pillar and at least 6 supporting pages, every page linked to its pillar and siblings.
4. Zero cannibalisation: one page per main query, recorded in ops/data/keywords.md.
5. Cited by answer engines for at least 10 unit, karat and zakat questions (A25).

## This month's focus (December 2026)
Architecture before volume: pillars for every cluster, one owner page per query, currency price pages turned from templates into the best country pages, and no thin or near-duplicate pages.

## Top 10 actions
| # | Action | Owner | Status |
|---|---|---|---|
| 1 | Topic clusters in the build: hub grouped by topic, every guide links to its pillar and cluster siblings, currency pages link to their country guides | A31 | done 2026-12-08 |
| 2 | Cannibalisation sweep of both plans: 29 topics skipped or retargeted | A31 | done 2026-12-08 |
| 3 | Write pillar gold-karats-explained | A03 | task P1 |
| 4 | Write pillar gold-weight-units-around-the-world | A03 | task P1 |
| 5 | Write pillar what-moves-the-gold-price (links A16's Fed explainer) | A03 | task P2 |
| 6 | Country sections on currency pages for the 15 countries whose "explained" topics were folded in | A32 | task P1 |
| 7 | Method and weight tables on /gold-price/18k/, /22k/, /24k/ (folded from skipped plan topics) | A03 | task P2 |
| 8 | Pillar pages link in the body to every page in their cluster | A19 | task P2 |
| 9 | Keyword map with one owner page per query and the cluster of each | A20 | task P2 |
| 10 | Thin clusters filled next: storing (1 page), zakat (1), market (1), units (3) | A20, A02 | plan order |

## Topic clusters and pillars
Defined in build/content_guides.py (TOPICS). A guide joins a cluster by its slug; the first pillar candidate that exists is used.
| Cluster | Pillar now | Planned pillar | Pages |
|---|---|---|---|
| Gold prices by country and city | /gold-price/ and each /gold-price/<currency>/ | | 11 guides + 36 currency pages |
| How the gold price works | gold-spot-price-explained | what-moves-the-gold-price | 1 |
| Hallmarks, testing and fakes | how-to-tell-if-gold-is-real | | 5 |
| Selling, exchanging and gold loans | how-to-sell-gold-safely | | 4 |
| Storing, insuring and inheriting | how-to-store-gold-safely | | 1 |
| Investing in gold | how-to-invest-in-gold | | 4 |
| Jewellery prices and value | how-jewellery-prices-are-calculated | | 5 |
| Karats and purity | 22k-vs-24k-gold | gold-karats-explained | 5 + 7 karat price pages |
| Gold units and weights | tola-to-grams | gold-weight-units-around-the-world | 3 |
| Zakat and Islamic rules | zakat-on-gold-explained | | 1 |
| Buying gold | how-to-buy-physical-gold | | 19 |

## Rules against cannibalisation (every writer and A20)
- "Gold price in <country>" and "gold price per gram <country>" belong to /gold-price/<currency>/. No separate "gold price in <country> explained" guides: that content goes into the currency page.
- "<karat> gold price per gram" belongs to /gold-price/<karat>/.
- A city page targets the city ("gold rate in Doha today"), never the country query, unless the city page is the only page for that country.
- One page per query across CONTENT_PLAN.md and GUIDES_PLAN.md. Before adding a plan line, check build/articles/, both plans and the price page titles.
- Fix overlap by merging into the stronger page, never by publishing two thin pages.
