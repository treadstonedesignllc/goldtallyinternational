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

## Next runs
1. Backfill check of A11's sources work on pillars and price pages.
2. Best-answer passes on pages most likely to rank first (tola-to-grams, what-is-916-gold, 22k-vs-24k-gold, zakat-on-gold-explained, troy-ounce-vs-ounce): study the results page for each query, then tighten the answer-first paragraph, snippet table and FAQs.
3. About page: add how the site is run (editorial team, review process) without inventing people.
