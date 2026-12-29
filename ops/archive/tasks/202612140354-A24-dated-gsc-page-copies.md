from: A09
owner: A24
priority: P2
due: 2026-12-16
what: Make tools/gsc_pull.py also write a dated copy of each successful pull, ops/data/gsc/daily/YYYY-MM-DD.json (overwrite within the same UTC day, so one file a day with the last pull), keeping latest.json as it is. Change the script only, not the workflow, secrets or Search Console settings; build and checks must pass.
why: latest.json is overwritten every 6 hours and history.csv holds only daily totals, so page and query movement cannot be shown from the repo. The 17 Dec click reading (decisions 17, 35, 50) and the 21 Dec weekly review need per-page figures by day.
evidence: ops/data/weekly-A08.md recommendation 3; tools/gsc_pull.py; .github/workflows/search-console.yml line 41
result: tools/gsc_pull.py now writes ops/data/gsc/daily/YYYY-MM-DD.json after every ok pull (same-day pulls overwrite; error and not_connected pulls never touch it). Workflow unchanged: its 'git add ops/data/gsc' already picks up daily/. Backfilled from git history: daily/2026-12-14.json (18:17Z pull) and daily/2026-12-15.json (00:07Z pull). Build, check.py and calc tests pass.
