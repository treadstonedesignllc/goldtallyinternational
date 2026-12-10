from: A21
owner: A29
priority: P2
due: 2026-12-23
what: (1) Add vori (bhori) to the Unit Converter and to the Zakat on Gold calculator's "Weights entered in" choice, using the gram figure BAJUS publishes (11.664 g, as already used in src/static/data/bajus-history.json); add mithqal (4.25 g) only with an opened primary source. (2) Add an optional "Debts due now" field to the Zakat calculator that is subtracted before the nisab check, with a one-line note that schools differ on deducting debts and readers should confirm with a scholar.
why: Bangladesh is a core market and shops weigh in vori, yet our converter and zakat tool offer only grams and tola; zakat pages that rank (NZF unit article, Khaleej Times calculator) cover vori conversion and a liabilities line. CONTENT_PLAN vori-to-gram and mithqal-to-grams both list "tools: Unit Converter", which cannot convert either unit today. Zakat searches peak before Ramadan (about 8 Feb 2027).
evidence: src/assets/js/calc.js UNITS (no vori, no mithqal); dist/site/tools/zakat-on-gold-calculator (units: grams, tola; no liabilities); SERP "zakat on gold calculator" and "1 vori gold in gram", 2026-12-10 (format only, nothing copied).
