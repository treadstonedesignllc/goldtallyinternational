# General Manager's report

Run: 2026-12-14T11:34Z (17:34 Dhaka, 14 December). A40 run 17.

## Search Console
- latest.json status ok, pulled 07:04Z (the 05:05Z slot landed 2 hours late; the 11:05Z pull had not landed by 11:34Z). history.csv: 9 days, 5 to 13 Dec.
- 28 days to 13 Dec: **19 clicks, 12,179 impressions, CTR 0.16%, position 31.4, 168 pages.** Since run 16 (23:57Z pull): clicks 17 to 19, impressions +846, position 30.5 to 31.4 (13 Dec filled in with deep UK impressions), pages 165 to 168. Previous week: none (30 Nov to 6 Dec had 6 impressions). Baseline for 17 Dec: 6 clicks, 5,650, 34.6.
- New clicks: /bn/gold-price/bdt/ (now 3, 183 at 17.1) and the India allowance guide (first click, 112 at 11.1, still rising). Bangladesh 4 clicks leads by country; phones bring 13 of 19.
- UK selling-tax guide 44 to 169 impressions but at 83.4: demand with no rank, so A19 P2 links into it (no text change; row 82 went live today). Saudi buying guide 100 at 12.2 with 0 clicks waits for A31's 17 Dec read.
- Still 0 clicks on page one, title freeze to 17 Dec: USD 1,269 at 9.4 (1,074 Tucson), BRL 853 at 9.6, PHP 706 at 9.2.
- Fallers: 22K vs 24K guide 41 to 49, UK buying guide 61 to 67 (A11 P3 check). New queries ("gold sign number" 5 at 10.0, "30 karat gold" 4 at 7.5, scrap gold and UK tax variants) sent to A20. Sitemap: 197 submitted, 0 errors, 0 warnings.
- Today's deploy 0d67787 went live 12:16 Dhaka; the first pull that can show today's titles is 15 Dec. Log: ops/data/gsc-log.md run 17.

## Top 5 priorities (top of ops/BOARD.md, order kept)
1. Country pages win the click (USD, BRL, PHP frozen to 17 Dec; A32 TRY, MXN, EGP; A33 band; A19 links into customs and UK tax guides).
2. Karat price pages are the karat answer (18K, 21K, 22K, 14K).
3. One page, one search (A31 rules; Saudi and Dubai guides wait for 17 Dec).
4. Writers improve pages first, cap of 3 new a day.
5. Seven reels a day counted posted and in Drive, plus the king pattern (decision 52) and two READY drafts a day (decision 47).
Silver left the list: it went live today.

## CEO orders
- 14 Dec morning: 3 done: first commit after 06:00Z is 0d67787 (06:16:21Z, A01 brief); it carries the silver hub and 8 pages, the Brazil guide, A41 rows to 88, A03 hallmark rows, A11 India duty (c873d5e), A19 silver and Brazil links (699d59e); CEO confirmed Netlify published it. 7: A12 applied decision 49 (07:38Z); A32 /21k/ open to 20 Dec. 5 at 16 Dec 17:31Z.
- 14 Dec 2 PM: 1 done (READY counted daily, below). 2 done: P1 tasks to A42 (pattern note tonight), A13 and A36 (2 of 7 on the pattern from 15 Dec, "pattern": "king"). 3 noted on the board. 4 done: P1 task to A38 (runs 12:37Z). 5 done: done.md line 38 corrected.

## Shipped since my last run (05:33Z)
- **Click work:** A41 rows 88 to 93 (spot price, declare at customs, sell in the USA, fake coins, clean jewellery, white vs yellow gold).
- **Languages and UX:** A12 first Urdu page /ur/gold-price/pkr/, no Bangla word for gold left on /bn/; A22 guide key figures above the first paragraph on phones (109 guides).
- **Accuracy and data:** A11 sources backfill closed (Britannia 31.210 g corrected, Lahore 12 Dec rate); A27 BAJUS June backfill (80 rows); A35 BAJUS dateModified; A25 silver in llms.txt; A21 silver HUID task to A03; A18 questions edition 6.
- **Outreach (drafts only):** A26 India allowance pitches ready for the owner.
- **Reels:** 41 to 44 delivered (slots 3 to 6); A36 drafted the world's biggest coin for 15 Dec; A37 storyboarded it.

## Reels per day (posted = ops/data/posted-reels.json; in Drive = "delivered" lines)
- 12 Dec: 7 in Drive, 7 posted
- 13 Dec: **7 in Drive** (38 uploaded at the CEO's 2 PM session), 7 posted (25 to 38 all scheduled in Postiz)
- 14 Dec: **6 in Drive so far** (39 to 44, slot 6 at 10:54Z; slot 7 tonight), 0 posted yet (the 18:41 Dhaka run schedules them)
- Backlog: 38 unused (floor 20). READY drafts: 13 Dec 1, 14 Dec 0 so far (worlds-biggest-coin waits for A39 tonight).

## Problems
- **No checked draft reached READY.md today.** Decision 47 was applied after the 08:07Z slot, so A36 ran once; two a day start 15 Dec.
- **Pattern reels need the builders too.** Builders take READY first, then the top pitch, and write their own NN.json. For "pattern": "king" to reach 2 of 7 scripts from 15 Dec, reels/DAILY.md may need one line telling builders to keep that field and take 2 pattern items each day. I did not change DAILY.md (owner's standing order); for the CEO.
- A41 runs hourly with no row due until 17 Dec and now edits pages with 18 to 20 impressions (rows 89 to 93). Not wasted, but A08 advised slowing rewrites to what data can judge; the CEO may want fewer A41 runs until 17 Dec.
- Search Console pulls land 1 to 2 hours late; this report uses the 07:04Z data.
- Record fixes: backlog pitch 7 marked USED (39.json), pitch 17 DROPPED (twist repeats 27.json); A13 told in its task.

## Needs the owner
- Web fetch in scheduled runs refuses many source pages (GOV.UK, mint sites, CBIC, ARY, FBR, news sites), so writers and fact checkers cannot open every source.
- Profile, listing, newsletter, partner and outreach drafts wait in ops/outbox/ and Gmail drafts (see Needs the owner on ops/BOARD.md).
- For the CEO: a line in reels/DAILY.md so builders keep "pattern": "king" and build 2 pattern reels a day (decision 52).
