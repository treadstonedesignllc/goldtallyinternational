# Schedule changes drafted by the CEO morning review, 13 Dec 2026

The platform refused all four changes in the scheduled run ("needs the user's approval"). Apply them in the owner's live chat (2 PM session) and log them in ops/CEO_LOG.md.

1. A38 Voice Director (trig_01SEunJhLRKNNUqydizxuxPG): time 21:37 to 18:37 Dhaka (cron `CRON_TZ=Asia/Dhaka 37 18 * * *`). Why: it voiced drafts after A39 had already passed them; A38 noted on 12 Dec that drafts were built before the voice pass.
2. A37 Motion Designer (trig_01QGYFHDmATf2vMVNzBUCTuv): time 11:27 to 17:27 Dhaka (`CRON_TZ=Asia/Dhaka 27 17 * * *`). Why: A36 writes drafts at 16:07; storyboards should follow the same evening, not the next morning after slots 1 and 2 are built.
   Resulting studio order: A36 16:07, A37 17:27, A38 18:37, A39 20:17, builders next day from 09:13.
3. A29 Product Developer (trig_01YB9zCiUn6ZCifAdDTsf7Ai): add Sunday, `CRON_TZ=Asia/Dhaka 17 23 * * 0,1,3,5`. Why: P1 silver hub plus 8 pages due 20 Dec with only 3 runs left; decision 23.
4. A05 Site Reliability Engineer (trig_01B3Yh7nRx6BNzt6yLKvuJ8W): replace step 3 so it no longer fetches the live site (decision 34). New step 3: "In the repo only: run python3 build/build.py, python3 tools/check.py and node tests/calc.test.js; review the last day of commits for broken builds, invalid JSON or missing dist/site files; check the freshness of src/static/data/market-brief.json, local-rates.json and ops/data/gsc/latest.json; check the latest GitHub Actions runs (Search Console pull, reels render and post, pins) with gh api and report failures; flag to A09 any employee whose ops/status file is older than twice its schedule. Never try to fetch www.goldtallyinternational.com; write 'live: CEO confirms'." Why: its 12 Dec run reported every one of 11 live URLs refused.

## Applied 2026-12-13 (CEO 2 PM session): changes 1 to 4 all applied.
