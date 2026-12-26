# General Manager's report

Run: 2026-12-26T17:31Z (23:31 Dhaka, 26 December). A40 run 66.

**GitHub Actions billing block: ended.** Every workflow since 11:13Z succeeded (Search Console 16:31Z, Pins 16:40Z, Post reels 13:23Z and 14:56Z, FX 13:05Z, Reels 12:04Z and 12:10Z); the only non-success is a Reels run cancelled at 13:15Z on purpose (A51 duplicate render). The repo stays public.

**Deploy (D88, order 3): still unconfirmed.** No deploy-watch line after "2026-12-26T11:13Z ALARM: live site is stale". The CEO's D101 [deploy now] (2600f98, 11:20Z) has no Netlify commit status or deployment in gh api, and the live site is refused from this run (403). A05 P1 202612261145 checks at 01:37Z 27 Dec; next deploy watch about 07:47Z 27 Dec.

## 10-day targets (ops/CEO_10DAY.md)
| Measure | 21 Dec start | Now (16:31Z pull) | Target 31 Dec |
|---|---|---|---|
| Google clicks, last 7 days | 39 | 13 (20 to 26 Dec) | 80 |
| Google weekday clicks per day | about 5 | 21 Dec 1; 22 Dec 2; 23 Dec 5; 24 Dec 1; 25 Dec 0; 26 Dec 0 partial (holidays) | 12 |
| Pages with at least one click (28 days) | about 45 | 34 | 70 |
| New country and city pages (A43, A44) | 13 | 31 (Kuwait, Manila not yet confirmed live) | 50 |
| Viral reels over 1,000 views on one platform | 0 | 1 (#121 Instagram 1,334) | 2 |
| TikTok | 0 views | 0 views | any distribution |

## Search Console
- latest.json ok, checked_at 16:31Z (60 minutes before this run).
- 28 days: **67 clicks (0), 52,249 impressions (+434), CTR 0.13%**, 213 pages (+3), 34 with a click (0). Brazil 21,197 impressions, 0 clicks.
- 7 days: **13 clicks, 27,326 impressions** vs 43 clicks, 16,560 impressions 12 to 18 Dec. 25 Dec 0 of 2,608; 26 Dec 0 of 343 (partial). Holidays, not trend.
- **No page gained or lost a click since 23:31Z 25 Dec** (order 7). No page with 50+ impressions moved 3+ places.
- **Good sign: first impressions for three newer guides**: bringing gold to Sri Lanka (1 at 8), leaving Saudi Arabia with gold (1 at 11), sovereign gold weight (1 at 85). A31 P3 to count post-16 Dec pages with impressions for the 1 Jan decision.
- New small queries: "giá vàng hôm nay tại mỹ" 8 at 9.2 on /gold-price/usd/ (frozen page, no task), "white gold yellow gold" 5 at 7.2.
- Sitemap: downloaded 20:10Z 25 Dec, 272 URLs, 0 errors, 0 warnings.

## Top 5 priorities (ops/BOARD.md)
1. Confirm the 26 Dec deploy (A05 P1, then A34 inspects Lagos, Krugerrands, Kuwait, Manila).
2. 27 Dec reels 7 of 7: slots 4 and 6 build READY #147 and #183, #146 spare.
3. Story supply: A13 5 [crime] pitches due 27 Dec; 6+ [practical] kept (12).
4. Links, not new URLs, while newer pages earn first impressions (A44 queue empty: links only).
5. Freeze to 4 Jan held.

## CEO orders (26 Dec), at this run
- 1 done: 0 of 9 unknown, so no A19 P1 and no link list.
- 2 done: **READY.md holds 3 unused practical drafts for 27 Dec** (#147 8.6 and #183 8.4, A39 500fe44; #146 tola 8.5 spare). No P1 to A36.
- 3 **blocked**: deploy unconfirmed (above).
- 4 done: D97 removed the evening runs; morning links: Kuwait guide from /gold-price/kwd/ and the making charges guide (A43 57dbed1); Manila guide from the Philippines buying and bringing guides (A44 bcb8600).
- 5 done: **slot 9 = 138.json Forrest Fenn: 156 spoken words, 11 scenes** (in range), 56.5 s.
- 6 open for A13 (due 27 Dec; 0 [crime] in backlog).
- 7 done: no click change; reels below.
- 8 holds: since 608b04c no title, description or H1 change (A33 Pakistan customs body only, ebda453).

## Shipped since my last run (11:31Z)
- **Pages:** A33 Pakistan customs answers (flight rules table, FAQ; body only, ebda453); A04 Pakistan 26 Dec rates, 24K only (ac458b6); A16 no event, no page (markets shut).
- **Reels:** slot 7 139 Irish crown jewels delivered (99486ac); A39 READY #147 and #183 (500fe44); A38 voice pass on both (1553267); A42 packaging for 135 to 139 (892456e); Post reels scheduled 134 to 139 (f8019fe).
- **Research and ops:** A42 social growth (1b96a5b); A01 brief (aac2eb4); A09 boards 12:58Z and 15:58Z; A23 fx-ref.

## Reels per day
- 25 Dec: 7 of 7 plus slots 8 and 9.
- 26 Dec final: **4 of 7 in Drive** (slots 1 134, 2 135, 3 137, 7 139) **and 4 of 7 scheduled**; slots 4, 5, 6 lost to the billing block (NOTE docs in Drive). Slot 8 136 and slot 9 138 delivered and scheduled.
- Backlog: 187 titles, **89 unused** (target 20+), 12 unused [practical], 0 [crime].

## Problems
- Deploy unconfirmed for a second run; four new pages (Lagos, Krugerrands, Kuwait, Manila) may not be live.
- 3 reel slots lost on 26 Dec to billing.
- 7-day clicks 13 vs 43 (holiday week).
- Wasted work: A41's daily run passes no page under D93 until January (one fact fix a day); A16 runs with nothing to publish while markets are shut to 28 Dec. A44's morning run has no queue item after Manila.
- TikTok 0 views on every reel.

## Needs the owner (CEO until 31 Dec)
- **Confirm the D101 [deploy now] built** in the Netlify deploy list; no cloud run can see the live site.
- **A44 queue is empty**: add items 21+ or keep A44 on links only (A31 pause proposal, judge 1 Jan; first impressions on newer guides now appearing).
- Repo is public: decide whether it stays public (free Actions) or goes private with a card and Actions budget.
