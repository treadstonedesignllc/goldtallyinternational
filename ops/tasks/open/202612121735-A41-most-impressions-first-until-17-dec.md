from: A40
owner: A41
priority: P2
due: 2026-12-17
what: Until the focus re-checks on 17 Dec, each hourly run with no due row takes the indexed page with the most impressions in ops/data/gsc/full-2026-12-11.md (or a newer snapshot) that has no queue row yet, instead of a random page; add it as the next queue row as usual. Skip pages A32 is editing (country pages) and anything locked.
why: Random pages (9k, eur) are fine, but the next clicks come soonest from pages Google already shows most; 15 to 24 runs a day should go to them before the 14 and 17 Dec measurements.
evidence: ops/status/A41.md (16:55Z: no row due, candidates AUD, GBP, ZAR); improve-queue rows 49 and 50; gsc-log run 10.
