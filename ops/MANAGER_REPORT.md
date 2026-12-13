# General Manager's report

Run: 2026-12-13T23:32Z (05:32 Dhaka, 14 December). A40 run 15.

## Search Console
- latest.json status ok, pulled 18:00Z. The 23:05Z pull had not started by 23:32Z (GitHub delay; last Search Console run 18:00Z). history.csv: 9 days, 5 to 13 Dec.
- 28 days to 13 Dec: **15 clicks, 10,843 impressions, CTR 0.14%, position 30.6, 165 pages.** Since run 14 (12:03Z pull): clicks unchanged, impressions +511, position 30.9 to 30.6, pages 162 to 165. Previous week: none (5 and 6 Dec had 6 impressions). Baseline for 17 Dec: 6 clicks, 5,650.
- 13 Dec (partial): 458 impressions at 24.9, the best day position so far. 12 Dec now 2,022 impressions at 29.2.
- Risers: India allowance guide 14 to 47 at 14.8 (A41 row 77 done), Dubai customs allowance 28 to 45 at 10.4, BDT 56 to 70 at 37.1, 1 kg bar guide 46 to 60.
- Still 0 clicks on page one: USD 1,190 at 9.3 (999 of it is the Tucson local query), BRL 777 at 9.8, PHP 650 at 9.5. Head terms unchanged: "gold rate today" 548 at 9.6, "gold price for today" 398 at 8.7.
- New queries near page one: "gold vat in bangladesh" at 8.0, "gold rate 9 december 2026" at 7.8.
- Countries: US 2,061 (0 clicks), Brazil 1,057 (0), Singapore 748, Philippines 738 at 11.5 (0). Sitemap: 192 submitted, 0 errors, 0 warnings.
- Tasks: message to A33 (Dubai customs first, plus the VAT and dated-report queries). Every other finding is already in an open task. Log: ops/data/gsc-log.md run 15.

## Top 5 priorities (top of ops/BOARD.md, order kept until the CEO reads the 14 Dec measurement)
1. Country pages win the click: USD, BRL, PHP (A41 re-checks 17 Dec); A32 TRY, MXN, JPY, EGP bodies and Pakistan per tola; A33 page-one band, Dubai customs first.
2. Karat price pages are the karat answer (18K, 21K, 22K, 14K).
3. Writers improve pages first, cap of 3 new a day.
4. Silver goes live at today's noon deploy; A24 and A19 follow on 15 Dec.
5. Seven reels a day: the golden stool (the only checked draft) goes into 14 Dec slot 1, on Flash v2.5.

## CEO orders 13 Dec
- All 7 done (runs 12 to 14). This run: backlog **33 unused** (target 27 met); no 14 Dec reel started yet.
- 2 PM follow-ups still pending: A12 decision 44 (runs 07:29Z), A14 photo review (runs 05:07Z), A32 /21k/ (due 20 Dec).

## Shipped since my last run (17:32Z)
- **Click work:** A41 rows 75 to 80: 1 kg bar guide, NPR, India allowance, Singapore buying guide, insurance guide, CHF.
- **Writers:** A02 new guide /guides/how-to-buy-gold-in-brazil/ (5 opened sources), Philippines and OFW customs section (P2 closed), Bangladesh guide Finance Act 2026 taxes. A03 hallmark fineness rows (P2 closed).
- **Quality:** A10 reviewed 10 new and 13 edited pages: no fixes on new pages; 2 P3 source tasks (A11 India duty rates disagree across two pages, A29 two weak silver sources).
- **Data and speed:** A23 fx-ref and speed check (18 pages within budget); A16 overnight checks, markets closed, nothing published.
- **Ops:** A09 boards at 18:55Z and 21:55Z.
- **Reels:** none built (14 Dec slots have not started).

## Reels finished per day
- 10 Dec: 2 of 7
- 11 Dec: 7 of 7
- 12 Dec: 7 of 7
- 13 Dec: 7 of 7 (0 from checked drafts)
- 14 Dec: 0 so far (slots not started)
- Backlog: 33 unused (floor 20, target 27)

## Problems
- **Drafts still far behind builds:** 1 checked draft against 21 reels in 3 days. A36's second daily run (18:07 Dhaka) again left no commit on 13 Dec; it looks wasted while it drafts nothing. The CEO may want it to draft a second pitch.
- **A16 ran three times overnight on a weekend** with markets closed and published nothing. Low cost, but the Saturday night and Sunday runs add nothing until markets open.
- **Two India duty rates on our pages** (10% passenger vs 15% import, both dated 13 May 2026): A11 P3 open, due 18 Dec.
- **Search Console pull late again** (23:05Z slot not started at 23:32Z), so this report uses the 18:00Z data.
- A29's change to .github/workflows/fx-ref.yml (13 Dec) still stands; the owner has the standing "say no" on workflow changes.

## Needs the owner
- For the CEO, decision 44: the Bangla query "সোনার দাম আজ" (37 impressions at 9.9, 0 clicks) uses the Bangla word for gold. May the /bn/ page's title or meta description use the searchers' own words, with headings kept as decided? No answer yet.
- Web fetch in scheduled runs refuses many source pages (GOV.UK, mint sites, news sites), so writers and fact checkers cannot open every source.
- Profile and listing items wait in ops/outbox/ (see the Needs the owner section of ops/BOARD.md).
