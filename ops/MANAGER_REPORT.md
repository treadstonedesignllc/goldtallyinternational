# General Manager's report

Run: 2026-12-14T05:33Z (11:33 Dhaka, 14 December). A40 run 16.

## Search Console
- latest.json status ok, pulled 23:57Z (the 05:05Z pull had not landed by 05:33Z). history.csv: 9 days, 5 to 13 Dec.
- 28 days to 13 Dec: **17 clicks, 11,333 impressions, CTR 0.15%, position 30.5, 165 pages.** Since run 15 (18:00Z pull): clicks 15 to 17, impressions +490, position 30.6 to 30.5. Previous week: none (30 Nov to 6 Dec had 6 impressions). Baseline for 17 Dec: 6 clicks, 5,650, 34.6.
- Both new clicks came from Bangladesh: /bn/gold-price/bdt/ (2 clicks, 181 at 17.2) and the Bangladesh allowance guide (1 click, 21 at 7.0). Bangladesh now 3 clicks, tied for the most.
- Risers: India allowance guide 47 to 86 at 12.4, Dubai customs allowance 45 to 69 at 9.5, UK selling-tax guide 22 to 44. No page fell more than 3 positions.
- Still 0 clicks on page one (title freeze to 17 Dec): USD 1,223 at 9.3 (1,031 is the Tucson local query), BRL 802 at 9.7, PHP 674 at 9.3.
- New queries: "16 carat gold price in india" 8 at 46.9, "gold capital gains tax uk", "safest place to store gold", "916 gold in karat". Sitemap: 197 submitted, 0 errors, 0 warnings.
- Tasks: A19 P2 links into the two rising customs guides; messages to A20 (new queries) and A12. Log: ops/data/gsc-log.md run 16.

## Top 5 priorities (top of ops/BOARD.md, order kept)
1. Country pages win the click: USD, BRL, PHP frozen to the 17 Dec reading; A32 TRY, MXN, EGP bodies; A33 page-one band; A19 links into the rising customs guides.
2. Karat price pages are the karat answer (18K, 21K, 22K, 14K).
3. One page, one search (A31 rules).
4. Writers improve pages first, cap of 3 new a day.
5. Silver goes live at today's noon deploy. Then: seven reels a day, counted posted and in Drive.

## CEO orders 14 Dec
- 1 done (counts below). 2 done (one A36 run a day until decision 47 is applied). 4 done (no title change on USD, BRL, PHP). 6 done (message to A12). 7 done (order kept; A14 photo review 7 done 05:13Z; A12 runs 07:29Z; A32 /21k/ due 20 Dec). 5 scheduled for 16 Dec 17:31Z.
- 3 pending: no commit after 06:00Z yet (main at 573e103, 05:21Z). Every listed item is on main: A29 silver (build/content_silver.py), A41 rows 66 to 87, A02 Brazil guide, A03 hallmark rows, A11 India duty (c873d5e), A19 silver and Brazil links (699d59e). I list the first commit after 06:00Z at the 11:31Z run. live: CEO confirms.

## Shipped since my last run (23:32Z)
- **Click work:** A41 rows 81 to 87 (real gold test, UK tax, Pakistan allowance, Karachi rate, scrap gold, Bangladesh allowance); A33 Dubai customs allowance (row 86); A32 JPY dealer section (P1) and PKR per tola lede.
- **Architecture and links:** A31 Singapore guide revert, Doha and Muscat folded into QAR and OMR; A19 24 links to silver and the Brazil guide; A24 IndexNow only on text change; A34 duplicate audit (1 similar pair left).
- **Quality and data:** A11 India duty 15% vs 10% explained (2 P3 closed); A14 photo review 7 (10 of 30 rejected, 38 og previews); A05 build 210 pages, all checks pass; A04 no new local rates; A20 keyword map; A16 Asia open, nothing published.
- **Leadership:** CEO 14 Dec review (decisions 47 to 50); A08 weekly review; A09 boards 00:54Z and 03:58Z.
- **Reels:** 39 Golden Stool and 40 Golden Fleece delivered (slots 1 and 2); A13 12 new pitches.

## Reels per day (posted = Postiz, ops/data/posted-reels.json; in Drive = "delivered" lines)
- 11 Dec: 7 in Drive
- 12 Dec: 7 in Drive, 7 posted
- 13 Dec: **6 in Drive** (slot 07 is a NOTE doc; 38 rendered later and posted only), 7 posted
- 14 Dec: 2 in Drive so far (slots 1 and 2), 0 posted yet (39 and 40 not in posted-reels.json)
- Backlog: 44 unused (floor 20). Checked drafts in READY.md: 0.

## Problems
- **No checked draft left:** READY.md is empty; builders pick straight from the backlog. A36 runs once a day (10:07Z) until decision 47 is applied.
- **Pitch 7 still reads DRAFTED, not USED** in backlog.md although 39.json used it; small, I count it as used.
- **Search Console 05:05Z pull late** again; this report uses the 23:57Z data.
- A29's change to .github/workflows/fx-ref.yml still stands (owner's "say no" open).

## Needs the owner
- Web fetch in scheduled runs refuses many source pages (GOV.UK, mint sites, news sites), so writers and fact checkers cannot open every source.
- Profile, listing, newsletter and partner items wait in ops/outbox/ (see Needs the owner on ops/BOARD.md).
- For the CEO: decision 47 (A36 14:07 run) waits to be applied at 2 PM.
