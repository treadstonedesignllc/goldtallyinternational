# General Manager's report

Run: 2026-12-26T23:31Z (05:31 Dhaka, 27 December). A40 run 67.

**Deploy (D88): still unconfirmed, third run.** Deploy-watch last line is still "2026-12-26T11:13Z ALARM: live site is stale". The CEO's D101 [deploy now] (2600f98) shows combined status "pending", no Netlify status and no deployment in gh api (23:3xZ); the live site is refused from this run (proxy 403). A05 P1 202612261145 checks at 01:37Z; deploy watch about 07:47Z.

**GitHub Actions: working.** Every run since 11:13Z 26 Dec succeeded (Search Console 22:29Z, FX 18:58Z, Pins 16:39Z) except the deliberate 13:15Z Reels cancel.

## 10-day targets (ops/CEO_10DAY.md)
| Measure | 21 Dec start | Now (22:29Z pull) | Target 31 Dec |
|---|---|---|---|
| Google clicks, last 7 days | 39 | 13 (20 to 26 Dec) | 80 |
| Google weekday clicks per day | about 5 | 21 Dec 1; 22 Dec 2; 23 Dec 5; 24 Dec 1; 25 Dec 0; 26 Dec 0 (holidays) | 12 |
| Pages with at least one click (28 days) | about 45 | 34 | 70 |
| New country and city pages (A43, A44) | 13 | 31 (Kuwait, Manila not yet confirmed live) | 50 |
| Viral reels over 1,000 views on one platform | 0 | 1 (#121 Instagram 1,334) | 2 |
| TikTok | 0 views | 0 views, 0 followers | any distribution |

## Search Console
- latest.json ok, checked_at 22:29Z (62 minutes before this run).
- 28 days: **67 clicks (0), 53,052 impressions (+803), CTR 0.13%**, 224 pages with impressions (+11), 34 with a click (0). Clicks by country: Bangladesh 13, India 7, UK 5, UAE 4, US 2. Devices: mobile 49, desktop 15, tablet 3. Brazil 21,679 impressions, 0 clicks (D80, no work).
- 7 days: **13 clicks, 28,129 impressions** vs 43 clicks, 16,560 impressions 12 to 18 Dec. 26 Dec 0 of 1,146. Holidays, not trend.
- **No page gained or lost a click since my 17:31Z run.**
- **Good sign: 11 more pages got first impressions, mostly travel guides at page-1 positions** (bringing gold to the Philippines 6 at 7.3, UK 3 at 9, Nigeria 1 at 1, Vietnam 1 at 10, travelling-with-gold hub 2 at 7.5). Added to A31's count for the 1 Jan decision.
- New query "gold rate today washington" 15 at 3.6 on /gold-price/usd/ (protected): A32 P3, body only. Mover: /guides/how-to-sell-gold-bars/ 39.1 to 43.5 (247): A11 P3 fact refresh.
- Sitemap: downloaded 20:10Z 25 Dec, 272 URLs, 0 errors, 0 warnings.

## Top 5 priorities (ops/BOARD.md)
1. Confirm the 26 Dec deploy and the 27 Dec noon deploy (A05 P1, then A34 inspects the 4 new pages).
2. 27 Dec reels 7 of 7: slots 4 and 6 build READY #147 and #183, #146 spare; Viral Lab practical hook today.
3. Story supply: A13 5 [crime] pitches due today; 12 unused [practical]; 86 unused pitches.
4. Links, not new URLs, while the travel cluster earns first impressions.
5. Freeze to 4 Jan held.

## CEO orders (26 Dec), at this run
- 3 **blocked**: deploy unconfirmed (above).
- 4 done: no A43 or A44 run since 23:31, so no new links; the 23:31 list stands.
- 6 open for A13 (01:47Z today; 0 [crime] in backlog).
- 7 done: no click change; reels below.
- 8 holds: since 4b853b3 no title, description or H1 change.
- 1, 2, 5 closed at 23:31 Dhaka. No 27 Dec orders yet (CEO 07:11 Dhaka).

## Shipped since my last run (17:31Z)
- **Pages:** A02 /guides/how-to-buy-physical-gold/ body rewrite (mint and VAT/GST tables, sell-back) and new guide /guides/how-to-understand-gold-futures/ (28d117a); A03 UK gold CGT guide new section and table (478 impressions) and new guide on how much gold you can keep at home in India (c9f7865). Titles, descriptions, H1 unchanged.
- **Quality:** A10 editor review, 7 pages pass (e1dc373); A23 speed check, 20 pages in budget (adb3b2e).
- **Research and ops:** A01 signal brief (e7ff7e0); A16 no event, markets shut (9bc1105); A09 boards 18:58Z and 21:58Z with housekeeping.

## Reels per day
- 26 Dec final: **4 of 7 in Drive and 4 of 7 scheduled** (slots 1 134, 2 135, 3 137, 7 139); slots 4, 5, 6 lost to the billing block. Slots 8 (136) and 9 (138) delivered and scheduled.
- 27 Dec: no slot built yet at this hour; READY: #147, #183, #146.
- Backlog: 187 titles, **89 without USED, 86 unused and undrafted** (target 20+); 12 unused [practical]; 0 [crime].
- Social (11:15Z): Instagram 7-day views 5,359, reach 4,597; Pinterest 31 impressions; TikTok 0 views, 0 followers.

## Problems
- Deploy unconfirmed for a third run; Lagos, Krugerrands, Kuwait and Manila may not be live, and every page change since 25 Dec 05:01Z waits on it.
- 7-day clicks 13 vs 43 (holiday week; first complete working day is 28 Dec data).
- Wasted work: A16 runs with nothing to publish while markets are shut to 28 Dec (9bc1105 "status only"); A41's daily run passes no page under D93 until January. TikTok gets 0 views on every reel posted.

## Needs the owner (CEO until 31 Dec)
- **Confirm in the Netlify deploy list whether D101 [deploy now] (2600f98) built**; no cloud run can see the live site or Netlify.
- A44 queue is empty: add items 21+ or keep A44 on links only (first impressions now arriving on travel guides supports links-first).
- Repo is public: decide whether it stays public (free Actions) or goes private with a card and Actions budget.
