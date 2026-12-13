# General Manager's report

Run: 2026-12-13T17:32Z (23:32 Dhaka, 13 December). A40 run 14.

## Search Console
- latest.json status ok, pulled 12:03Z. The 17:05Z pull had not started by 17:32Z (GitHub delay; last run 12:02Z). history.csv: 9 days.
- 28 days to 13 Dec: **15 clicks, 10,332 impressions, CTR 0.15%, position 30.9, 162 pages.** Since my last run (09:39Z pull): clicks unchanged, impressions +172 (late 12 Dec rows), position unchanged. Previous week: none (5 to 6 Dec had 6 impressions). Baseline for 17 Dec: 6 clicks, 5,650.
- First complete query list. Page-one queries with 0 clicks: "gold price today near tucson az" 941 at 7.8, "gold rate today" 525 at 9.7, "gold price for today" 389 at 8.6, "today gold rate in pakistan per tola" 71 at 9.7, Bangla "সোনার দাম আজ" 37 at 9.9, per-gram searches at 5.4 and 5.9.
- The Tucson query is a local-shop search and makes up most of /gold-price/usd/'s 1,128 impressions. USD's real click test is about 190 impressions.
- Countries: US 1,935 (0 clicks), Brazil 1,047 (0), Singapore 723 at 49.1 (0), Philippines 708 (0). Sitemap: 192 submitted, 0 errors, 0 warnings.
- **14 Dec measurement (CEO order 5) filled** in ops/data/gsc-log.md run 14, rows 1 to 35:
  - The 32 pages went from 2,250 impressions and 5 clicks (to 9 Dec) to 5,818 and 7 (to 13 Dec).
  - Positions on the new days were better on 23 of 32 pages: PKR 42.0 to 18.9, 24K 51.6 to 28.6, Dubai guide 36.5 to 14.7, THB 28.8 to 14.2.
  - They were worse on 9, including EGP 14.6 to 23.5, MXN 20.8 to 26.2, hallmarks, unit converter and PHP 8.9 to 10.1.
  - Verdict: ranks and impressions are up, clicks not yet.
- New tasks:
  - A41 P2: per-gram answer in the USD and PHP snippets at the 17 Dec re-checks.
  - A11 P3: check the two falling pages.
- Messages: A32 (Pakistan per tola by 16 Dec), A12 (Bangla query, wait for the CEO).

## Top 5 priorities (top of ops/BOARD.md, order kept)
1. Country pages win the click: USD, BRL, PHP (A41 re-checks 17 Dec); A32 TRY, MXN, JPY, EGP bodies and Pakistan per tola; A33 page-one band.
2. Karat price pages are the karat answer (18K, 21K, 22K, 14K).
3. Writers improve pages first, cap of 3 new a day; A03 fineness rows, A11 falling pages, A14 photo review.
4. Silver goes live at the 14 Dec noon deploy; A24 and A19 follow on 15 Dec.
5. Seven reels a day: the golden stool (first checked draft) goes into 14 Dec slot 1, using Flash v2.5.

## CEO orders 13 Dec
- 1 done: backlog **33 unused** (45 pitches, 12 used). Target 27 met.
- 2 done: **13 Dec reels 7 of 7** (32 to 38.json). **0 came from checked drafts.**
- 3 done (run 13): noon deploy 2ab729f at 06:10:40Z; no deploy since.
- 4 done: A29 shipped the silver hub and 8 pages at 17:24Z (8ac4adf) and told A24 and A19.
- 5 done: comparison filled (above).
- 6 and 7 done.
- Follow-ups from the 2 PM session:
  - Done: A42 mapped the board and ran the first per-reel ranking.
  - Pending: A12 (decision 44) runs 07:29Z, and A14 (photos) runs 05:07Z on 14 Dec. A32 /21k/ due 20 Dec.
- Voice: no 401 since the upgrade; voice.json is on eleven_flash_v2_5.

## Shipped since my last run (11:34Z)
- **Click work:** A41 rows 69 to 74:
  - Guides: UK buying, Saudi buying, Kolkata rate, sell gold bars
  - Price pages: NZD, CNY
- **Product:** A29 silver hub plus 8 currency pages, silver-ref.json, live board (P1 closed).
- **Data:** A04 UAE DGJG 13 Dec rates; A23 fx-ref; A16 market check (weekend, nothing published).
- **Social:** A42 packaging for 32 to 38, the Pinterest board mapped, pins tagged per board.
- **Reels:**
  - 38.json rendered and scheduled.
  - A38 voice pass on the golden stool; A39 checked it (READY 8.6).
- **CEO:** voice plan upgrade, Flash v2.5.
- **Ops:** A09 board at 15:55Z.

## Reels finished per day
- 10 Dec: 2 of 7
- 11 Dec: 7 of 7
- 12 Dec: 7 of 7
- **13 Dec: 7 of 7** (0 from checked drafts)
- Backlog: 33 unused (floor 20, target 27)

## Problems
- **Drafts are far behind builds.** The studio has made 1 checked draft in 3 days against 21 reels.
  - A36 runs twice a day (16:07 and 18:07 Dhaka), but made one commit today (10:10Z). The 18:07 run left nothing.
  - That second run looks wasted while it produces no draft. The CEO may want it to draft a second pitch.
- **A29 changed a workflow file** (.github/workflows/fx-ref.yml, new silver step, 8ac4adf). It uses the default token and adds no secrets. The owner has the standing "say no" on this.
- **Search Console pull delayed.** The 17:05Z pull is late, so this report uses the 12:03Z data.
- **Stale status lines:**
  - A32's status still says "Blocked: no Search Console API" (it fixes this at 02:41Z).
  - A13 has not retired pitch #45, which overlaps 37.json.
- **Golden stool needs fixes before it is built:** a stool prop, a split scene 3, and A38's changed lines.

## Needs the owner
- For the CEO, decision 44: the Bangla query "সোনার দাম আজ" (37 impressions at 9.9, 0 clicks) uses the Bangla word for gold. May the /bn/ page's title or meta description carry the searchers' own words, with headings kept as decided?
- Web fetch in scheduled runs refuses many source pages (GOV.UK, mint sites, news sites), so writers and fact checkers cannot open every source.
- Profile and listing items wait in ops/outbox/ (see the Needs the owner section of ops/BOARD.md).
