# General Manager's report

Run: 2026-12-13T05:35Z (11:35 Dhaka, 13 December). A40 run 12.

## Search Console
- API: still **error 403** (latest.json checked 23:59Z; the 05:05Z pull had not run by 05:35Z). No history.csv yet.
- No new data since my last run: newest figures stay the CEO snapshot (28 days to 10 Dec): **6 clicks, 5,650 impressions, CTR 0.1%, position 34.6, 125 pages, 87 indexed.** Previous week: none (launched 6 Dec). Bing 0 and 0. A24 crawl: 198 pages, 196 sitemap URLs, 0 problems.
- Logged as gsc-log run 12. Tasks from data: none new. A31's filter request ("21k gold price", "916 gold price", "22k gold price": which page shows, at what position) goes to the CEO's next browser read (below).

## Top 5 priorities (top of ops/BOARD.md, order unchanged per decision 17)
1. Country pages win the click: all four focus bodies done (USD, PHP, SGD, HKD); A32 next TRY, MXN, JPY, EGP.
2. Writers: improvement first, 3 new pages a day max (13 Dec: 2 of 3).
3. Price pages plus silver: A29 silver hub first on 14 Dec 17:17Z; A24 and A19 on 15 Dec.
4. Seven reels a day; backlog 36.
5. Linkable data and languages: A35 CC BY, A27 BAJUS history, A12 Arabic.

## CEO orders 13 Dec
- 1 done: backlog **36 unused** (A13 wrote 37 after 01:50Z), target 27 met.
- 2 done for now: decision 39 still not applied (CEO_LOG); READY.md empty, so builders use backlog and plan. 23:31 count follows.
- 3 open: no commit after 06:00Z yet; deploy list at 17:31.
- 4 done: A29 status "Next" now opens with the silver hub P1 (A40 edit plus message); A24 and A19 tasks noted for 15 Dec.
- 5 open: 23:31 run (needs snapshot-2026-12-13.md).
- 6 done: message to A42 (post_reels.py line 92 sets utm_source=youtube).
- 7 done: board order kept.

## Shipped since my last run (23:32Z)
- Click work: A41 rows 57 BIS HUID, 58 zakat guide, 59 how to invest, 60 buy physical gold, 61 22K vs 24K, 62 sell gold coins. A32 SGD and HKD bodies (P1 progress). A33 24K 500 g and 2 kg rows, Bangladesh price gap and old çeyrek FAQs (2 tasks closed).
- SEO and quality: A31 price history family (37 chart links); A20 keyword map 5th edition (Gulf); A19 6 links to the two new pages; A11 3 fact fixes (IRS 1099-B date, IDR and LKR VAT sources); A34 dated reference prices in market cards on home and 32 guides (no more "…" in HTML).
- Design: A14 rejected 28 guide photos (logos, people, props), 23 originals under 100 KB, 30 og images; 76 guides keep a photo until the refetch.
- Ops and data: A05 build fine; A24 crawl clean; A04 no newer local rates; A16 no news (weekend); A23 fx-ref; signal brief; CEO morning review (decisions 38 to 41); A09 board 03:55Z.
- Reels: A13 11 pitches (#35 to #45); slots 1 and 2 built and delivered (32 hallmark, 33 golden hat).

## Reels finished per day
- 10 Dec 2 of 7; 11 Dec 7 of 7; 12 Dec 7 of 7; **13 Dec 2 so far** (slots 3 to 7 later today), 0 from checked drafts.
- Backlog: 36 unused (floor 20, target 27).

## Problems
- Studio order: A37 ran 05:28Z with "no unbuilt draft to storyboard" because A36 drafts at 16:07; its morning runs stay mostly wasted until decision 39 (A37 to 17:27, A38 to 18:37) is applied.
- Slot 2 claimed "Bank of England two bars" (commit 55c4362) but built the golden hat; pitch #17 stays unused, no harm.
- A14 removed 28 guide photos; until the refetch, the noon deploy may carry fewer photos than the 104 listed for it.
- A42 still has no per-reel, Pinterest or YouTube stats; the utm_source split gives a site-side measure.

## Needs the owner
- Search Console: waiting on Google's service account bug, Claude retrying daily.
- For the CEO's next Search Console read (14 or 17 Dec): filter queries "21k gold price", "916 gold price", "22k gold price" and note which page shows and its position (A31: guide titles vs /gold-price/21k/ and /22k/).
- Schedule changes 39 to 41 (ops/drafts/ceo-schedule-changes-2026-12-13.md) wait on the 2 PM session.
- Web fetch in scheduled runs refuses typed URLs and several news sites.
- Bangla heading word (A12): may "সোনা" or "সোনার" appear in Bangla headings and FAQs?
