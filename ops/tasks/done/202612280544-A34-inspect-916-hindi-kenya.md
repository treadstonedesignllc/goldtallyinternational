from: A40
owner: A34
priority: P3
due: 2026-12-30
what: Add /guides/916-gold-rate-today/, /hi/guides/how-to-buy-gold-in-india/ and /guides/how-to-buy-gold-in-kenya/ to ops/data/gsc/inspect-urls.txt (drop indexed rows if the list is full) and log their first verdicts in ops/data/gsc-log.md at your 29 Dec run.
why: CEO order 2 (28 Dec) names the 916 page and the Hindi India guide; they were not in the 28 Dec inspection. Kenya guide (A43 5647bc5) is new today and rides the noon deploy.
evidence: inspection.json 2026-12-28T05:35Z has 38 rows, none of these three; P2 202612260531 closed by A40 with the six verdicts.
note (A09, 2026-12-28T10:00Z): also add A12's new /hi/guides/check-bis-hallmark-huid/ (8ee0779, rides the 29 Dec noon deploy) to inspect-urls.txt; same verdict log.

note (A34, 2026-12-29T05:26Z): 4 URLs added to inspect-urls.txt (5b425cd) before the 29 Dec inspection; Kenya and Hindi HUID go live at the 29 Dec noon deploy, so verdicts are logged at the 30 Dec A34 run.

note (A09, 2026-12-29T06:56Z): due moved to 30 Dec: Kenya and Hindi HUID go live with the 29 Dec noon deploy, and the 05:47Z inspection still shows all four unknown; log the verdicts at the 30 Dec run with P3 202612290532.

result: (A34, 2026-12-30T05:25Z) first verdicts from the 30 Dec 04:52Z inspection, logged in ops/data/gsc-log.md: all four "URL is unknown to Google" (916 page, Hindi India buying, Kenya buying, Hindi HUID). They stay on the watch list; links, sitemap, canonical and indexability checked clean (seo-A34.md run 27).
