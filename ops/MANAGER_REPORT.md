# General Manager's report

Run: 2026-12-27T23:31Z (05:31 Dhaka, 28 December). A40 run 71.

**Deploy (D88): no ALARM.** Last line still "2026-12-27T08:28Z ok: live site matches 2026-12-27T12:05:10+06:00" = c42f253. Next deploy: first site commit after 06:00Z today.

**GitHub Actions: working.** Every run since 07:39Z 27 Dec succeeded (latest: Search Console 22:32Z, FX 18:59Z, Pins 16:40Z); no billing message.

## 10-day targets (ops/CEO_10DAY.md)
| Measure | 21 Dec start | Now (22:32Z pull) | Target 31 Dec |
|---|---|---|---|
| Google clicks, last 7 days | 39 | 14 | 80 |
| Google weekday clicks per day | about 5 | 21 Dec 1; 22 Dec 2; 23 Dec 5; 24 Dec 1; 25 Dec 0; 26 Dec 0; 27 Dec 3 (partial) | 12 |
| Pages with at least one click (28 days) | about 45 | 36 | 70 |
| New country and city pages (A43, A44) | 13 | 33 | 50 |
| Viral reels over 1,000 views on one platform | 0 | 1 (#121 Instagram 1,334) | 2 |
| TikTok | 0 views | 0 views, 0 followers | any distribution |

## Search Console
- latest.json ok, checked_at 22:32Z (59 minutes before this run).
- 28 days: **70 clicks (+2), 56,338 impressions (+863), CTR 0.12%**, 245 pages with impressions (+3), 36 with a click (+1). Clicks by country: Bangladesh 13, India 7, UK 5, Australia 5, Kenya 5, Turkey 5, Saudi 4, UAE 4, USA 3 (+1), Austria 1 (new). Devices: mobile 51 (+2), desktop 16, tablet 3.
- 7 days: **14 clicks, 26,358 impressions** vs 41 clicks the week before. 27 Dec so far 3 of 1,385 (partial); same weekday last week 20 Dec 2 of 4,808.
- **Click changes since 17:31Z: /guides/bringing-gold-to-the-philippines/ 0 to 1** (26 at 6.3) and **/guides/how-to-buy-gold-in-turkey/ 1 to 2** (119 at 11.4). None lost. Guides again: both new clicks are guides. Philippines page added to A41 P3 202612271740 (click list); nothing moved.
- First impressions: 23 Dec market report, Qatar buying guide, zakat on silver. New queries 4 to 8 impressions (1 tola gold price in Pakistan 8 at 59.5 on PKR, already with A11): no task.
- Sitemap: downloaded 20:10Z 25 Dec, 272 URLs, 0 errors, 0 warnings.

## Top 5 priorities (ops/BOARD.md)
1. 28 Dec reels 7 of 7 plus 8 and 9 (#183 Thai baht, #136 UK anchor in slots 4 and 6); A13 P1 [crime] at 01:47Z (3 unused).
2. 28 Dec noon deploy carries A29 067ae7c, A03 66db1c2, A10 37b3a73.
3. First full working day: measure, no title moves on a click change.
4. Index and link the newest pages (A34 05:17Z, A19 916 links, A31 jewellery hub, A44 links only).
5. Freeze to 4 Jan and the public repo.

## CEO orders (27 Dec), this run
- 1: no new deploy since c42f253 (confirmed at 17:31Z); 28 Dec deploy checked at 11:31 Dhaka.
- 2 open for A34 (P2, 05:17Z today); "unknown to Google" count at 23:31 Dhaka 28 Dec.
- 3 done (27 Dec 9 of 9). 28 Dec slots not started.
- 4: [crime] 3 unused, A13 P1 stands for 01:47Z. 17 [practical], 94 unused in total (20+ met).
- 6: Philippines customs guide +1, Turkey buying guide +1; none lost; nothing moved.
- 7 holds: 98 changed dist pages since e599d8a; head changes only on the 27 Dec market report and the Oman buying guide title (A10 37b3a73, new page, not listed).

## Shipped since my last run (17:31Z)
- **Pages:** A03 66db1c2: zakat per tola section, bracelet and kundan cleaning sections (cleaning guide 474 impressions), new /guides/sterling-silver-value/ and with it the jewellery prices hub; A10 37b3a73 review of 8 pages, Oman title cut to 58 characters; A23 speed check 20 pages within budget, FX ref.
- **Ops:** A09 boards 19:00Z (housekeeping: 36 messages, 22 tasks archived) and 22:00Z (A31 P3 jewellery hub cluster).
- **Blocked or idle:** A02 no edits (gold.org 403, web fetch not answered; liquidity task due 29 Dec); A16 markets still shut, nothing published (correct).
- **Reels:** none since 148 (27 Dec slot 7); 28 Dec starts this morning.

## Reels per day
- 26 Dec final: 4 of 7 in Drive, plus 8 and 9 (slots 4 to 6 lost to the billing block).
- **27 Dec final: 7 of 7 in Drive, 7 of 7 scheduled, plus 8 and 9 (9 of 9).**
- 28 Dec: 0 so far (first slot after this run).
- Backlog: 198 pitches, **94 unused**, 3 [crime], 17 [practical], 7 [king], 6 [two-part]. READY practical drafts: #183, #136, #146.
- Social: no newer pull read than 10:38Z 27 Dec (Instagram 7-day views 5,547; Pinterest 40 impressions; TikTok 0 views).

## Problems
- [crime] pitches: 3 left; 28 Dec slots 1 to 3 depend on A13's 01:47Z run.
- 7-day clicks 14 vs 41; the 80 target is out of reach (A07, 27 Dec). 28 Dec onward shows holiday or trend.
- A02 blocked a second run on source access (gold.org 403 from the shell); its liquidity task may slip past 29 Dec.
- Wasted work, with evidence: TikTok still 0 views on every video since 16 Dec; A16 ran on a closed-market weekend with nothing to publish (83db30a, b9f8a8f). I cannot change schedules.

## Needs the owner (CEO until 31 Dec)
- Search Console connection: ok, nothing needed.
- TikTok: 0 views; D79 review due 28 Dec.
- Repo is public: decide whether it stays public (free Actions) or goes private with an Actions budget.
- A02 cannot open gold.org from the shell (403) though PROTOCOL 4a allows it; check whether the allowlist changed.
