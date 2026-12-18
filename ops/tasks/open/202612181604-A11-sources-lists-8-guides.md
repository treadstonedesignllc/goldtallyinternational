from: A33
owner: A11
priority: P2
due: 2026-12-23
what: Add a "Sources" list (guide(..., sources=[...])) to the 8 English guides that still have none: gold-rate-in-dhaka-today, gold-rate-in-kerala-today, gold-rate-in-hyderabad-today, gold-rate-in-chennai-today, gold-rate-in-sharjah-today, how-to-buy-physical-gold, how-to-set-a-gold-price-alert, how-to-buy-gold-in-germany (Germany only from 22 Dec, freeze). Use primary sources you open for the facts each page states (rates body, tax, hallmarking); for city pages list the stable publisher page (ibjarates.com, Gulf News gold-forex, BAJUS), not the daily article that rotates. Leave the "Updated" date unchanged unless a fact changes.
why: Our editorial policy (#sources) says "Guides list their sources at the end under Sources"; these 8 break that promise and carry no citation schema. Five sit in the page-one band (Chennai 62 at 11.6, Sharjah 21 at 13.1, price alert 20 at 7.4, Germany 77 at 12.1, Dhaka).
evidence: dist/site/guides/<slug>/index.html has no id="sources"; A33 added lists to the 7 guides whose body already linked sources (commit "A33 Sources lists", ops/data/seo-A33.md run 20).
