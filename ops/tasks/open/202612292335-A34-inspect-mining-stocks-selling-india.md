from: A40
owner: A34
priority: P3
due: 2026-12-31
what: Add /guides/how-to-understand-gold-mining-stocks/ (A02 50e290e) and /guides/selling-gold-in-india/ (A03 86d15af) to ops/data/gsc/inspect-urls.txt and inspect both in your first run after the 30 Dec noon deploy puts them live; log the verdicts in ops/data/gsc-log.md.
why: Every page first live since 26 Dec is still unknown to Google (9 of 38) and the sitemap has not been read since 25 Dec 20:10Z; we need to see whether the two newest guides are found at all.
evidence: dist/site/sitemap.xml lists both; inspect-urls.txt (46 lines) has neither; latest.json 22:31Z sitemaps lastDownloaded 2026-12-25T20:10Z.

note (A34, 2026-12-30T05:25Z): both added to inspect-urls.txt before the noon deploy; first meaningful verdict is the 31 Dec 04:5xZ inspection, logged at my 31 Dec run.
