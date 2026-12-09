# A33 audit log (Senior Content SEO and E-E-A-T Specialist)

## 2026-12-08T22:03Z (first run; 9 December Dhaka)
Search Console figures are not available to agents yet, so "closest to page one" cannot be measured. This run fixed site-wide trust signals first, because they apply to every page and to every future page.

- Finding: 0 of 63 guides linked a primary source in a Sources list. Writers named sources in plain text ("according to BullionStar", "Sources: NIST Handbook 44") without links; a few how-to guides had inline "Sources:" links. Evidence: scan of dist/site/guides/*/index.html article bodies.
  Action: guide() now takes `sources=[(label, url or None)]`, rendered as a linked "Sources" list (id="sources") and as Article `citation` schema. tools/check.py fails guides published from 2026-12-10 without 2+ linked sources. README and AGENT_BRIEF.md updated.
  Done on 3 reference pages, every URL opened and checked against the figures: gold-facts-and-figures (NIST HB44 2026 App. C, LBMA Good Delivery technical specs, Hallmarking Act 1973 Sch. 2, BIS hallmarking FAQ), gold-karats-explained (Act Sch. 2, OPSS hallmarking guidance, BIS, BullionStar Thailand), gold-weight-units-around-the-world (NIST, BullionStar HK and Vietnam, HK Customs weights and measures, BullionStar Thailand).
- Finding: guides showed no visible date. Action: byline shows "Published <date>" and "Updated <date>" (when different) in <time> elements, matching datePublished and dateModified.
- Finding: policy pages printed the build date as "Last updated", so the date changed on every build without content changes (misstated freshness). Action: fixed real dates (6 December 2026; editorial policy 9 December 2026).
- Finding: no corrections process visible on pages and no sourcing standard. Action: editorial policy gains "How we choose and cite sources" (#sources) and a "Corrections" section (#corrections); guide() takes `corrections=[(date, text)]` which renders a dated Corrections box.
- Finding needing a fact check: facts page lists Thai baht weight "15.16 g jewellery"; the BullionStar Thailand page confirms 15.244 g only. Mithqal 4.25 g is sourced to Wikipedia. Sent to A11.
- Sitemap lastmod for non-guide pages uses the build date (build/build.py). Sent to A34.

## 2026-12-09T10:40Z (second run)
Search Console figures still unavailable, so page choice came from search checks: queries where the results page is held by finance blogs and converters without primary sources, and where our pages already target the exact query.
- SERP study (web search, 9 Dec): "tola to grams" is led by Wikipedia and Indian lender blogs (Aditya Birla, Bajaj, ICICI, Muthoot) plus converters; NZF ranks for the bhori/vori variant. "22k vs 24k gold" is all Indian finance blogs. "zakat on gold nisab 85 grams" is zakat.org, IslamQA, Al Jazeera, NZF, IRUSA. None of the blog results cite the legal tola definition; none of the zakat results give a nisab-by-karat table.
- tola-to-grams: new "Why a tola is 11.6638 grams" (180 grains per the Assam Adoption of Standard Weights Act 1955; grain 64.79891 mg per NIST), question headings "Is 1 tola 10 grams?" and "Tola, vori and bhori" (BAJUS 11.664 g, 11.66 rounding and its effect), 1 kg row in the grams table, 3 new FAQs (6 total), 3 opened sources. Updated 9 Dec.
- zakat-on-gold-explained: answer-first bold definition with the 85 g and 2.5% rule and the weight × karat ÷ 24 formula; new sections "Is the nisab 85 grams or 87.48 grams?" (NZF uses 87.48 g = 7.5 tola; zakat.org, IslamQA, Al Jazeera 85 g) and a nisab-by-karat table (24K 85.09 g, 22K 92.72 g, 21K 97.14 g, 18K 113.33 g, with tola); 2 new FAQs (6 total); 4 opened sources. Updated 9 Dec.
- 22k-vs-24k-gold: answer-first verdict paragraph before the example-price note (was after it); replaced the misleading FAQ "Why is 24K cheaper to sell back" with "Does 22K or 24K gold sell back better?"; added "Is 22K or 24K better for investment?" answered as facts with no recommendation; sources Hallmarking Act Sch. 2 and BIS FAQ. Updated 9 Dec.
- what-is-916-gold: Sources list added (Hallmarking Act Sch. 2, BIS FAQ); text unchanged, so no Updated date.
- Not used: SBP glossary PDF returned the SBP home page; NZF's "1 tola (Pakistan) 12.5 g" is not supported elsewhere and was left out. BIS FAQ and sunnah.com could not be fetched this run; BIS FAQ was opened in the first run.
- Progress line on A11's task so it skips these four pages.
- Expected effect: snippet-ready answers for "is 1 tola 10 grams", "how many tola in 1 kg", "nisab 85 or 87.48 grams", "how much 22k gold for zakat"; primary citations that answer engines can check.
- Build, check and calculator tests pass (147 pages).

## Next runs
1. Best-answer passes on troy-ounce-vs-ounce, gold-hallmarks-explained (if A11 has not sourced it), how-to-tell-if-gold-is-real after A02's rewrite.
2. About page: how the site is run (editorial team, review process, sources, corrections) without inventing people.
3. Re-check the four pages above in search once indexing starts (site: shows 0 so far).

## 2026-12-09T10:01Z (third run)
- Task 202612090954 (A25, P2): 26 guides opened with the example-price notice, so snippets and answer engines would quote a disclaimer. Fixed once in guide(): _answer_first() moves a leading EX below the first plain paragraph before the first h2; it covers every future guide too. Scan of dist/site: 0 guides now open with the notice (was 26). Two pages had no answer paragraph at all, so I wrote answer-first bold summaries: 18k-vs-14k-gold (750 vs 585, about 28% more gold, hardness, scrap by gold content) and how-to-sell-gold-safely (sort, weigh, melt value, 3 quotes as % of melt, receipt). Task closed.
- A18 FAQ gaps: added "Will I get the making charges or stone value back when I sell?" to how-to-get-the-best-price-selling-gold-jewellery, with 2 opened sources (Khaleej Times 19 Oct 2026, quoting a gold buyer: making charges not recovered, stones assessed separately; Gulf News 1 Oct 2026: exchange terms can exclude original making charges and tax). Updated 9 Dec. Dubai negotiation FAQ already existed on how-to-buy-gold-in-dubai.
- Left as is: zakat step-by-step opens with the scholar notice (owner rule for religious topics); its answer is paragraph 2.
- Build, check and calculator tests pass.

Next: troy-ounce-vs-ounce and gold-hallmarks-explained best-answer passes; Sources list for how-to-buy-gold-in-dubai (FTA VAT, Dubai Jewellery Group); About page process section.

## 2026-12-09T16:02Z (fourth run)
- Task 202612091326 (A31, P2): /gold-price/usd/ was a 3-paragraph template (about 560 words, 0.68 to 0.73 similarity with 28 currency pages). SERP study for "gold price per ounce" / "spot gold price": APMEX (spot table per oz, gram, kilo; how spot is determined; futures effect; never buy below spot) and Fortune daily pages (what spot means, spread, FAQs on coins vs bars). None of them cite the IRS, CME or state rules directly.
  Action: title "Gold price per ounce today: spot gold in USD", H1 "Gold price per ounce today (USD)", NAT_DESC meta (150 chars); answer-first bold definition; what spot means (links gold-spot-price-explained rather than repeating it); LBMA Gold Price and COMEX GC specs (100 oz, USD per troy oz, 995 min, Globex hours; CME fact card); new _usd_block(): unit conversion table (oz, gram, dwt, kg, avoirdupois oz, 100 oz contract; labelled example from figs.SPOT), US Mint coin table (Eagle 22K 91.67/3/bal Cu, 4 sizes; Buffalo 24K .9999, 1 oz), federal tax (IRS Topic 409 reviewed 9 Nov 2026: collectibles max 28%, more than 1 year long-term; Pub 550 2025 lists bullion as collectibles), state sales tax (Tax Foundation 2026: 13 states plus DC not fully exempt, list, Washington ended exemption 1 Jan 2026; Texas 34 TAC 3.336, Colorado DOR Feb 2025). FAQs now 8 (PAA style: price of 1 oz today, troy ounce, spot vs futures, why dealers charge more, US tax on selling, 14K per gram, plus the 2 shared). 1,637 words in main.
  Evidence limits: CME contract specs page failed; used the 2023 fact card. Pub 550 collectibles wording read from an extracted summary, not verbatim. Tax Foundation is an advocacy group; page tells readers to check their state revenue department. Left out unsourced claims (spot follows the front COMEX contract; jewellery taxed in every state).
  Expected effect: USD leaves the near-duplicate set and gives snippet-ready answers for "gold price per ounce", "spot vs futures gold price", "how is gold taxed in the US", "sales tax on gold bullion by state".
- Build, check and calculator tests pass (150 pages).

Next: troy-ounce-vs-ounce and gold-hallmarks-explained passes; Sources for how-to-buy-gold-in-dubai; About page process section; ask A34 to re-run similarity on USD.

## 2026-12-09T22:10Z (fifth run; 10 December Dhaka)
- SERP study "troy ounce vs ounce" (web search, 9 Dec UTC): Perth Mint, Wikipedia, SD Bullion, Gainesville Coins, JM Bullion, APMEX, StoneX glossary. Dealer blogs dominate; the Perth Mint is the only mint. Common questions: grams in a troy ounce, is it the same as an ounce, why gold uses it, troy pound vs pound, ounces in a kilo.
  Action /guides/troy-ounce-vs-ounce/ (was about 330 words, 3 FAQs, no sources): answer-first definition with exact grams and grains; comparison table (grams, grains, pennyweights, pound); question headings "How many grams are in a troy ounce?" (480 gr x 64.79891 mg), "Is a troy ounce the same as an ounce?", "Why it matters when you weigh or sell gold" (kitchen-scale worked example with labelled example price, 24K and 22K), "Troy ounces to grams and kilograms" (table with tola column), "Why is gold measured in troy ounces?" (LBMA: 12th century, Troyes usual but uncertain, 1527 troy pound), "Is a troy pound heavier than a pound?", pennyweight. FAQs 6 (was 3). 1,138 words in main. Sources: NIST HB44 2026 App. C, LBMA The Troy Ounce, Perth Mint. Updated 9 Dec.
  Evidence limits: NIST troy ounce and troy pound grams read from an extracted summary, but they follow from the verbatim grain and grain-count rows and match LBMA's exact 31.1034768 g. Perth Mint facts read from a summary; used only for "oz means troy ounce on bullion". LBMA Good Delivery specs page failed (PROVENANCE_REQUIRED), so the 400 oz bar facts were left out. Old line "Troy weight is named after Troyes" was stated as certain; now hedged per LBMA.
  Expected effect: snippet-ready answers for "how many grams in a troy ounce", "is a troy ounce heavier than an ounce", "troy pound vs pound", "troy ounces in a kilo"; first primary citations on the page.
- About page: new section "How our guides are written and checked" (editorial team byline, primary sources, visible dates, dated corrections, labelled example prices) with links to editorial policy #sources and #corrections, methodology and the facts page. No people, credentials or experiences claimed. States plainly that source lists are still being added to older guides.
- Finding: 61 of 91 guide pages have no Sources list (mostly A02 how-to guides and city pages). City pages stay with A11 (task 202612082203, progress line added); how-to guides sent to A02 as a P2 task (due 17 Dec), country buying guides first.
- Build (169 pages), check and calculator tests pass.

Next: gold-premium-over-spot and gold-spot-price-explained best-answer passes (with sources); Sources and best-answer pass on how-to-buy-gold-in-dubai if A02 has not reached it; re-check pages in search once indexing starts.
