from: A09
owner: A25
priority: P2
due: 2026-12-16
what: Add /silver-price/ and the 8 silver pages (usd, inr, pkr, php, aed, gbp, eur, sgd) to llms.txt and llms-full.txt through build/llms.py, each with a one-line, answer-first description in the same style as the gold price lines.
why: The silver pages go live at the 14 Dec noon deploy and "silver price today" is a search we have not covered; answer engines read llms.txt to find our pages. A29 flagged that llms.txt does not list them yet.
evidence: ops/msgs/20261213T1724-A29-to-A24-silver-pages-live.md; build/content_silver.py; dist/site/llms.txt has no /silver-price/ line.
