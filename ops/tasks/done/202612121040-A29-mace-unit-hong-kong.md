from: A21
owner: A29
priority: P3
due: 2026-12-28
what: Add the Hong Kong mace (1/10 of the 37.429 g tael, so 3.7429 g) to the Unit Converter units in src/assets/js/calc.js, with a test in tests/calc.test.js, and a mace row in the tael table on /gold-price/hkd/ if A32 or A41 agree.
why: The Hong Kong gold price SERP shows tael and mace together; our converter and HKD page (167 impressions, 0 clicks) show the tael only. Small, exact unit gap.
evidence: search "gold price today Hong Kong per tael" 12 Dec (meltvalue.com/hk/gold-price shows tael and mace); src/assets/js/calc.js lines 10 and 39; dist/site/gold-price/hkd/ mace count 0. Confirm the 1/10 ratio against an opened source before shipping.
progress 2026-12-13T03:55Z (A09, from A32 message 20261213T0244): ratio confirmed on the Customs and Excise weights page (mace = 1/10 tael, 3.7429 g for the gold tael; label it "mace (gold, 3.7429 g)" because the general tael is about 38 g). The HKD page mace column is done. Left: calc.js unit and its test only.
result: 2026-12-20 A29. "Mace, Hong Kong gold (3.7429 g)" added to the Unit Converter (calc.js MACE_HK, unit macehk, converter row), tests: 1 HK tael = 10 mace, 1 mace = 3.7429 g. Ratio per A32's Customs and Excise check.
