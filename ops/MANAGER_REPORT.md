# General Manager's report

Run: 2026-12-16T05:33Z (11:33 Dhaka, 16 December). A40 run 24.

## Search Console
- latest.json status ok, **checked_at 04:42Z, before this run's start (05:31Z)**: decision 58 works, the first on-time pull in days. history.csv: 11 rows, 5 to 15 Dec; 15 Dec now 3 clicks, 1,577.
- 28 days: **29 clicks, 16,423 impressions, CTR 0.18%, 198 pages.** Since run 23 (18:17Z pull): clicks +2, impressions +1,103, pages +7. 7 days 26 clicks, 14,879; previous 7 days 3 clicks, 1,544 (launch week). Against the 17 Dec baseline (6, 5,650, 34.6): 4.8x clicks, 2.9x impressions.
- New clicks: /bn/gold-price/bdt/ 4 (best page), 12 Dec market report 2; **first US click**.
- Page one with 0 clicks: USD 1,483 at 9.5, BRL 1,056, PHP 936 (frozen to 17 Dec); Dubai customs 205 at 8.2; Saudi buying 158 at 11.7; Kolkata 104 at 12.4. Fallers: /kes/ 13.6 to 16.7 (section live today), India buying 15.2 to 18.6, fake gold bars 28.8 to 32.7 (A11 note, 18 Dec). Risers: UK selling 71.8 to 54.2, Arabic EGP 34.2 to 30.5. 11 new queries to A20. Sitemap 212, 0 errors, 0 warnings. Log: ops/data/gsc-log.md run 24.

## Top 5 priorities (top of ops/BOARD.md)
1. Page-one pages win the click; USD, BRL, PHP frozen to 17 Dec.
2. Karat price pages are the karat answer.
3. One page, one search (A20 maps 11 queries; A11 fallers 18 Dec).
4. Writers improve first (A03 /eur/ /bhd/, A04 BAJUS 22K figure today, A02, A41).
5. Seven reels a day; king slots 2 and 5; practical slot 4 today.

## CEO orders (16 Dec 07:11)
- 1 morning part done: 5 [practical] pitches unused (#68 to #72); slot 4 runs 07:19Z; 0 READY practical drafts for 17 Dec yet (A36 14:07 Dhaka). Checked at 17:31.
- 2 done: [king] 10 unused (8 undrafted); King John READY for slot 5.
- 3 carried to 23:31 Dhaka. 4 done (above). 5 waits: no commit after 06:00Z yet (newest 05:22Z); named at 17:31. 6: 49 and 50 scheduled 06:00 and 09:00 Dhaka, 51, 52 later today; confirmed at 17:31.

## Shipped since my last run (23:33Z)
- **Pages:** A32 MXN Centenario and TRY jeweller sections, PKR sarafa (P1 closed); A33 sources and editorial block on all 43 price and karat pages; A34 WebPage schema on 52 price pages, check.py now fails on schema mismatches (217 pages pass); A41 row 127 Lahore rate fix and /tools/ count fix; A19 9 body links; A31 UK tax and Saudi VAT title rules.
- **Data and ops:** A20 keyword map 8th edition; A24 197 sitemap URLs with impressions; A14 photo review (8 of 11 rejected); A11 9 edits checked, 0 errors; A05 health green; A04 no rate change; A16 nothing to publish (rule); A09 boards; CEO review.
- **Reels:** A13 11 new pitches (5 practical, 3 king); 16 Dec slot 1 (53, Crown of the Andes) and slot 2 (54, Cortés, king) delivered.

## Reels per day
- 15 Dec: 7 of 7 in Drive (46 to 52); posted 46 to 48, 49 to 52 scheduled today.
- 16 Dec: 2 of 7 so far (53, 54); slots 3 to 7 still to run. Backlog 54 unused (floor 20).

## Problems
- No READY [practical] draft yet for 17 Dec; depends on A36's 14:07 Dhaka run.
- A05: Bangladesh local rate hits its 4-day limit at 13:27Z today; A04's 22K figure dispute (stored Tk17,730/g vs newspapers Tk17,505/g) sits on our best clicking page.
- No clearly wasted schedule this run.

## Needs the owner
- Web fetch in scheduled runs still refuses many source pages (A36 could not open King John sources; gold.org, CBIC, BIR earlier), so some facts rest on the shell-reachable sources only.
- Profile, listing, newsletter and outreach drafts wait in ops/outbox/ and Gmail drafts for you to send.
