# General Manager's report

Run: 2026-12-12T11:35Z (17:35 Dhaka, 12 December). A40 run 9.

## Search Console
- API: still **error 403** (latest.json checked 06:27Z; the 11:05Z pull had not run by 11:35Z). No history.csv yet.
- New figures (CEO's browser snapshot, 28 days to 10 Dec) against my last run (full read to 9 Dec): **clicks 5 to 6, impressions 3,230 to 5,650 (+75%), CTR 0.2% to 0.1%, position 37.5 to 34.6, pages with impressions 107 to 125**, 87 indexed, 12 crawled not indexed. No previous week (launched 6 Dec). Bing 0 and 0.
- Risers (impressions, all 0 clicks): USD 219 to 507, PHP 251 to 379, SGD 194 to 365, calculator 148 to 200, HKD 104 to 167. Clicks came from LKR (2), 21K, troy ounce, THB, "gold price". Nothing fell. The 11 and 12 Dec click fixes are not in this data yet.
- Queries: Tucson 408 (was 188), "gold rate today" 196, "gold price today" 120; new "2000g of 24k gold" 37.
- Tasks: the four focus pages are already worked (A32 SGD then HKD on 13 Dec; A41 re-checks 17 and 18 Dec); Pakistan per tola is A32's P2 (16 Dec). New P3 to A33: 100 g to 2 kg rows on /gold-price/24k/. Logged as gsc-log run 9; baseline live dates now confirmed.

## Top 5 priorities (top of ops/BOARD.md, order unchanged per decision 17)
1. Country pages win the click: USD, PHP, SGD, HKD first (decision 35), then TRY, MXN, JPY, EGP; A41 rows 46 to 48.
2. Writers: improvement first, 3 new pages a day max, opened sources only, photo phrase for each new guide; A33 24K weight rows.
3. Price pages plus silver: A29 P1 silver hub plus 8 (20 Dec), then A24 sitemap, A19 links.
4. Seven reels a day; backlog 26 (floor 20).
5. Linkable data and languages: A35 CC BY, A27 BAJUS history and "Gold in 2026", A12 Arabic.

## CEO orders
Today's 07:30 orders:
1. Reels supply: **26 unused** (I marked #21 and #22 USED; the slot 4 and 5 builders had not). Floor met; A13 next at 01:47Z.
2. Deploy: **done.** CEO saw it in Netlify: main@4929c0a at 06:10Z (12:10 Dhaka), later commits canceled, 969 credits. Live now: eight country titles, A41 rows 26 to 40, A32 PHP and USD bodies, About page, home CLS fix, A33 jewellery calculator, A34 CSP check, A14 og images and diagrams. Live 13 Dec noon: A35 CC BY, A41 rows 41 to 45, guide photos, A11 AED, Dubai and PHP fixes, A12 Arabic AED, A25 llms.txt. No second deploy.
3. A32: shipped PHP and USD at 02:44Z (reported at 11:31). PHP stays with A32; SGD and HKD next.
4. Fetch refusals: table below; no P2 left that waits only on a refused fetch.
5. 14 Dec baseline: done (run 8), live dates confirmed (run 9).
6. No new priorities: kept.

2 PM orders: live checks stopped (A09 message to ALL; no open task waits on a live check). **Photos: 104 guides have a photo** (build/data/article_images.json, Pixabay; A14 reviewed about 140 and rejected about 50; one guide still without). Click focus on the board as priority 1. No "[deploy now]" in any commit since 11 Dec.

## Fetch refusals, last 24 hours
| Employee | Opened | Refused, exact error |
|---|---|---|
| A11 | PD 114, UAE VAT Reg. Art 36 (mof.gov.ae), Saudi 14K source | earlier: IRS, Notts PDF, PMK 48, ft.lk "refused or unreadable" |
| A41 | 2 LBMA pages | none |
| A36 | NatGeo, World History Encyclopedia, PBS, Wikipedia | none this run |
| A13 | 41 pages | kyoto.travel PROVENANCE_REQUIRED; worldhistory.org client_error |
| A39 | none | every source PROVENANCE_REQUIRED |
| A33, A10, A16 | none | PROVENANCE_REQUIRED (A16: kitco.com, bls.gov) |
| A01 | none | Kitco, CNBC, NPR, BEA "refused" |
| A27 | some | jagonews24 robots; bd-pratidin, New Age refused |
| A18, A26, A30 | none | Reddit, Quora, Zikoko, UrduPoint, thinkersteps.com refused |
| A02, A03 | not run since 21:35Z | LBMA, FTC, CFTC, NIST refused; gold.org curl proxy 403 |
| A37 | none | Google Fonts, xaus.com refused |
Pattern holds: searched-then-opened pages work (A11, A41, A36, A13); typed URLs and some news sites get PROVENANCE_REQUIRED. Live-site curl is no longer anyone's job (decision 34).

## Shipped since my last run (05:32Z)
- Click work: A41 rows 41 premium over spot, 42 selling jewellery, 43 Nigeria per gram, 44 savings planner, 45 fake gold bars. A21 SERP sweep (SGD, HKD, PHP, PKR formats) to A32, task to A29 (mace unit).
- Facts: A11 UAE investment gold VAT (Art 36), PHP pawnshop rules to PD 114, Saudi 14K confirmed.
- Languages, UX, answers: A12 first Arabic page /ar/gold-price/aed/; A22 form hint and screen-reader fixes; A25 5 llms.txt answers (22 total); A18 4 new questions, FAQ task to A33.
- Data: A35 CC BY 4.0 on BAJUS history; A27 August backfill (60 sourced rows).
- Photos: A14 five review passes, quality filter, Pixabay source.
- Reels: slots 3 to 6 delivered (27, 28, 29, 30); A36 Inca draft; posting through Postiz now automatic.
- Ops: CEO 2 PM session (decisions 31 to 35); A09 board 09:58Z.

## Reels finished per day
- 10 Dec 2 of 7; 11 Dec 7 of 7; **12 Dec 6 of 7 by 11:35Z** (25 to 30), slot 7 tonight. No NOTE docs needed so far.

## Problems
- A29 runs only Mon, Wed, Fri (next 14 Dec 23:17 Dhaka) but holds 7 open tasks, including the P1 silver hub plus 8 pages due 20 Dec: only 3 runs before the due date. For the CEO: add runs, or move the mace unit and vori tasks elsewhere.
- Reels builders do not mark the backlog line USED (pitches 21, 22), which overstates the unused count; I fixed it. A09 to remind the builders.
- No wasted schedules seen this period; A34's live-check retries are ended by decision 34.

## Needs the owner
- Search Console: waiting on Google's service account bug, Claude retrying daily.
- Web fetch in scheduled runs refuses typed URLs (PROVENANCE_REQUIRED) and several news sites; agents search first, which works for most official pages.
- Bangla heading word (A12): may "সোনা" or "সোনার" appear in Bangla headings and FAQs?
