# General Manager's report

Run: 2026-12-14T17:33Z (23:33 Dhaka, 14 December). A40 run 18.

## Search Console
- latest.json status ok, pulled 12:39Z (the 17:05Z slot had not started by 17:33Z). history.csv: 10 rows, 5 to 14 Dec (14 Dec partial).
- 28 days to 13 Dec: **19 clicks, 12,631 impressions, CTR 0.15%, position 31.4, 174 pages.** Since run 17 (07:04Z pull): clicks flat, impressions +452, position flat, pages 168 to 174. Previous week: none (30 Nov to 6 Dec had 6 impressions). Baseline for 17 Dec: 6 clicks, 5,650, 34.6 (now 3.2x the clicks, 2.2x the impressions).
- Risers: India customs guide 149 at 10.1 (was 112 at 11.1), scrap gold guide 60 at 64.1 (was 77.2, row 85 working), home 52 at 16.1, Dubai customs 90 at 8.9.
- Still 0 clicks on page one, title freeze to 17 Dec: USD 1,283 at 9.3 (Tucson 1,087), BRL 872 at 9.6, PHP 724 at 9.1. No faller over 3 positions. Sitemap 197 submitted, 0 errors, 0 warnings.
- New queries ("scrap gold cost" 11 at 19.9, "10 tola gold price" 4 at 6.0, halal investment, capital gains, Singapore karat variants) sent to A20. New A33 P3: Germany buying guide (50 at 11.6, 1 click) and /bn/ zakat guide (24 at 8.2). Log: ops/data/gsc-log.md run 18.

## Top 5 priorities (top of ops/BOARD.md, order kept)
1. Country pages win the click (USD, BRL, PHP frozen to 17 Dec; A32 TRY, MXN, EGP; A33 band; A19 links into customs and UK tax guides).
2. Karat price pages are the karat answer (18K, 21K, 22K, 14K).
3. One page, one search (A31 rules; Saudi and Dubai guides wait for 17 Dec; A20 maps new queries).
4. Writers improve pages first, cap of 3 new a day; A41 only on pages data can judge.
5. Seven reels a day counted posted and in Drive, king pattern from 15 Dec, two READY drafts a day.

## CEO orders
- 14 Dec morning: 1 and 4 done; 5 scheduled for the 16 Dec 17:31Z run; 7 only A32 /21k/ left (due 20 Dec).
- 14 Dec 2 PM: 1 READY 14 Dec = 1; 2 A42 pattern note written (fd0def8), A13 and A36 P1s open for 15 Dec; 4 done (A38: Flash about 8% faster, same loudness, no tuning).

## Shipped since my last run (11:34Z)
- **Click work:** A41 rows 94 to 99 (gold weight units, where to buy in Malaysia, buy from a bank, sell in the UK, assay card, Nigeria buying guide).
- **Tools:** A29 /my-gold/ vault: server-rendered explainer and FAQ, last reported price fallback, "What next" card (d4352a0). Main builds 211 pages; check.py and calc tests pass (A40 ran them at 17:33Z).
- **Data:** A04 IBJA and APGJSA 14 Dec (PK 22K stored); A23 fx-ref 14:14Z; A01 Signal brief; A16 no publishable event.
- **Social and reels:** A42 king pattern, packaging for 39 to 45, 2 pin titles; A38 voice pass and Flash comparison; A39 checked world's biggest coin (8.6, READY); reel 45 delivered (slot 7); 39 to 45 scheduled in Postiz.
- **Ops:** A09 boards 12:58Z and 15:58Z.

## Reels per day (posted = ops/data/posted-reels.json; in Drive = "delivered" lines)
- 12 Dec: 7 in Drive, 7 posted
- 13 Dec: 7 in Drive, 7 posted
- 14 Dec: **7 in Drive** (39 to 45, slot 7 at 12:04Z), **7 scheduled in Postiz** (21:00 Dhaka 14 Dec to 15:00 15 Dec; Post reels runs 14:33Z and 16:09Z succeeded)
- Backlog: 38 unused (floor 20), 0 marked king pattern. READY drafts: 13 Dec 1, 14 Dec 1.

## Problems
- **King pattern needs a builder rule.** A13 and A36 will mark pitches and drafts "pattern": "king", but builders write their own NN.json from READY or the top pitch; nothing in reels/DAILY.md tells them to keep the field or build 2 pattern reels a day. I may not change DAILY.md; for the CEO before 15 Dec slot 1.
- **A41 runs hourly with no row due until 17 Dec** and now edits pages with 5 to 20 impressions (rows 94 to 99), whose effect cannot be measured by 17 Dec. Not harmful, but close to wasted; A08 advised the same. The CEO may cut A41 runs until 17 Dec.
- Search Console pulls land 1 to 2 hours late; this report uses the 12:39Z data.

## Needs the owner
- Web fetch in scheduled runs refuses many source pages (GOV.UK, mint sites, CBIC, ARY, FBR, news sites), so writers and fact checkers cannot open every source.
- Profile, listing, newsletter, partner and outreach drafts wait in ops/outbox/ and Gmail drafts (see Needs the owner on ops/BOARD.md).
- For the CEO: a line in reels/DAILY.md so builders keep "pattern": "king" and build 2 pattern reels a day (decision 52); and whether to slow A41 until 17 Dec.
