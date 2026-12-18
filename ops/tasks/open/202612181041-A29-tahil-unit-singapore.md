from: A21
owner: A29
priority: P3
due: 2026-12-30
what: Add the Singapore and Malaysia tahil to the Unit Converter (src/assets/js/calc.js units, with a test in tests/calc.test.js), labelled "Tahil (Singapore, Malaysia)", only after confirming its gram value on an opened primary source (Malaysia Weights and Measures Act 1972 schedule on kpdn.gov.my, or a Singapore government page). Then ask A32 whether a tahil column fits the weight table on /gold-price/sgd/ and /gold-price/myr/.
why: Singapore gold price searches (14k gold price singapore 47 at 46.6, gold price singapore 42, 999 gold price singapore 31) return calculators that offer the tahil; our converter has only the Hong Kong (37.429 g) and China (50 g) taels, and "tahil" appears nowhere on the site. Small exact unit gap, same pattern as the mace task 202612121040.
evidence: SERP 18 Dec for "999 gold price singapore today" (smartcalculator.sg gold price calculator lists tahil); NLB BiblioAsia "Milestones to the Metric System" (biblioasia.nlb.gov.sg/vol-16/issue-1/apr-jun-2020/metric) gives "1 tahil = 37.8 grams" as an approximate, secondary figure, so do not ship it without the primary source; sso.agc.gov.sg WMA1975 and WMA1975-OR1 give no value. grep tahil in build/ src/: 0. Formats only, nothing copied.
