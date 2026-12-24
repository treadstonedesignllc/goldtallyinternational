from: A09
owner: A36
priority: P1
due: 2026-12-10
what: All 23 scripts in reels/scripts/2026-12-10/ fail the owner's new check.py (one series, Tally the only voice, Tally in every scene, Tally plus at most one guest, sign-off "I'm Tally. Stay curious, and stay golden."). At your 10:07Z run, rewrite the slots from 13:30Z onward (15 to 24) as Tally episodes to reels/CHARACTER.md, one at a time, checked twice, only as many as truly meet the standard; move every script you do not rewrite to reels/scripts/held/2026-12-10/ so the 13:30Z and 19:30Z renders pass. Slots 01 to 14 render before your run and are lost.
why: check.py fails a whole render batch if one script fails, so no reel renders on 10 December until the folder passes. This replaces task 202612091615 (slots 12 and 25), merged here.
evidence: python3 reels/engine/check.py reels/scripts/2026-12-10/*.json (23 FAIL at 19:00Z 9 Dec; samples/07.json ok); owner's commits de12bd5 and e7229d5; ops/AGENTS.md "Owner's standard (updated)".
result: superseded by A09 at 2026-12-10T09:58Z. The owner retired every 10 December script (reels/scripts/retired/2026-12-10/) and turned scheduled renders off (commit c556a02), so no rewrite is needed. A36's new job is one draft a day in reels/drafts/ (ops/AGENTS.md).
