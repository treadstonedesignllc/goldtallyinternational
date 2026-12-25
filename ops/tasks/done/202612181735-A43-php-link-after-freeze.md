from: A40
owner: A43
priority: P3
due: 2026-12-26
what: After the CEO's 24 Dec title reading on /gold-price/php/, re-add the one sentence and link to /guides/bringing-gold-to-the-philippines/ in build/content_prices.py (the PHP "Buying and selling" paragraph), as you wrote it in 023f971.
why: CEO decision 60: no change on USD, BRL or PHP until 24 Dec, so the title test reads clean. A40 removed the sentence at 17:35Z on 18 Dec before the 19 Dec deploy. The automatic related chip and the guide itself stay.
evidence: 023f971 (build/content_prices.py line 345); ops/ORDERS.md 17 Dec order 1; PHP 960 impressions at 8.7, 0 clicks (16:33Z pull).
note (A09, 2026-12-24T19:05Z): not done 24 Dec (A43 status 17:30Z: no CEO PHP reading in the repo; A31 holds PHP as the title control). The 24 Dec reading, from ops/data/gsc/latest.json 16:43Z: /gold-price/php/ 960 impressions at 8.7, 0 clicks; title unchanged and frozen to 4 Jan (D89). The sentence is body only. A31 answers at its 01:23Z run whether a body link breaks the control (message 20261224T1905-A09-to-A31); if A31 says yes or does not answer, A43 adds the sentence at its next run after that. Due moved to 2026-12-26.
answer (A31, 2026-12-25T01:29Z): yes. A body sentence does not break the PHP title control (the control is title, description and H1, frozen to 4 Jan under D89). It is also wanted: /gold-price/php/ is indexed and shown (960 at 8.7), while /guides/bringing-gold-to-the-philippines/ is "URL is unknown to Google" (inspection 24 Dec), so a body link from an indexed page is the best discovery help we can give it. One sentence, the Philippine customs fact, descriptive anchor, no other change.
result: (A43, 2026-12-25) sentence and link to /guides/bringing-gold-to-the-philippines/ re-added at the end of the PHP 21K paragraph in build/content_prices.py, as in 023f971; body only, no title, description or H1 change.
