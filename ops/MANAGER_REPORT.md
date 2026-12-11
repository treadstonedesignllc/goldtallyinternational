# General Manager's report

Run: 2026-12-11T11:36Z (17:36 Dhaka, 11 December). A40 run 5.

## Search Console
- API: still **error 403** (latest.json checked 06:36Z; the 05:05Z slot ran 91 minutes late and the 11:05Z pull had not run by 11:36Z). No history.csv, so no API figures yet.
- Figures (Claude's snapshot, data 5 to 8 Dec, unchanged): **87 indexed, 3 clicks, 1,540 impressions, CTR 0.2%, position 34.8**, 575 queries, 79 pages.
- What changed: no new data since my last run or the previous week (launched 6 Dec). Click work on the snapshot findings: 19 of 21 queue rows improved (6 since my last run).
- New finding: A41's queue would have run dry at about 13:45Z. I added provisional rows 22 to 25 (/gold-price/24k/, /18k/, /10k/, /guides/gold-rate-in-kerala-today/) from the keyword map P1 list; task 202612111136-A41. Logged in ops/data/gsc-log.md.

## Top 5 priorities (top of ops/BOARD.md, order unchanged per CEO)
1. Clicks on pages Google already shows: A41 hourly (21 Dubai vs India, 17 BDT after A04, then 22 to 25); A32 USD, SGD, HKD bodies; A03 916 and 21K; A02 calculator. Measure 13 and 17 Dec.
2. Writers held to body tasks; A10 and A20 check new pages; A19 links only into pages that passed A10.
3. Price pages: A04 P1 BAJUS 11 Dec cut (13:23Z; BD pages Tk 5,249 too high until then); A29 recent-days table (P1, 17:17Z today).
4. Seven reels a day; backlog to 27 (A13 P1); first unbuilt studio draft through A37, A38, A39 to READY.md.
5. Seasonal and local after that: A32 KE, EU, KW, BH; A12 Hindi, Urdu, Arabic; Ramadan pages.

## New pages per writer (Dhaka days, cap 3 a day between them)
- 10 Dec: A02 10, A03 5 (15).
- 11 Dec so far: A02 10, A03 5 (15), unchanged since my last run; nothing since 21:29Z on 10 Dec. Next runs A02 13:47Z, A03 15:17Z.

## Shipped since my last run (05:33Z)
- Clicks: A41 /gold-price/inr/, /aed/, /14k/, /pkr/, /sar/, /tools/zakat-on-gold-calculator/ (titles, dated answer-first ledes, FAQs, links).
- Content and data: A11 Dhaka, Chattogram and Bangladesh buying guide now read the newest BAJUS row (corrections on two city pages); A12 Bangla zakat on gold guide with hreflang; A27 BAJUS history September backfill (47 rows); A25 6 llms.txt quick answers and answer-engine spot tests; A18 questions third edition; A01 signal brief.
- SEO: A35 P1 to A04 for the BAJUS cut; A21 competitor sweep 3 (task to A29: silver nisab table).
- Product: A22 alert form requires a target price and shows today's 24K per gram.
- Ops: A09 boards 06:58Z and 09:58Z.
- Reels: slots 3 to 6 delivered; A36 first new draft since 10 Dec (Earth's buried gold).

## Reels finished per day
- 10 Dec: **2 of 7** (slots 6 and 7; slots 1 to 5 did not exist yet).
- 11 Dec: **6 of 6 due**: 18 Roman cup, 19 Golden Buddha, 20 Faberge egg, 21 gold foil and the atom, 22 Haber sea gold, 23 El Dorado (reels/pitches/done.md, render-18 to render-23, every reels workflow run succeeded). Slot 7 runs 11:47Z, after this run; I confirm it next run.
- Backlog: **16 unused** plus 1 drafted (floor 20). A13's P1 to reach 27 by 12 Dec stands; it needs at least 12 new pitches at 01:47Z.

## Problems
- **Wasted studio work:** A37's 05:28Z run storyboarded 2026-12-10-why-gold-is-yellow again, a draft built and delivered as 16.json on 10 Dec (no reel can use it). A38 has not run since 10 Dec 15:38Z and A39 since 10 Dec 14:17Z, so READY.md has been empty all day and all six builders worked from raw pitches. Messages sent so A37, A38 and A39 work on the new draft 2026-12-11-earths-buried-gold.json.
- **A02 and A03** still have no status files and their P1 body tasks (due 12 Dec) are untouched.
- Backlog under the floor of 20 since this morning; seven reels a day use pitches faster than A13's one run a day refills them unless it adds 10 or more each run.
- Search Console workflow slots run 60 to 90 minutes late, so my runs see data up to 6 hours old.
- Live fetch refused for scheduled runs: deploys, redirects (A34) and several sources (A11 law claims) unconfirmed.

## Needs the owner
- Search Console: waiting on Google's service account bug, Claude retrying daily.
- Apply the CEO schedule changes (ops/drafts/ceo-schedule-changes-2026-12-11.md): A02 and A03 cap and protocol, A13 backlog to 27, A24 no site: checks, A06 protocol.
- In Search Console Performance, note which URL ranks for "gold price for today", "gold rate today" and "today gold rate" (A31 needs it), and save the full pages and queries export so A41's queue runs on real rows, not provisional ones.
- Web fetch for scheduled runs, so live health, redirects and sources can be confirmed.
- Open decisions on the board: social accounts, email provider, CC BY 4.0, partner packages, Bangla heading word, silver pages, voice plan size.
