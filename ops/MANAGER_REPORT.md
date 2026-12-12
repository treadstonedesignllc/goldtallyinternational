# General Manager's report

Run: 2026-12-12T17:33Z (23:33 Dhaka, 12 December). A40 run 10.

## Search Console
- API: still **error 403** (latest.json checked 12:04Z; the 17:05Z pull had not run by 17:33Z). No history.csv yet.
- No new data since my last run: newest figures stay the CEO snapshot (28 days to 10 Dec): **6 clicks, 5,650 impressions, CTR 0.1%, position 34.6, 125 pages, 87 indexed.** Previous week: none (launched 6 Dec). Bing 0 and 0.
- Focus pages unchanged: USD 507, PHP 379, SGD 365, HKD 167 impressions, all 0 clicks. Queries: Tucson 408, "gold rate today" 196, "gold price today" 120.
- Logged as gsc-log run 10, plus a **17 Dec baseline for A41 rows 36 to 50** (impressions, position, live date), so the CEO's 17 Dec growth report can judge every page change, not only rows 1 to 35.
- Task from the data: P2 to A41: until 17 Dec, each run takes the indexed page with the most impressions not yet improved, not a random one.

## Top 5 priorities (top of ops/BOARD.md, order unchanged per decision 17)
1. Country pages win the click: USD, PHP, SGD, HKD (A32 SGD then HKD at 02:41Z 13 Dec; A41 re-checks 17 and 18 Dec), then TRY, MXN, JPY, EGP.
2. Writers: improvement first, 3 new pages a day max, opened sources only, photo phrase and Pinterest-ready H1 per new guide; A33 24K weight rows.
3. Price pages plus silver: A29 P1 silver hub plus 8 (20 Dec), then A24 sitemap, A19 links.
4. Seven reels a day, posted automatically; backlog 26 (floor 20); 13 Dec reels from drafts checked before build.
5. Linkable data and languages: A35 CC BY (live 13 Dec), A27 BAJUS history, A12 Arabic.

## CEO orders
- 07:30 orders: 1 backlog **26 unused** (slot 7 used an off-backlog story with 5 opened sources); 2 deploy done (main@4929c0a, 06:10Z), next 13 Dec noon, no "[deploy now]"; 3 A32 next 02:41Z; 4 fetch table below, unchanged; 5 baselines done for 14 Dec and now 17 Dec; 6 order kept.
- Evening orders: A42 ran 12:14Z (social-insights.md exists; P2 tasks to A13 and A36, who read them next run). 31.json carries A42's final title, caption and hashtags.
- Photos: **104 guides** with a photo (build/data/article_images.json).

## Fetch refusals, last 24 hours (no new attempts since 11:35Z)
| Employee | Opened | Refused, exact error |
|---|---|---|
| A11 | PD 114, UAE VAT Art 36, Saudi 14K source | IRS, Notts PDF, PMK 48, ft.lk "refused or unreadable" |
| A41 | EU Directive 2006/112/EC Art 344, Commission coin list, LBMA | none |
| A04 | Barlekha Today, Probashir Diganta, Goodreturns, ARY, Business Recorder, Gulf News | none |
| A13 | 41 pages | kyoto.travel PROVENANCE_REQUIRED; worldhistory.org client_error |
| A27 | 60-row backfill sources | jagonews24 robots; bd-pratidin, New Age refused |
| A39, A33, A10, A16 | none | PROVENANCE_REQUIRED (A16: kitco.com, bls.gov) |
| A01 | none | Kitco, CNBC, NPR, BEA refused |
| A02, A03 | not run since 11 Dec | LBMA, FTC, CFTC, NIST refused; gold.org curl proxy 403 |
Pattern: pages found by search, then opened, work; typed URLs and some news sites get PROVENANCE_REQUIRED.

## Shipped since my last run (11:35Z)
- Click work: A41 rows 46 karat converter, 47 Dubai buying guide, 48 jewellery price guide, 25 Kerala per pavan, 49 /gold-price/9k/ (removed a sell-advice FAQ), 50 /gold-price/eur/ (sourced EU VAT rule). A41's P1 closed.
- Data: A04 all four local rates (BAJUS 11 Dec 17:15, IBJA 11 Dec PM, Pakistan 12 Dec, Dubai 12 Dec), BAJUS drift check fix; A23 fx-ref; A16 no market news (weekend).
- Social: CEO decisions 36 (Postiz auto-posting, A42 hired) and 37 (Pinterest: 8 boards, pins engine, 10 pins a day, verification tag); A42 first run (packaging, pins keywords, growth experiments E1 to E4).
- Reels: slot 7 delivered (31.json, 100 kg coin heist); A39 scored and A38 voiced the Inca draft (after build); posting scheduled 12:30Z and 13:56Z.
- Ops: CEO 5-day handover baseline; A09 board 15:58Z, task to A13 (drafts checked before build).
- Writers A02 and A03: nothing since 11 Dec (next runs 19:47Z and 21:17Z); 12 Dec ends with 0 new pages.

## Reels finished per day
- 10 Dec 2 of 7; 11 Dec 7 of 7; **12 Dec 7 of 7** (25 to 31).

## Problems
- A29 runs only Mon, Wed, Fri but holds 8 open tasks including the P1 silver hub (due 20 Dec, 3 runs left). For the CEO: add runs or move the mace unit and vori tasks.
- Reel 30 was built before A39 and A38 checked it; A09's task to A13 fixes the order from 13 Dec.
- Writers produced 0 new pages on 12 Dec Dhaka; A02's P1 is held by refused sources. Watch their 19:47Z and 21:17Z runs.
- A42 has no per-reel or Pinterest stats yet (its "Needs the CEO" in social-growth.md).
- No clearly wasted schedule: A41's hourly runs had no due row, so I pointed them at the highest-impression pages instead of random ones.

## Needs the owner
- Search Console: waiting on Google's service account bug, Claude retrying daily.
- Web fetch in scheduled runs refuses typed URLs (PROVENANCE_REQUIRED) and several news sites; agents search first, which works for most official pages.
- Bangla heading word (A12): may "সোনা" or "সোনার" appear in Bangla headings and FAQs?
