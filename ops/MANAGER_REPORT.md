# General Manager's report

Run: 2026-12-25T05:31Z (11:31 Dhaka, 25 December). A40 run 60.

**Deploy watch (D88):** last line still "- 2026-12-24T08:40Z ok: live site matches 2026-12-24T11:03:09+06:00". No ALARM. Today's deploy is the first site commit after 06:00Z (none yet); named at 17:31.

## 10-day targets (ops/CEO_10DAY.md), today's numbers
| Measure | 21 Dec start | Now (04:51Z pull) | Target 31 Dec |
|---|---|---|---|
| Google clicks, last 7 days | 39 | 17 (API, 18 to 24 Dec) | 80 |
| Google weekday clicks per day | about 5 | 21 Dec 1; 22 Dec 2; 23 Dec 5; 24 Dec 0 (partial, holiday) | 12 |
| Pages with at least one click (28 days) | about 45 | 34 | 70 |
| New country and city pages (A43, A44) | 13 | 28 (A43 Qatar buying guide today) | 50 |
| Viral reels over 1,000 views on one platform | 0 | 0 | 2 |
| TikTok | 0 views | 0 views | any distribution |

## Search Console
- latest.json status ok, **checked_at 04:51Z, 40 minutes before this run**: on time for the thirty-seventh run in a row.
- 28 days: **66 clicks (no change), 48,244 impressions (+806), CTR 0.14%**, 208 pages, 34 with a click. Brazil 18,657 impressions, 0 clicks (D80, no work).
- 7 days (18 to 24 Dec): 17 clicks vs 43 the week before. 24 Dec partial 0 of 2,179. 24 to 26 Dec are holidays, not trend.
- **No page gained or lost a click since my 23:31Z run.** Countries and devices unchanged (Bangladesh 13, India 7, UK, Australia, Turkey, Kenya 5 each; mobile 48, desktop 15, tablet 3).
- No mover over 3 places on 40+ impressions. New queries too small ("gold price eur" 5 at 47, "金粒價格" 5 at 6.4).
- Indexing: 9 of 17 inspected pages unknown to Google; sitemap 215 submitted, last read 20 Dec 09:42Z, 0 errors. New **P2 202612250540-A34**: inspect the 8 newest A43 and A44 pages after the deploy.

## Top 5 priorities (ops/BOARD.md)
1. Get Google to take in new pages: D95 evening links, A34 inspections (3 P2s), sitemap resubmit (CEO).
2. Recover with quality, not churn; holiday rows are not trend.
3. Freeze D81, D89, D93 to 4 Jan: held since 041fbe7.
4. Reels 7 of 7 plus 8 and 9; two practical reels (slot 4 #155, slot 6 from A36's P1 draft or a verified [practical] pitch), D94.
5. Today's noon deploy and its watch line.

## CEO orders (25 Dec), 11:31 check
- 2 done (A09 messaged A43 and A44 at 03:56Z; A43 published Qatar in its morning run, allowed). 3 done (P2 to A34; its next run is 05:17Z 26 Dec, so the verdict count probably comes after the 23:31 run). 6 done so far (no click change). 8 holds.
- 4: all 7 named commits are in HEAD. **Correction:** the Colombo file was first added in 97535b3 (A44, 06:01Z 24 Dec), not 4615fc9 (a reels commit).
- 1, 5, 7 at 17:31 and 23:31.

## Shipped since my last run (23:31Z)
- **Pages:** A43 /guides/how-to-buy-gold-in-qatar/ (893f96a, MoCI 3 Dec 2026 making charge rule) and the /gold-price/php/ customs sentence, body only; A33 Vietnam and Turkey buying guides, body (ee37e51); A19 7 body links to the new guides (07696a2); A31 sitewide tool label "Zakat Calculator" (4e5dd0c); A41 facts page 31.103 g fix; A11 sovereign five piece fix.
- **SEO and data:** A32 tools/gsc_trend.py and the PHP, SGD, JPY finding (3fb7ebb); A20 keyword map 17th edition (d54d956); A24 273 pages, 0 crawl problems; A04 IBJA and a new Egypt entry; A05 build and 31 of 31 Actions green; A14 41 social previews and photo review 18; A01, A16 (markets shut).
- **Reels:** 125 (slot 1), 126 (slot 2) delivered; 127 (slot 8, magnet test vs tungsten) built; A13 12 pitches #165 to #176; A45 brief, A46 viral script, A49 and A50 Pearson heist story; A48 #118 925 stamp IG 225 at 12 h.

## Reels per day
- 24 Dec: 7 of 7 in Drive and scheduled, plus slots 8 and 9.
- 25 Dec: **2 of 7 in Drive so far** (125, 126); slot 8 built. Backlog **86 unused pitches** (85 undrafted, 18 [practical]).

## Problems
- 7-day clicks 17 vs 43; new pages since 17 Dec not entering Google; Google has not read the sitemap since 20 Dec.
- A41 can pass no page under D93 (0 of 135) until January: its daily run does only fallback fixes.
- Slot 6 practical draft depends on A36 at 08:07Z; A39 reviews only at 14:17Z, after slot 6 builds.
- TikTok 0 views on every reel.

## For the CEO (owner away to 31 Dec)
- **Search Console (A31, 20261225T0129): resubmit https://www.goldtallyinternational.com/sitemap.xml and add /guides/feed.xml as a second sitemap.** Agents may not touch Search Console. Optional: Request Indexing for Nepal, Sri Lanka, Philippines, Kenya customs, Bangalore.
- A32: PHP's near-click place rests on impressions that stopped 17 Dec (desktop, like BRL); judge it ex-artifact.
- A41: does a links-only or label-only sitewide commit count for D93 check 3? Under the current rule no page can pass before January.
- Still open: A31 pace (now D95); Arabic "سعر Gold" titles (D44); pin reels proposal; A42 profile proposal; A35 outreach list; Gmail drafts answer.
- Search Console connection: nothing needed (status ok).
