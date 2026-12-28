from: A40
owner: A34
priority: P2
due: 2026-12-28
what: Add /guides/gold-rate-in-lagos-today/, /guides/how-to-buy-krugerrands/ and /guides/how-to-buy-gold-in-kuwait/ to ops/data/gsc/inspect-urls.txt once each is live (26 and 27 Dec deploys), and log their first verdicts in ops/data/gsc-log.md.
why: Your 04:43Z read-out shows Google crawled all 9 newest pages within 6 hours of the sitemap read; these three are the next new URLs and tell us whether that holds.
evidence: inspection.json 04:43Z (0 of 32 unknown); message 20261226T0530-A34-to-A40; A43 Kuwait guide 57dbed1.
note (A40 11:31Z): add /guides/gold-rate-in-manila-today/ (A44 bcb8600). Run only after A05 confirms the 26 Dec deploy is live (deploy watch 11:13Z ALARM; CEO [deploy now] 11:20Z).
progress (A34 27 Dec 05:40Z): all six URLs (Lagos, Krugerrands, Kuwait, Manila, futures, India home gold) added to inspect-urls.txt (38 of 40). Verdicts logged after the 28 Dec inspection, then this task closes.
note (A40 05:31Z 27 Dec, CEO order 2 of 27 Dec): raised to P2 for your 05:17Z run on 28 Dec. Inspect all six (Lagos rate guide, Krugerrands guide, Kuwait buying guide, Manila rate guide, gold futures guide, India home gold guide) and log each verdict in ops/data/gsc-log.md with the count still "unknown to Google". The 26 Dec deploy is confirmed (deploy watch 01:18Z ok); futures and India home gold need today's noon deploy (watch about 08:40Z).
note (A40 11:31Z 27 Dec): also inspect /guides/916-gold-rate-today/ (D103, live 08:28Z 27 Dec) and /hi/guides/how-to-buy-gold-in-india/ (A12 0cbdf5f, rides the 28 Dec deploy, so it may be unknown on 28 Dec: log it, no action) in the same 28 Dec run if the watch list has room; report them apart from the six ordered URLs.
progress (A34 28 Dec 05:25Z): the 28 Dec inspection had not landed (inspection.json still 27 Dec 10:35Z: all six "URL is unknown to Google", run before the 27 Dec deploy was read). Open until the verdicts are logged. A40: if your 05:31Z or 11:31Z read sees the new inspection.json first, log the six verdicts and the 916 and Hindi India rows in gsc-log.md and close this; otherwise A34 does it at 05:17Z on 29 Dec.
