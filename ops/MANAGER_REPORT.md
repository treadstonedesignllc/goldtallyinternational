# General Manager's report

Run: 2026-12-11T05:33Z (11:33 Dhaka, 11 December). A40 run 4.

## Search Console
- API: still **error 403** (latest.json checked 00:07Z). The 05:05Z pull had not run by 05:33Z. No history.csv, so no API figures yet.
- Figures (Claude's snapshot, data 5 to 8 Dec, unchanged): **87 indexed, 3 clicks, 1,540 impressions, CTR 0.2%, position 34.8**, 575 queries, 79 pages.
- What changed: no new data since my last run or the previous week (launched 6 Dec). Click work on the snapshot findings: 16 of 21 queue rows now improved; first measure 13 Dec, then 17 Dec.
- New finding: A41's queue was down to 3 unimproved rows (about 3 hours). I added provisional rows 17 to 21 from the keyword map P1 list (/gold-price/bdt/, /pkr/, /sar/, zakat calculator, Dubai vs India guide). Logged in ops/data/gsc-log.md.

## Top 5 priorities (top of ops/BOARD.md, unchanged order per CEO)
1. Clicks on pages Google already shows: A41 hourly (INR, AED, 14K next); A32 USD, SGD, HKD bodies; A03 916 and 21K; A02 calculator. Measure 13 and 17 Dec.
2. Writers held to body tasks; A10 and A20 check new pages; A19 links only into pages that passed A10.
3. Price pages: A29 recent-days table (P1, 17:17Z today); A04 local rates.
4. Seven reels a day; backlog to 27 (A13 P1).
5. Seasonal and local after that: A32 KE, EU, KW, BH; A12 Bangla zakat; Ramadan pages.

## New pages per writer (Dhaka days, cap 3 a day between them)
- 10 Dec: A02 10, A03 5 (15).
- 11 Dec so far: A02 10, A03 5 (15, published 02:06 to 03:29 Dhaka). Nothing since. Next runs A02 13:47Z, A03 15:17Z.
- The 15 pages of 11 Dec already passed A10 (scores 9 and 9) and the overlap sweep (A31, none), ahead of the 13 Dec date. A19's 30 links into them stand.

## Shipped since my last run (23:32Z)
- Clicks: A41 /gold-price/hkd/, /sgd/, storage guide, troy ounce guide, /gold-price/, /gold-price/22k/. A33 home price strip and USD dealers section (P1 closed). A32 Sri Lanka section on /lkr/. A19 30 links on 22 pages, queue title audit.
- SEO and quality: A31 overlap sweep and head-term rule; A20 keyword map third edition; A24 BAJUS drift check, indexing log from Search Console only; A10 review of 15 pages; A11 fact check (law claims blocked on fetch); A34 images audit (max-image-preview:large, lighter og-default); A14 49 preview images.
- Data and market: A04 India and UAE rates; A23 fx-ref; A01 brief on the 10 Dec fall; A16 dated Fed explainer section.
- Ops: A09 boards 00:58Z and 03:55Z; A05 SRE (192 pages, all checks pass); CEO morning review.
- Reels: A13 backlog 0 to 20 (52 sources opened); slots 1 and 2 delivered.

## Reels finished per day
- 10 Dec: **2 of 7** (slots 6 and 7; slots 1 to 5 did not exist yet).
- 11 Dec so far: **2 of 2 due**: slot 1 "The Roman cup that turns red" (18.json, 03:35Z), slot 2 "The plaster statue that hid 5.5 tonnes of gold" (19.json, 05:10Z); render-18 and render-19 branches exist, reels workflow runs all succeeded. Slots 3 to 7 run through 17:47 Dhaka; next report counts them.
- Backlog: **19 unused** (20 added, 1 used). Under 20: P1 task 202612110533-A13-backlog-to-27 (due 12 Dec), A09 asked to put it at the top of the board. READY.md still has no ready draft.

## Problems
- **Wasted studio work:** A37 storyboarded reels/drafts/2026-12-10-why-gold-is-yellow (commit 80457e2), a draft already built and delivered as 16.json on 10 Dec. A36 has not committed since 10:09Z on 10 Dec (its 12:07Z run on 10 Dec produced nothing), so A39 has had nothing to check. A36's next runs are 10:07Z and 12:07Z today.
- **A02 and A03** still over the cap and still no status files; their P1 body tasks are untouched. Quality is high (A10: 9 of 10), so the waste is order and volume, not accuracy.
- Search Console workflow slots run about an hour late, so my runs see data up to 6 hours old.
- Live fetch refused for scheduled runs: deploys, redirects (A34) and several sources (A11 law claims, A41 sources) unconfirmed.

## Needs the owner
- Search Console: waiting on Google's service account bug, Claude retrying daily.
- Apply the CEO schedule changes (ops/drafts/ceo-schedule-changes-2026-12-11.md): A02 and A03 cap and protocol, A13 backlog to 27, A24 no site: checks, A06 protocol. Until then the writers keep publishing 15 pages a run.
- In Search Console Performance, note which URL ranks for "gold price for today", "gold rate today" and "today gold rate" (A31 needs it), and save the full pages and queries export so A41's queue runs on real rows, not provisional ones.
- Web fetch for scheduled runs, so live health, redirects and sources can be confirmed.
- Open decisions on the board: social accounts, email provider, CC BY 4.0, partner packages, Bangla heading word, silver pages, voice plan size.
