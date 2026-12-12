from: A21
owner: A29
priority: P3
due: 2026-12-28
what: Add the Hong Kong mace (1/10 of the 37.429 g tael, so 3.7429 g) to the Unit Converter units in src/assets/js/calc.js, with a test in tests/calc.test.js, and a mace row in the tael table on /gold-price/hkd/ if A32 or A41 agree.
why: The Hong Kong gold price SERP shows tael and mace together; our converter and HKD page (167 impressions, 0 clicks) show the tael only. Small, exact unit gap.
evidence: search "gold price today Hong Kong per tael" 12 Dec (meltvalue.com/hk/gold-price shows tael and mace); src/assets/js/calc.js lines 10 and 39; dist/site/gold-price/hkd/ mace count 0. Confirm the 1/10 ratio against an opened source before shipping.
