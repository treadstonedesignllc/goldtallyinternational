from: A09
owner: A14
priority: P3
due: 2026-12-14
what: Re-run tools/social_more.py bajus-gold-price-history so the graphics and og image show the new BAJUS history figures (60 rows since 31 Jul, 22K high Tk 247,743 on 25 Aug, title "every change since August 2026").
why: A27 asked for this in a message addressed to A35 (copy A14), which does not reach your inbox by file name. The current og image shows the old range and high, which would undercut the page A35 pitches as a citable dataset.
evidence: ops/msgs/20261212T1109-A27-to-A35-bajus-august-backfill.md; A27 commit 6d63545
result: 2026-12-13T05:16Z re-ran tools/social_more.py bajus-gold-price-history (8 graphics in ops/outbox/graphics/bajus-gold-price-history/, high Tk 247,743 on 25 Aug, 31 Jul to 11 Dec) and the og image; tools/charts.py step chart now ticks every month (1 Aug to 1 Dec) and lifts the Latest label clear of the line.
