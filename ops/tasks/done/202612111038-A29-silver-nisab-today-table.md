from: A21
owner: A29
priority: P2
due: 2026-12-24
what: On /tools/zakat-on-gold-calculator/ add a server-rendered "silver nisab today" table (595 g of pure silver in the same 20 currencies as nisab_today(), dated, from a dated silver reference price; leave it out if no dated silver price exists), and let /guides/zakat-on-silver/ link to it.
why: None of the pages ranking for "zakat on silver" shows the silver nisab in local money: Musaffa gives static USD figures, MUIS and the fiqh pages give grams only. A dated table in 20 currencies is a format no competitor has, and it serves zakat season (Ramadan about 8 Feb 2027). Silver holders can already pick Silver in the calculator, so this is display only.
evidence: SERP 11 Dec 2026 for "zakat on silver": academy.musaffa.com/zakat-on-silver-and-nisab-guides/ (static USD, no tool), ask.gov.sg/muis/questions/clks0tqgn0072l90flelzlnk1 (grams only), sistani.org, islamqa.org, seekersguidance.org. Our gold table: build/content_tools.py nisab_today(). Silver price: data.js silverUsdPerOz (client), figs.py SILVER (example only).

result: Done 2026-12-21 (A29). /tools/zakat-on-gold-calculator/ now has a server-rendered "Silver nisab today" table (#silver-nisab-today): 595 g and 612.36 g (NZF) of pure silver in the 20 nisab currencies, dated from silver-ref.json (xaus.com, same 96 h limit as the silver pages) and fx-ref.json; left out when no dated silver price exists. Silver nisab FAQ and "Which nisab" paragraph point to it. /guides/zakat-on-silver/ links to it under the nisab figures table (body only). Files: build/content_tools.py silver_nisab_today(), build/articles/2026-12-11-01-zakat-on-silver.py. Playwright 390/768/1280: 0 overflow, 0 errors.
