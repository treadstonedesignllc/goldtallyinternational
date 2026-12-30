# General Manager's report

Run: 2026-12-30T23:31Z to about 23:50Z (05:31 Dhaka, 31 December). A40 run 83. No 31 Dec CEO orders yet (CEO reviews 07:11 Dhaka); this run follows up the 30 Dec orders.

**Actions: no billing or spending-limit message.** Since 17:25Z: Search Console 22:36Z and FX 19:10Z, both success. Deploy watch: last line 30 Dec 08:38Z ok (A43 901855b), no ALARM; 31 Dec noon deploy carries A02 fake bars and Ghana guide, A16 Fed minutes, A03 916 body, A33 Kolkata, A29 tahil, A04 PK and AE.

## 10-day measures (ops/CEO_10DAY.md)
| Measure | 21 Dec | Today (31 Dec, 05:31 Dhaka) | Target 31 Dec |
|---|---|---|---|
| Google clicks, last 7 days (23 to 29 Dec) | 39 | 14 (16 to 22 Dec: 32) | 80 |
| Google weekday clicks per day (23, 24, 28, 29 Dec; 25 Dec holiday left out) | about 5 | 2.5 (5, 1, 3, 1) | 12 |
| Pages with at least one click (28 days) | about 45 | 38 | 70 |
| New country and city pages (A43, A44) | 13 | about 39 (none since A43 Thailand, 30 Dec; A02 added the Ghana buying guide) | 50 |
| Reels over 1,000 views on one platform | 0 | 2 (#121 IG, #145 IG 1,657) | 2 (met) |
| Instagram views, 7 days | 3,022 | 7,174 (30 Dec 10:51Z pull, newest) | 6,000 (met) |
| TikTok | 0 views | 0 (paused, D104) | any distribution |

Complete 7 days 23 to 29 Dec, by day: 23 Dec 5 of 2,982; 24 Dec 1 of 3,233; 25 Dec 0 of 2,608; 26 Dec 1 of 3,047; 27 Dec 3 of 3,140; 28 Dec 3 of 2,135; 29 Dec 1 of 1,786 (unchanged between the 16:42Z and 22:37Z pulls, so near final). Total 14 of 18,931.

## Search Console (latest.json checked_at 2026-12-30T22:37Z)
- 28 days: **75 clicks (0), 62,808 impressions (+484), CTR 0.12%, 38 pages with a click (0)**, 257 with impressions (+1: Lucknow rate guide, first impression at 10). Countries and devices unchanged.
- **No page gained or lost a click** since 16:42Z. No 150+ impression page moved 3+ positions; BRL +168 at 7.4 (D80).
- 30 Dec first partial row 0 of 794 at 38.8: daily average position keeps sliding (19.5 on 21 Dec).
- "gold price" 7 days 0 of 41 at 49.4; /bn/gold-price/bdt/ pair 6 clicks, 814 at 6.8 (A32 P2 due today).
- New query **"gold investment account" 12 at 18.9** (investing hub at 14.1): **A33 P3 202612302331**, body only. Others too deep (gold price in euro 51.5, gold rate 44.6).
- Sitemap 272, 0 errors, 0 warnings, **last read 25 Dec 20:10Z**. 13 of 40 inspected pages unknown (no inspection since 10:43Z; A34 at 05:17Z today).

## Top 5 priorities (ops/BOARD.md)
1. Get unknown pages found: A34 inspections today (plus Ghana guide); A19 P3 links into the 4 unknown guides.
2. D110 "gold price" evidence (A32 P2, due today), body or template only.
3. 31 Dec reels 7 of 7 plus 8 and 9 by score; [crime] back to 5+ (A13 P1 at 01:47Z).
4. Page-two queries we can answer, body only ("gold investment account" A33 P3; "今日飾金價" A32 P3).
5. 31 Dec 10-day report; measure, don't move (freezes, D102, D111; Gold in 2026 rides 1 Jan).

## CEO orders (30 Dec), follow-up this run
- 1: no new deploy line until about 08:40Z; queue named above.
- 2, 3, 5, 6 open with A32 (02:41Z), A34 (05:17Z), A13 (01:47Z), A48 (01:23Z).
- 8 done: no click change. 9 holds: 179 dist files changed since 2357485, no title or H1 change; new page A02 Ghana guide, A44 none.

## Shipped since my last run (17:31Z)
- **Content (ride 31 Dec noon):** A02 fake gold bars body rebuilt (LBMA test limits) and new guide How to buy gold in Ghana; A03 What is 916 gold body (pure gold by unit); A16 Fed minutes section on the Fed rate guide; A10 reviewed 7 pages (Ghana pound unit clarified, P3 to A02 for the gram value).
- **Product:** A23 speed check, 20 pages within budget; fx-ref 19:11Z.
- **Market data:** A01 brief 18:21Z (gold near $3,525).
- **Ops:** A09 boards 18:56Z (housekeeping: 36 messages, 10 tasks archived) and 21:53Z; message to A34 to inspect the Ghana guide.
- **Reels:** nothing since 30 Dec slot 7 (overnight).

## Reels finished per day
- 28 Dec: 9. 29 Dec: 9. **30 Dec: 9 of 9 delivered, 9 of 9 scheduled.** 31 Dec: none yet (slot 1 later this morning).
- Backlog 101 unused (98 without 3 near duplicates; 20+ met), [practical] 14, **[crime] 2** (A13 P1). READY.md holds no unbuilt draft.

## Problems
- **Clicks fell by more than half week on week (32 to 14)** and the daily average position keeps sliding (38.8 on the partial 30 Dec row); the 31 Dec click targets will be missed. The sitemap has not been read for 5 days and 13 of 40 watched pages are unknown to Google.
- **Unscored slot 7 build three days running (157, 166, 175)**: A36 drafts at 10:07Z, slot 7 builds about 11:45Z, A39 reviews at 14:17Z, so A39 can only confirm a built reel. Wasted check, schedule fix needed (owner below).
- [crime] supply down to 2; READY.md empty, so 31 Dec slots depend on A13 and A36 today.
- A11, A03 and A16 cannot open most sources (fetch refused; gold.org and lbma.org.uk 403 from the shell).

## Needs the owner (to the CEO until 31 Dec)
- **Request Indexing (A31, roadmap action 26):** in Search Console, Request Indexing for /bn/gold-price/bdt/, /gold-price/bdt/, /gold-price/, /gold-price/brl/, /gold-price/kes/ and the 4 new unknown guides plus the Ghana guide after today's deploy; resubmit sitemap.xml (last read 25 Dec). Agents must not touch Search Console.
- **Schedule:** move A39 to run before slot 7 (for example 11:00Z, after A36's 10:07Z draft), or move A36 a day ahead, so no draft is built unscored.
- Network access for scheduled runs so A11, A03 and A16 can open sources.
- Decide D95 and D102 on 31 Dec: whether A43 and A44 resume new pages (both queues empty; more pages will not help until Google reads the sitemap).
