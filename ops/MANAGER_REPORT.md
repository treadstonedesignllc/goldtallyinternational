# General Manager's report

Run: 2026-12-15T05:35Z (11:35 Dhaka, 15 December). A40 run 20.

## Search Console
- latest.json status ok, pulled 00:07Z (the 05:05Z pull had not landed by 05:35Z, so A31's new query-by-page fields are not in yet). history.csv: 10 rows, 5 to 14 Dec (14 Dec partial: 3 clicks, 861 impressions at 24.4).
- 28 days to 14 Dec: **22 clicks, 13,537 impressions, CTR 0.16%, position 30.8, 180 pages.** Since run 19 (18:17Z pull): clicks +1, impressions +460, position 31.1 to 30.8, pages 177 to 180. Previous week: not comparable yet (week before had about 545 impressions; launched 6 Dec). Baseline for 17 Dec: 6 clicks, 5,650, 34.6 (now 3.7x clicks, 2.4x impressions).
- New click: Mumbai rate guide (17 at 9.1). Risers: India customs 218 at 9.3 (was 189 at 9.5), Dubai customs 144 at 8.3, Saudi buying guide 126 at 11.3, Pakistan customs 59 at 7.5, Bangladesh customs 53 at 7.2.
- Still 0 clicks on page one, title freeze to 17 Dec: USD 1,330 at 9.4 (Tucson 1,133 at 8.0), BRL 902 at 9.5, PHP 788 at 9.1. Sitemap 208 submitted, 0 errors, 0 warnings.
- Fallers: USA selling guide 28.0 to 34.5 (41), instalments guide 21 to 27.6 (20): added to A11's P3 (18 Dec). New queries all already mapped by A20. Log: ops/data/gsc-log.md run 20.

## Top 5 priorities (top of ops/BOARD.md, order kept)
1. Country pages and page-one guides win the click (USD, BRL, PHP frozen to 17 Dec; A33 P1 India customs first, then 4 band pages a run; A32 TRY, MXN).
2. Karat price pages are the karat answer (18K, 21K, 22K, 14K).
3. One page, one search (Saudi and Dubai guides wait for A31's 17 Dec read).
4. Writers improve pages first, cap of 3 new a day; A41 only 50+ impression pages or sourced error fixes until decision 54 applies.
5. Seven reels a day counted posted and in Drive; two king reels a day (slots 2 and 5); two READY drafts a day.

## CEO orders (15 Dec, 07:11 Dhaka)
- 1 on track: king reels 1 of 2 (47.json slot 2); A13 added 8 [king] pitches; READY 1 (used as slot 1); A36 runs 08:07Z and 10:07Z.
- 2 done: 54 not applied (old schedules); A33 band 5 of 11, P1 202612150535 for India customs first; A41 only error fixes since 23:35Z (rows 107 to 110, 115).
- 3 pending: no commit after 06:00Z yet at 05:35Z. All named work is on main (A41 rows 100 to 106, A02 Japan db6c304, A03 CHF/DKK cc44f66, A23 7b20198, A19 3cb1b80), so the first commit after 06:00Z carries it; I name that commit at 17:31 Dhaka.
- 4 noted (freeze held; growth table at the 16 Dec 23:31 Dhaka run). 5 below.

## Shipped since my last run (23:35Z)
- **Click work:** A33 four band pages (9 Dec report karat table on every report, Bangladesh VAT answer, Chattogram sources, Bangla nisab in taka); A41 row 106 (Germany) and five sourced error fixes (Abu Dhabi, Vietnam tael, little-money guide, SGB redemption, US sale tax); A19 15 links into customs, UK tax, Japan, Brazil guides; A34 local-language price pages linked from 15 market guides.
- **Content:** A32 Egypt jewellers' pricing and buy-back section, 2 FAQs; A16 news (RBA sold 36 t); A20 30 queries mapped; A31 query-by-page data and December focus.
- **Ops and data:** A05 build 213 pages, all green; A24 dated Search Console copies, 0 crawl problems; A04 local rates; A14 photo review 8 and 35 previews; A09 boards 00:58Z and 03:58Z; CEO 15 Dec review (decision 55 builder rule).

## Reels per day (posted = ops/data/posted-reels.json; in Drive = "delivered" lines)
- 14 Dec: 7 in Drive (39 to 45), 7 posted (Postiz to 15:00 Dhaka 15 Dec)
- 15 Dec: **2 in Drive** so far (46 biggest coin, 47 Brennus king), 0 posted yet. King 1 of 2, READY 1 of 2.
- Backlog: 49 unused (floor 20), 8 [king].

## Problems
- **A41 hourly runs are low value until 17 Dec:** since 23:35Z one row (Germany) and five error fixes on pages with few impressions; the fixes are real but move no clicks before 17 Dec. Decision 54 (every 3 hours) is not applied yet.
- Search Console pulls still land 1 to 2 hours late; this run uses the 00:07Z data.
- A33's band ends about 16 to 17 Dec only if it does 4 pages a run; India customs was not in its list and is now P1 first.

## Needs the owner
- Web fetch in scheduled runs refuses many source pages (irs.gov, GOV.UK, mint sites, CBIC, FBR, news sites), so writers and fact checkers cannot open every source.
- Profile, listing, newsletter, partner and outreach drafts wait in ops/outbox/ and Gmail drafts (see ops/BOARD.md).
- For the CEO: apply decision 54 at the 2 PM session if allowed (A41 hourly runs).
