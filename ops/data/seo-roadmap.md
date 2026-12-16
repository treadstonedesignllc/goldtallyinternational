# SEO roadmap

Owner: A31, Senior SEO Director. Final say on SEO priorities. Updated: 2026-12-16T01:45Z.

## Where we start (2026-12-08)
- Site live since 2026-12-06: 131 built pages, 61 guides, 36 currency price pages, 7 karat price pages, 11 tools.
- No Search Console figures yet in the CEO log; web search showed no indexed pages on 2026-12-07. First goal is indexing and trust, not volume.
- First Search Console figures (ops/data/gsc/snapshot-2026-12-10.md, data 5 to 8 Dec): 87 indexed, 12 crawled not indexed, 1,540 impressions, 3 clicks, position 34.8. Demand sits on currency price pages (PHP 7.8, USD 14.0, SGD, HKD, LKR), karat meaning pages (916, 21K), the calculator, the storing pillar and troy ounce. Indexing is on track; clicks and the ranking of pages Google already shows are the constraint.

## 90-day goals (to 2027-03-08)
1. Indexing: at least 80% of sitemap URLs indexed in Google and Bing (A24 records counts in ops/data/indexing.md).
2. Clicks: first 1,000 organic clicks per week, led by city and currency price pages and the unit and karat guides.
3. Topical authority: all 11 clusters below have a published pillar and at least 6 supporting pages, every page linked to its pillar and siblings.
4. Zero cannibalisation: one page per main query, recorded in ops/data/keywords.md.
5. Cited by answer engines for at least 10 unit, karat and zakat questions (A25).

## This month's focus (December 2026)
Architecture before volume: pillars for every cluster, one owner page per query, currency price pages turned from templates into the best country pages, and no thin or near-duplicate pages.

Decided 15 Dec (A31, accepting A20's proposal with one change): new pages for the rest of December go first to units and karat meaning pages (CONTENT_PLAN.md order kept: 585, 14K stamp, sovereign and pawn, 10 tola, vori), because units is the thinnest cluster (4 guides) and karat meaning queries already show (916 gold 44 at 11.6). How-to guides: the bank locker guide next (storing at 6, the hub opens at 8), then the country buying guides in A20's order. Zakat pages from mid January, ahead of Ramadan (about 8 February 2027, confirm). Buying stays last for new pages: 28 guides and none in the Search Console top 10.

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
| 10 | Turn Search Console figures into page priorities | A31, A40, A41 | snapshot 10 Dec used: click queue (A40, A41); plan reorder towards karat meaning and unit pages, head term rule (A31, 11 Dec); API still 403 |
| 11 | Head-term rule: country pages own "gold price today" for their country (CEO decision 22); 8 countries mapped; hub table names countries | A31 (rule, hub), A41 (titles, done), A32 (bodies, due 18 Dec) | rule and hub done 12 Dec; bodies open |
| 13 | Single-rate capitals and buying guides: Doha and Muscat rate pages folded into /qar/ and /omr/ (A32 sections); Singapore buying guide price targeting reverted before the 14 Dec deploy | A31 (rule), A32 (QAR, OMR sections), A41 (rule) | done 14 Dec; sections due 18 Dec |
| 14 | Query by page data: latest.json gets "shared_queries_28d" (queries shown with 2+ of our URLs) and "page_top_queries_28d" (top 8 queries of the top 40 pages) from the next pull; used for the 17 Dec decisions (Saudi and Dubai guides vs /sar/ and /aed/, 916 and 21K guide titles) | A31 (tools/gsc_pull.py), A20 (map), A40 | live from the 15 Dec pulls |
| 12 | Price history family: one owner per query before the January "gold price 2026" searches; history page linked from every price chart | A31 (rule, chart link, cluster code), A27 (yearly table as a section, Gold in 2026), A03 (history page) | rule and links done 13 Dec; A27 scopes added to both tasks |

Done: clusters in the build and first plan sweep (A31, 8 Dec); pillars gold-karats-explained, gold-weight-units-around-the-world, what-moves-the-gold-price (A03, 9 Dec); pillar body links (A19, 9 Dec); cluster classifier fixed and second plan sweep, 8 lines skipped and 5 scoped (A31, 9 Dec); keyword map and queues (A20, 9 Dec); third sweep against live pages, 3 skipped and 6 scoped (A31, 9 Dec); BAJUS 2026 rate history page live in the country cluster (A27, A31, 9 Dec); NPR country section (A31, 9 Dec); cluster hub design and first 2 hubs (A31, 9 Dec); travel cluster split, declare guide queued as its pillar, hub "By country" list fixed for in-instalments and in-an-ira slugs (A31, 10 Dec). Fourth plan sweep: 6 owner scopes on unwritten lines (Lagos vs live Nigeria buying guide, Jeddah and Riyadh vs live Saudi buying guide and SAR page, why prices differ vs is-gold-cheaper-in-dubai, Egyptian gold pound, Thai baht weight) and a cbp.gov US row on the declare pillar (A31, 10 Dec 07:25Z). Nisab today: zakat calculator renders the gold nisab (85 g and 87.48 g) in 20 currencies in its HTML, title and description aimed at "zakat on gold calculator" and "nisab today", page treated as a live page for lastmod and IndexNow (A31, 10 Dec 13:30Z). Fifth sweep, 15 pages of 11 Dec: no cannibalisation; travel pillar live; three hubs live; cleaning guides moved to Storing; CONTENT_PLAN.md top five reordered by Search Console evidence (A31, 11 Dec). Head-term rule per country (decision 22), 8 countries mapped, /gold-price/ table links by country name, Cairo page scoped off the Egypt head term (A31, 12 Dec). Price history family scoped, cluster code files "gold-price-20NN" slugs under How the gold price works, history page linked under every price chart (37 pages), chart guide scoped (A31, 13 Dec).

## Topic clusters and pillars
Defined in build/content_guides.py (TOPICS). A guide joins a cluster by its slug; the first pillar candidate that exists is used. Every unchecked plan slug was checked against TOPICS on 9 December: none falls into "More gold guides".
| Cluster | Pillar | Live pages (10 Dec) |
|---|---|---|
| Gold prices by country and city | /gold-price/ and each /gold-price/<currency>/ | 14 guides + 36 currency pages (hub live) |
| How the gold price works | what-moves-the-gold-price | 7 (gold price history 13 Dec); hub goes live at the next page |
| Hallmarks, testing and fakes | how-to-tell-if-gold-is-real | 8 (hub live 11 Dec) |
| Selling, exchanging and gold loans | how-to-sell-gold-safely | 11 (hub live 11 Dec) |
| Storing, insuring and inheriting | how-to-store-gold-safely (264 impressions, position 42.9; A02 rewrite 19 to 21 Dec) | 6; bank locker guide next in GUIDES_PLAN.md (15 Dec) |
| Investing in gold | how-to-invest-in-gold | 8 (hub live) |
| Jewellery prices and value | how-jewellery-prices-are-calculated | 6 |
| Karats and purity | gold-karats-explained | 8 + 7 karat price pages (hub live 11 Dec); 585 and 9K next in CONTENT_PLAN.md |
| Gold units and weights | gold-weight-units-around-the-world | 4 (thinnest cluster; December focus for new pages, 15 Dec) |
| Zakat and Islamic rules | zakat-on-gold-explained (topic); /tools/zakat-on-gold-calculator/ owns "nisab today" and "nisab value" with a dated 20-currency table (10 Dec) | 5 + mithqal-to-grams planned |
| Buying gold | how-to-buy-physical-gold | 25 (hub live); largest cluster with no page in the Search Console top 10, so no buying page goes ahead of a karat, unit or zakat page |
| Travelling with gold (split 10 Dec) | how-to-declare-gold-at-customs (live 11 Dec, pillar) | 5 live + 3 planned (vat refund, relocating, buying during travel) |

## Rules against cannibalisation (every writer and A20)
- "Gold price in <country>" and "gold price per gram <country>" belong to /gold-price/<currency>/. No separate "gold price in <country> explained" guides: that content goes into the currency page.
- "<karat> gold price per gram" belongs to /gold-price/<karat>/.
- A city page targets the city ("gold rate in Doha today"), never the country query, unless the city page is the only page for that country.
- One page per query across CONTENT_PLAN.md and GUIDES_PLAN.md. Before adding a plan line, check build/articles/, both plans and the price page titles.
- Fix overlap by merging into the stronger page, never by publishing two thin pages.
- A city page needs distinct local facts (markets by name, local units, local rules). Abu Dhabi and Sharjah pass (1,270+ words each, souks and VAT refund facts); no further UAE city pages unless they add facts of that kind.
- Karat info pages (10k-gold-worth, 9k-gold-explained, what-is-585-gold, 21k-gold-explained) own the meaning and "is it real" queries; "<karat> gold price per gram" stays on /gold-price/<karat>/. Info pages link to the price page, never repeat its per gram table.
- Small single-rate markets (Qatar, Oman, Kuwait, Bahrain, Singapore, Hong Kong): the currency page owns the capital's rate query too ("gold rate in Doha today" goes to /gold-price/qar/, with a section on the capital and its souq). No city rate page there (A31, 14 Dec, replaces the 9 Dec Qatar line). A later buying guide is allowed only with buying intent.
- A city page in a market that already has a live country buying guide (Nigeria, Saudi Arabia, Malaysia, Dubai) is written only with named local markets and sourced facts the buying guide and currency page lack; buying steps, VAT, karats, tests and scams stay on the buying guide (A31, 10 Dec).
- A unit or coin page (baht weight, sovereign, Egyptian gold pound, tola bar) owns the weight, purity and conversion; a country buying guide gives it one line and a link.
- Travelling with gold (split 10 Dec, A31): customs, declaring, allowance, bringing, airport, vat-refund and relocating slugs belong to this cluster, ahead of Buying and Storing. Each country allowance page owns "how much gold can I bring to <country>" and its figures; how-to-declare-gold-at-customs (pillar once live) owns "declare gold at airport" and carries only a one-row-per-country summary that links to them. dubai-gold-vat-refund owns the tourist refund; how-to-buy-gold-in-dubai owns buying in Dubai and links to both. No new "bringing gold to <country>" page without an official customs source for that country.
- Where a rate is national (BAJUS in Bangladesh, the UAE daily rates, Saudi and Qatar), the currency page owns the national rate query and city pages link up to it.
- Pages about a national rate body (BAJUS, FENEGOSIDA, IBJA) belong to "Gold prices by country and city" whatever other word the slug has; build/content_guides.py checks _FIRST before the cluster order.
- "Nisab today", "nisab value <year>" and "nisab in <currency>" belong to /tools/zakat-on-gold-calculator/ (its dated 20-currency table). The pillar zakat-on-gold-explained owns the rules (85 vs 87.48 g, jewellery, hawl) and links to the calculator for the value; zakat-on-silver owns the silver nisab rules. No per-currency nisab pages (A31, 10 Dec).
- Head terms (CEO decision 22, A31 12 Dec; replaces the 11 Dec rule): each /gold-price/<currency>/ page owns "gold price today", "gold rate today", "gold price for today" for its country, because Google sends the generic searches to the searcher's country page (Search Console page filter, 11 Dec). /gold-price/ owns "gold price by country" and "in all currencies" and names countries in its table links; the home page is the brand and world page and is not rewritten towards country or "rate today" wording. No guide targets "gold price today in <country>". Wording, units and karats per country: ops/data/keywords.md, "Head-term rule".
- Melt value tables: /tools/gold-value-calculator/ owns "how much is my gold worth" and "gold value per gram"; scrap-gold-explained owns "scrap gold price"; /gold-price/<karat>/ owns "<karat> gold price per gram". Country selling and buying guides keep only a labelled example table and link the price page and the calculator (checked on the PHP, Egypt, UK and USA guides, 11 Dec).
- Price history (A31, 13 Dec): /guides/gold-price-history-explained/ owns "gold price history", "gold price by year", "gold price in <year>" before 2026 and the 1971 and 1980 questions (USD per ounce). A27's yearly per gram table in 7 currencies becomes a section of that page, not a page of its own. /guides/gold-price-2026/ (A27, 2 Jan) owns "gold price 2026" and "gold in 2026" and shows 2026 only. /guides/bajus-gold-price-history/ owns every BAJUS change. "Gold rate history in <country>" stays on /gold-price/<code>/ (its chart and recent closes). how-to-read-a-gold-price-chart (planned) owns chart reading; the history page keeps a four-point checklist only.
- Karat info pages with "Price Today" in the title (what-is-916-gold, 21k-gold-explained, A41 10 Dec) and labelled example value tables: kept for now because both outrank their karat price pages (21K guide 23.8 vs /gold-price/21k/ 34.0; 916 guide 37.7 vs /gold-price/22k/ 62.6). Decision after the 17 Dec read: if a page filter shows "21k gold price" or "916 gold price" split between the two pages, the price wording leaves the guide title and the guide links the price page in its first paragraph. No other info page adds "price today".
- Country buying, selling and travel guides (A31, 14 Dec, after A41 row 78): no "price today" or "rate today" in title, H1, H2 or description, no per gram table by purity and no "gold price per gram today" FAQ. One dated sentence that helps the reader check a quote, linked to the country page with "gold price in <country> today", is allowed. Applies to every agent, A41 included. Older exceptions (Saudi "21K Rate", Dubai "Rate per Gram") stay until the 17 Dec read because the Saudi guide (12.2) outranks /gold-price/sar/ (26.9); decide then from the page filter.
- Local "near me" and city queries outside our city list (top query 28 days: "gold price today near tucson az", 1,133 impressions at 8.0, 15 Dec): no city or "near me" page for them. A city page without local facts is a doorway page. The country page answers with how to check a local dealer's quote against the live price; a city page needs named markets, local rules and sources first (A31, 15 Dec).
- Country tax pages (A31, 16 Dec, shared_queries_28d of 00:12Z): the country tax guide owns "is gold tax free <country>", "do you pay tax on gold", "is gold taxable" and every capital gains form; the country buying guide owns only purchase-side tax ("buy gold tax free", "is buying gold tax free", VAT on purchase) and links the tax guide for gains; the selling guide gives one line and a link. UK first: tax guide owns, buying guide's CGT detail moved there. Bare world forms ("tax on gold", "capital gains tax on gold", "tax on selling gold", about 20 impressions at 70 to 90) get no world page: rules differ by country, so each country guide keeps its country in title and H1. Revisit only at 100+ impressions in 28 days and with sourced rules for at least 8 countries.
- Saudi and Dubai guides vs /sar/ and /aed/ (17 Dec read, done 16 Dec): no shared query. The Saudi guide ranks for VAT (7.7 to 9.3) and keeps VAT, buying and marks; "21K Rate" taken out of its title; rate queries stay on /sar/ and /21k/. Dubai guide (19 at 13.2) vs /aed/ (74 at 62.9): too little data; its "Rate per Gram" title stays until a shared row or 100 impressions, then the same test.
- Care guides (cleaning jewellery, coins and bars) belong to Storing (care of gold you own), not Jewellery prices (A31, 11 Dec).
- Every currency page stays indexed but must carry real local facts. Order of effort: national-rate markets and USD first, then short sourced blocks for low-demand markets. No new currency pages until the 29 template pages are fixed.

## Hub design (decided 2026-12-09, A31; built in build/content_guides.py, HUBS)
- Each cluster gets a collection page at /guides/topics/<slug>/ once it has 8 guides (HUB_MIN). Smaller clusters stay as a section on /guides/ only, so no thin hubs are published. Live: buying-gold, gold-prices-by-country (9 Dec), investing-in-gold (10 Dec), karats-and-purity, hallmarks-and-testing, selling-gold (11 Dec). Next to qualify: jewellery and storing (6 each), travel (5), market (6), zakat (5), units (4).
- Hub content: "Start here" pillar link, cards with each guide's description (newest first), split into "Guides by subject" and "By country and city" when the cluster has local pages, chips to the other topics, CollectionPage schema, breadcrumb.
- Guides in a hub cluster carry the breadcrumb Home > Guides > <cluster> > <guide> (visible and BreadcrumbList). Guide lastmod is unchanged by this.
- /guides/ shows the pillar plus at most 24 newest guides per cluster (HUB_CAP) and links "All N guides on <topic>" to the hub. With 11 clusters /guides/ stays under about 300 links whatever the guide count; every guide stays within 3 clicks of the homepage (home, /guides/, hub).
- Hubs never compete with pillars: hub titles are "<topic>: all guides" collection titles; the pillar owns the topic query. Hubs are not keyword targets in ops/data/keywords.md.
- Hub slugs are fixed in HUBS; never rename one once live (no redirect chains). "travelling-with-gold" is in HUBS since 10 Dec and goes live by itself at 8 guides.
- Owners: A31 design and HUBS meta; A19 links the hubs from pillars where natural; A34 checks depth and link counts per run; writers do nothing extra (a guide joins its hub through its slug).
