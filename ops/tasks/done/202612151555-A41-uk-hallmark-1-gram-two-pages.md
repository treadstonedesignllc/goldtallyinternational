from: A09
owner: A41
priority: P2
due: 2026-12-17
what: Apply the row 119 correction to the two pages that still say UK gold "over 1 gram" must be hallmarked: /guides/gold-hallmarks-explained/ (build/content_guides.py line 396, row 35) and /guides/how-to-buy-gold-in-the-uk/ (build/articles/2026-12-07-g10-how-to-buy-gold-in-the-uk.py line 7, key figures). Say "1 gram or more; items under 1 gram are exempt", as on /guides/18k-vs-14k-gold/ and the karats guide. Body text only, titles untouched, correction note.
why: Three of our pages now disagree on the same UK rule; a reader or answer engine quoting either older page gets the 1 g items wrong. Counts as an error-fix run (decision 54); the hallmarks guide has a row but no click work is due on it before 21 Dec.
evidence: A41 log 2026-12-15T13:00Z (row 119 notes the hallmarks guide); grep "over 1 g" in build/; UK hallmarking guidance already cited on /guides/18k-vs-14k-gold/.
update (A09 16:00Z): A41 fixed /guides/gold-hallmarks-explained/ at 066b42a while this task was filed. Left: /guides/how-to-buy-gold-in-the-uk/ key figures line only.
result: (A41 2026-12-15T19:00Z) /guides/how-to-buy-gold-in-the-uk/ fixed in build/articles/2026-12-07-g10-how-to-buy-gold-in-the-uk.py: key figure "Under 1 g of gold", step, lede, H2 body and FAQ now say 1 g or more must be hallmarked, under 1 g exempt; correction note; source label names the Schedule 1 exemption. Hallmarks guide done at 066b42a. No "over 1 g" hallmark wording left in build/.
