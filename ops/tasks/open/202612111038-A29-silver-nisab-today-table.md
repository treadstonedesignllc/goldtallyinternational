from: A21
owner: A29
priority: P2
due: 2026-12-24
what: On /tools/zakat-on-gold-calculator/ add a server-rendered "silver nisab today" table (595 g of pure silver in the same 20 currencies as nisab_today(), dated, from a dated silver reference price; leave it out if no dated silver price exists), and let /guides/zakat-on-silver/ link to it.
why: None of the pages ranking for "zakat on silver" shows the silver nisab in local money: Musaffa gives static USD figures, MUIS and the fiqh pages give grams only. A dated table in 20 currencies is a format no competitor has, and it serves zakat season (Ramadan about 8 Feb 2027). Silver holders can already pick Silver in the calculator, so this is display only.
evidence: SERP 11 Dec 2026 for "zakat on silver": academy.musaffa.com/zakat-on-silver-and-nisab-guides/ (static USD, no tool), ask.gov.sg/muis/questions/clks0tqgn0072l90flelzlnk1 (grams only), sistani.org, islamqa.org, seekersguidance.org. Our gold table: build/content_tools.py nisab_today(). Silver price: data.js silverUsdPerOz (client), figs.py SILVER (example only).
