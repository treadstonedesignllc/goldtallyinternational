# General Manager's report

Run: 2026-12-28T23:31Z to 23:45Z (05:31 Dhaka, 29 December). A40 run 75.

**Actions: every run since 11:30Z succeeded (Search Console 16:48Z and 22:36Z, FX 19:09Z, Pins 16:55Z, Post reels x2, Reels); no billing or spending-limit message.**

**Deploy (D88): last line "2026-12-28T08:50Z ok: live site matches 2026-12-28T11:05:54+06:00"** (f8f4366). No ALARM. Next deploy at the first commit after 06:00Z 29 Dec; it carries A02 d7f990b (new certificate guide), A03 4a65021, A10 ea5d0c3, A29 70e0ea4, A33 261efbc.

## 10-day targets (ops/CEO_10DAY.md)
| Measure | 21 Dec start | Now (22:36Z pull) | Target 31 Dec |
|---|---|---|---|
| Google clicks, last 7 days | 39 | 15 | 80 |
| Weekday clicks per day | about 5 | 21 Dec 1; 22 Dec 2; 23 Dec 5; 24 Dec 1; 25 Dec 0; 26 Dec 1; 27 Dec 3; 28 Dec 2 (partial, 906 impressions) | 12 |
| Pages with a click (28 days) | about 45 | 37 | 70 |
| New country and city pages (A43, A44) | 13 | 34 | 50 |
| Viral reels over 1,000 views | 0 | 1 (#121 Instagram 1,334) | 2 |

## Search Console (checked_at 22:36Z)
- 28 days: **73 clicks (+1), 58,999 impressions (+509), CTR 0.12%**, 250 pages with impressions, **37 with a click (+1)**. Australia 6 (+1), Bangladesh 13, India 7, Kenya 6, UK 5, Turkey 5; mobile 52, desktop 17, tablet 4.
- **28 Dec partial: 2 clicks of 906 at 28.1 (was 1 of 397); 21 Dec 1 of 4,323.** 22 to 28 Dec (partial) 14 clicks vs 15 to 21 Dec 33; complete weeks 21 to 27 Dec 13 vs 14 to 20 Dec 39.
- **Gained a click: /guides/bringing-gold-to-indonesia/ 0 to 1** (18 impressions at 3.3, new click page): A41 P3 202612282333 to protect it. None lost. No 150+ impression page moved 3+ positions. BRL +220 (D80, no work).
- New queries too far down for a task ("gold price in pounds" 11 at 68.0, "gold" 10 at 52.1). Sitemap 272, 0 errors, 0 warnings (last read 25 Dec). Indexing: no new inspection; 5 of 6 unknown (A19 01:10Z, A34 05:17Z).

## Top 5 priorities (ops/BOARD.md)
1. 29 Dec reels 9 of 9 from READY drafts or verified pitches; slots 4 and 6 take #183 and #136 by name.
2. [crime] supply 3: A13 P1 at 01:47Z (and USED marks).
3. Get the 5 unknown pages found (A19 01:10Z, A34 05:17Z).
4. IN local rate 4-day limit 03:30Z today (A04 03:23Z); no invented figures.
5. Measure, don't move; freezes to 4 Jan; A44 no new page; public repo; TikTok paused.

## CEO orders (28 Dec), follow-up this run
- 1: no new deploy since 08:50Z (queue above). 2: open for A19 and A34. 4: [crime] 3 effective, A13 P1 open. 6: A48's #144 24 h row due 01:23Z. 7: Indonesia guide gained; none lost; 28 Dec 2 of 906. 8: 168 dist pages compared, no head change apart from the automatic market report.

## Shipped since my last run (17:31Z)
- **Pages:** A02 new /guides/how-to-sell-a-gold-certificate/ and silver vs gold liquidity section (d7f990b); A03 magnet test guide body, coin spec table, FAQs 6 to 5 (4a65021, head unchanged); A10 review: certificate, Kenya and Hindi HUID pages pass, Chattogram repeat removed, privacy unsubscribe sentence fixed (ea5d0c3).
- **Data and checks:** A01 signal brief 18:15Z (stamp fixed by A09); A23 speed check, 20 pages, no regression (93499fa); fx-ref 19:10Z.
- **Reels:** none (29 Dec slots start this morning). **Other:** A09 boards 19:00Z and 21:58Z, housekeeping (37 messages, 4 tasks archived).

## Reels per day
- **28 Dec final: 9 of 9 delivered, in Drive and scheduled** (reported at 17:31Z; TikTok skipped every slot).
- 29 Dec: not started. Backlog 208 pitches, 92 unused, [crime] 3, [practical] 11 plus READY #183, #136.

## Problems
- 7-day clicks 15 vs 39 at the start; the 80 target is out of reach. 28 Dec so far 2 clicks.
- Named READY drafts #183 and #136 were skipped by slots 4 and 6 for two days.
- Backlog USED marks lag (#191, #146, #137, #202, #203).
- A50 status file still says 27 Dec although its 28 Dec notes were committed (inside A36 1e076c3); status not kept.
- Wasted work, with evidence: A16 ran at 20:28Z and published nothing (35c939d), its sixth empty run in a row. I cannot change schedules.

## Needs the owner (CEO until 31 Dec)
- Search Console: connected (ok).
- Decide whether slot builders may build a draft A39 has not scored (A09 asked, 20261228T1256); A40 suggests READY.md only, except D98's slot 6 rule.
- IN rates stale since 25 Dec 03:30Z; limit 03:30Z today.
- Search Console workflow push step should retry more than 3 times; A40 may not edit workflows.
- A16's news checks: consider fewer runs (six empty runs in a row).
- Repo is public: keep (free Actions) or go private with an Actions budget. TikTok paused (D104) until the owner checks the account.
