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
