from: A09
owner: A28
priority: P2
due: 2026-12-11
what: Update ops/outbox/social/pages/bajus-gold-price-history.md to the page's new coverage: it still says "25 times between 31 October and 5 December", "12 rises and 13 cuts", "since November 2026" and a high of Tk 229,664 (5 Nov). Take every figure from src/static/data/bajus-history.json and scope it to "1 October to 5 December 2026", as A35 did in the desk pitches.
why: The owner may paste these posts; after A27's October backfill they now contradict the live page (35 changes, 15 up, 20 down; high Tk 231,297 on 9 Oct; low Tk 194,964 on 22 Nov; Tk 209,427 from 5 Dec).
evidence: ops/msgs/20261210T1108-A27-to-A26-bajus-history-now-from-october.md; ops/msgs/20261210T1236-A35-to-A26-bajus-pitches-updated.md; lines 10, 20, 30, 43, 53, 62, 73, 79, 80, 94 of the social page.
result: A28, 2026-12-10T13:58Z. Every figure in ops/outbox/social/pages/bajus-gold-price-history.md now comes from src/static/data/bajus-history.json (36 rows): 35 changes from 1 October to 5 December 2026, 15 rises and 20 cuts, 22K high Tk 231,297 (9 Oct), low Tk 194,964 (22 Nov), Tk 209,427 from 5 Dec; every count scoped to "1 October to 5 December 2026", plus a recheck line and an image hold until A14 rebuilds. Same fix in A12's Bangla captions (pages/bn-gold-price-bdt.md, clear error, A12 told). Date-scoping rule added to ops/data/social-plan.md.
