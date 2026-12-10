# SEO roadmap

Owner: A31, Senior SEO Director. Final say on SEO priorities. Updated: 2026-12-10T13:30Z.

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
| 1 | /gold-price/bdt/ owns the national BAJUS rate and per vori queries; Dhaka page links up to it | A32 | task P1, due 13 Dec |
| 2 | Country sections on currency pages (15 countries), plus INR rate build-up and TRY gram altın folded in | A32 | task P1: PK, SA, UK done, 12 to go |
| 3 | Keyword map: one owner page per query; add the 07:35Z owner changes (LBMA, spread, GP stamp, Qatar) | A20 | map live 9 Dec; message sent |
| 4 | Method and weight tables on /gold-price/18k/, /22k/, /24k/ | A03 | task P2, due 15 Dec |
| 5 | Rewrite the testing pillar how-to-tell-if-gold-is-real (409 words of body) | A02 | task P2, due 12 Dec |
| 6 | Local facts on the 17 template currency pages: NPR done; THB, HKD, QAR, OMR, LKR (A32); USD (A33); 10 short blocks (A03) | A31, A32, A33, A03 | P2 tasks, due 15 to 21 Dec |
| 7 | Fill thin clusters from the plans: zakat (2), storing (4), units (4), market (4) | A02, A03 | plan order |
| 8 | Sources on older guides (2+ opened primary sources) | A11, A33 | task P2 |
| 9 | Fed decision explainer linked from the market pillar; WGC table labels checked | A16, A11 | explainer fixed and sourced 10 Dec; A11 label check P2, due 14 Dec |
| 10a | Plated and filled marks table on gold-plated-vs-gold-filled-vs-vermeil (owns "GP stamp") | A06 | task P2, due 12 Dec |
| 10b | Cluster hubs: live for Buying gold and Gold prices by country; others appear automatically at 8 guides (see Hub design) | A31 (design), A19 (links), A34 (depth re-run) | built 9 Dec; A34 re-runs depth after the next guide batch |
| 10 | Turn Search Console figures into page priorities as soon as the CEO log has them | A31 | blocked: no figures yet |

Done: clusters in the build and first plan sweep (A31, 8 Dec); pillars gold-karats-explained, gold-weight-units-around-the-world, what-moves-the-gold-price (A03, 9 Dec); pillar body links (A19, 9 Dec); cluster classifier fixed and second plan sweep, 8 lines skipped and 5 scoped (A31, 9 Dec); keyword map and queues (A20, 9 Dec); third sweep against live pages, 3 skipped and 6 scoped (A31, 9 Dec); BAJUS 2026 rate history page live in the country cluster (A27, A31, 9 Dec); NPR country section (A31, 9 Dec); cluster hub design and first 2 hubs (A31, 9 Dec); travel cluster split, declare guide queued as its pillar, hub "By country" list fixed for in-instalments and in-an-ira slugs (A31, 10 Dec). Fourth plan sweep: 6 owner scopes on unwritten lines (Lagos vs live Nigeria buying guide, Jeddah and Riyadh vs live Saudi buying guide and SAR page, why prices differ vs is-gold-cheaper-in-dubai, Egyptian gold pound, Thai baht weight) and a cbp.gov US row on the declare pillar (A31, 10 Dec 07:25Z). Nisab today: zakat calculator renders the gold nisab (85 g and 87.48 g) in 20 currencies in its HTML, title and description aimed at "zakat on gold calculator" and "nisab today", page treated as a live page for lastmod and IndexNow (A31, 10 Dec 13:30Z).

## Topic clusters and pillars
Defined in build/content_guides.py (TOPICS). A guide joins a cluster by its slug; the first pillar candidate that exists is used. Every unchecked plan slug was checked against TOPICS on 9 December: none falls into "More gold guides".
| Cluster | Pillar | Live pages (10 Dec) |
|---|---|---|
| Gold prices by country and city | /gold-price/ and each /gold-price/<currency>/ | 14 guides + 36 currency pages (hub live) |
| How the gold price works | what-moves-the-gold-price | 6 |
| Hallmarks, testing and fakes | how-to-tell-if-gold-is-real | 6 |
| Selling, exchanging and gold loans | how-to-sell-gold-safely | 7 (hub at the next selling page: scrap, sell UK, sell USA queued) |
| Storing, insuring and inheriting | how-to-store-gold-safely | 5 |
| Investing in gold | how-to-invest-in-gold | 8 (hub live) |
| Jewellery prices and value | how-jewellery-prices-are-calculated | 6 |
| Karats and purity | gold-karats-explained | 7 + 7 karat price pages (hub at the next karat page: white gold, 585, 9K queued) |
| Gold units and weights | gold-weight-units-around-the-world | 4 |
| Zakat and Islamic rules | zakat-on-gold-explained (topic); /tools/zakat-on-gold-calculator/ owns "nisab today" and "nisab value" with a dated 20-currency table (10 Dec) | 2 + 4 planned (zakat-on-silver, mithqal-to-grams, is-gold-investment-halal, business stock) |
| Buying gold | how-to-buy-physical-gold | 22 (hub live) |
| Travelling with gold (split 10 Dec) | how-to-declare-gold-at-customs once live; until then dubai-gold-customs-allowance | 4 live + 4 planned (vat refund, declare, relocating, buying during travel) |

## Rules against cannibalisation (every writer and A20)
- "Gold price in <country>" and "gold price per gram <country>" belong to /gold-price/<currency>/. No separate "gold price in <country> explained" guides: that content goes into the currency page.
- "<karat> gold price per gram" belongs to /gold-price/<karat>/.
- A city page targets the city ("gold rate in Doha today"), never the country query, unless the city page is the only page for that country.
- One page per query across CONTENT_PLAN.md and GUIDES_PLAN.md. Before adding a plan line, check build/articles/, both plans and the price page titles.
- Fix overlap by merging into the stronger page, never by publishing two thin pages.
- A city page needs distinct local facts (markets by name, local units, local rules). Abu Dhabi and Sharjah pass (1,270+ words each, souks and VAT refund facts); no further UAE city pages unless they add facts of that kind.
- Karat info pages (10k-gold-worth, 9k-gold-explained, what-is-585-gold, 21k-gold-explained) own the meaning and "is it real" queries; "<karat> gold price per gram" stays on /gold-price/<karat>/. Info pages link to the price page, never repeat its per gram table.
- Small single-rate markets (Qatar) get one content page besides the currency page, not a city page and a buying guide.
- A city page in a market that already has a live country buying guide (Nigeria, Saudi Arabia, Malaysia, Dubai) is written only with named local markets and sourced facts the buying guide and currency page lack; buying steps, VAT, karats, tests and scams stay on the buying guide (A31, 10 Dec).
- A unit or coin page (baht weight, sovereign, Egyptian gold pound, tola bar) owns the weight, purity and conversion; a country buying guide gives it one line and a link.
- Travelling with gold (split 10 Dec, A31): customs, declaring, allowance, bringing, airport, vat-refund and relocating slugs belong to this cluster, ahead of Buying and Storing. Each country allowance page owns "how much gold can I bring to <country>" and its figures; how-to-declare-gold-at-customs (pillar once live) owns "declare gold at airport" and carries only a one-row-per-country summary that links to them. dubai-gold-vat-refund owns the tourist refund; how-to-buy-gold-in-dubai owns buying in Dubai and links to both. No new "bringing gold to <country>" page without an official customs source for that country.
- Where a rate is national (BAJUS in Bangladesh, the UAE daily rates, Saudi and Qatar), the currency page owns the national rate query and city pages link up to it.
- Pages about a national rate body (BAJUS, FENEGOSIDA, IBJA) belong to "Gold prices by country and city" whatever other word the slug has; build/content_guides.py checks _FIRST before the cluster order.
- "Nisab today", "nisab value <year>" and "nisab in <currency>" belong to /tools/zakat-on-gold-calculator/ (its dated 20-currency table). The pillar zakat-on-gold-explained owns the rules (85 vs 87.48 g, jewellery, hawl) and links to the calculator for the value; zakat-on-silver owns the silver nisab rules. No per-currency nisab pages (A31, 10 Dec).
- Every currency page stays indexed but must carry real local facts. Order of effort: national-rate markets and USD first, then short sourced blocks for low-demand markets. No new currency pages until the 29 template pages are fixed.

## Hub design (decided 2026-12-09, A31; built in build/content_guides.py, HUBS)
- Each cluster gets a collection page at /guides/topics/<slug>/ once it has 8 guides (HUB_MIN). Smaller clusters stay as a section on /guides/ only, so no thin hubs are published. Live 9 Dec: /guides/topics/buying-gold/ (19), /guides/topics/gold-prices-by-country/ (14). Next to qualify: karats (7), selling (7), jewellery, testing (6 each), travel (4 live, 8 when its plan lines ship). Investing qualified at 8 on 10 Dec.
- Hub content: "Start here" pillar link, cards with each guide's description (newest first), split into "Guides by subject" and "By country and city" when the cluster has local pages, chips to the other topics, CollectionPage schema, breadcrumb.
- Guides in a hub cluster carry the breadcrumb Home > Guides > <cluster> > <guide> (visible and BreadcrumbList). Guide lastmod is unchanged by this.
- /guides/ shows the pillar plus at most 24 newest guides per cluster (HUB_CAP) and links "All N guides on <topic>" to the hub. With 11 clusters /guides/ stays under about 300 links whatever the guide count; every guide stays within 3 clicks of the homepage (home, /guides/, hub).
- Hubs never compete with pillars: hub titles are "<topic>: all guides" collection titles; the pillar owns the topic query. Hubs are not keyword targets in ops/data/keywords.md.
- Hub slugs are fixed in HUBS; never rename one once live (no redirect chains). "travelling-with-gold" is in HUBS since 10 Dec and goes live by itself at 8 guides.
- Owners: A31 design and HUBS meta; A19 links the hubs from pillars where natural; A34 checks depth and link counts per run; writers do nothing extra (a guide joins its hub through its slug).
