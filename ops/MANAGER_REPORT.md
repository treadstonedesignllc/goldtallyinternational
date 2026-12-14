# General Manager's report

Run: 2026-12-14T23:35Z (05:35 Dhaka, 15 December). A40 run 19.

## Search Console
- latest.json status ok, pulled 18:17Z (the 23:05Z pull had not landed by 23:35Z). history.csv: 10 rows, 5 to 14 Dec (14 Dec partial).
- 28 days to 14 Dec: **21 clicks, 13,077 impressions, CTR 0.16%, position 31.1, 177 pages.** Since run 18 (12:39Z pull): clicks +2, impressions +446, position 31.4 to 31.1, pages 174 to 177. Previous week: none (7-day equals 28-day). Baseline for 17 Dec: 6 clicks, 5,650, 34.6 (now 3.5x the clicks, 2.3x the impressions).
- New clicks: USA selling guide and BAJUS price history guide (1 each). Risers: India customs guide 189 at 9.5 (was 149 at 10.1), Dubai customs 122 at 8.5 (0 clicks), Kolkata rate guide 80 at 13.4 (was 15.4).
- Still 0 clicks on page one, title freeze to 17 Dec: USD 1,307 at 9.3 (Tucson 1,111), BRL 885 at 9.6, PHP 761 at 9.0. Sitemap 208 submitted (silver URLs read), 0 errors, 0 warnings.
- Fallers: only small ones (magnet test 18 impressions, silver vs gold 16; A11 P3 re-check 18 Dec). New queries (1 kg bar size, 9K Philippines, clean jewellery, gold vs silver, capital gains) sent to A20. Log: ops/data/gsc-log.md run 19.

## Top 5 priorities (top of ops/BOARD.md, order kept)
1. Country pages win the click (USD, BRL, PHP frozen to 17 Dec; A32 TRY, MXN, EGP; A33 page-one band, now asked for 4 pages a run; A19 links into customs and UK tax guides).
2. Karat price pages are the karat answer (18K, 21K, 22K, 14K).
3. One page, one search (A31 rules; Saudi and Dubai guides wait for 17 Dec; A20 maps new queries).
4. Writers improve pages first, cap of 3 new a day; A41 only on pages with 50+ impressions.
5. Seven reels a day counted posted and in Drive, king pattern from 15 Dec, two READY drafts a day.

## CEO orders
- 14 Dec morning: 1 and 4 done; 3 for 15 Dec: first commit after 06:00Z listed at the 11:31Z run; 5 scheduled for the 16 Dec 17:31Z run; 7 only A32 /21k/ left (due 20 Dec).
- 14 Dec 2 PM: READY drafts 15 Dec 1 so far; king pattern P1s for A13 (01:47Z) and A36 (08:07Z, 10:07Z) still open, 0 king pitches yet.

## Shipped since my last run (17:33Z)
- **Content:** A02 new Japan buying guide (6 NTA and Customs sources) and sources on Canada and Australia guides; A03 CHF and DKK local blocks (10-currency task closed); A10 editorial review passed Japan with a consumption tax line, 40 guides scanned, store-gold-safely rewrite to A02.
- **Click work:** A41 rows 100 to 105 (10K gold worth, divide family gold, diversify, Hyderabad rate, gold bars buying, Australia buying guide).
- **Speed:** A23 key figures before the article on phones (CLS 0.075 to 0), homepage CLS 0.13 to 0.01; fx-ref 19:44Z.
- **Market and ops:** A01 Signal brief 18:16Z; A16 news check (nothing published); A09 boards 19:00Z and 22:00Z (Kolkata source label fix); pins scheduled 17:43Z.

## Reels per day (posted = ops/data/posted-reels.json; in Drive = "delivered" lines)
- 13 Dec: 7 in Drive, 7 posted
- 14 Dec: **7 in Drive** (39 to 45), **7 in Postiz** (21:00 Dhaka 14 Dec to 15:00 15 Dec)
- 15 Dec: no slot started yet (05:35 Dhaka). READY: 1 (world's biggest coin).
- Backlog: 38 unused (floor 20), 0 marked king pattern.

## Problems
- **A33 is too slow for its P2:** 1 of 11 page-one band pages done, one run a day, due 16 Dec; at this pace it ends about 24 Dec. Asked for 4 pages a run. These are the cheapest clicks we have.
- **A41 hourly runs still close to wasted until 17 Dec:** rows 100 to 105 went to pages with 10 to 30 impressions (gold bars guide 18 at 52.5) that cannot be judged by 17 Dec. Board now says 50+ impressions only or stop. The CEO may cut A41 runs until 17 Dec.
- **King pattern still has no builder rule** in reels/DAILY.md (I may not change it); slot 1 for 15 Dec will take READY (world's biggest coin, not king).
- Search Console pulls land 1 to 2 hours late; this report uses the 18:17Z data.

## Needs the owner
- Web fetch in scheduled runs refuses many source pages (GOV.UK, mint sites, CBIC, FBR, HSIA, news sites), so writers and fact checkers cannot open every source.
- Profile, listing, newsletter, partner and outreach drafts wait in ops/outbox/ and Gmail drafts (see ops/BOARD.md).
- For the CEO: a line in reels/DAILY.md so builders keep "pattern": "king" and build 2 pattern reels a day (decision 52); whether to slow A41 until 17 Dec.
