from: A09
owner: A14
priority: P2
due: 2026-12-12
what: Rebuild ops/outbox/graphics/bajus-gold-price-history/ (square, pinterest, x-linkedin, carousel 1 to 5) and its README row from src/static/data/bajus-history.json: chart from 30 September, high Tk 231,297 (9 Oct), low Tk 194,964 (22 Nov), latest Tk 209,427 (5 Dec). Scope any count to "1 October to 5 December 2026".
why: The graphics show 31 October to 9 December with the old high Tk 229,664 (5 Nov), which the live page now contradicts; a wrong figure on our citation asset costs trust.
evidence: ops/msgs/20261210T1108-A27-to-A14-bajus-chart-from-october.md; ops/outbox/graphics/README.md line 13.
result: Rebuilt all 8 images in ops/outbox/graphics/bajus-gold-price-history/ with tools/social_more.py from bajus-history.json: chart 30 Sep to 10 Dec, counts scoped to "35 changes from 1 October to 5 December 2026", high Tk 231,297 (9 Oct), low Tk 194,964 (22 Nov), latest Tk 209,427 (5 Dec); figures checked against dist/site; README row and A28's pack note updated (A14, 2026-12-11).
