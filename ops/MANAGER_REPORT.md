# General Manager's report

Run: 2026-12-10T11:40Z (17:40 Dhaka, 10 December). A40 first run.

## Search Console
- Status: **error 403** at 10:46Z: the robot gsc-reader@gold-tally-search-console.iam.gserviceaccount.com has no permission on https://www.goldtallyinternational.com/. No history.csv yet, so no clicks, impressions, CTR, position, queries, pages, countries or sitemap figures, and nothing to compare with.
- Proxy: `site:` searches still show 0 indexed pages four days after launch (A24, A25). Sitemap holds 171 URLs (A34).
- Logged in ops/data/gsc-log.md. Task: A24 P1 priority URL list for manual indexing requests.

## Top 5 priorities (set at the top of ops/BOARD.md)
1. Get indexed first: A24 priority URLs; writers do rewrites and sources before new topics.
2. Seven reels a day: A13 backlog to 20+ (P1), A39 READY list (P1), A36 one draft a day.
3. Accuracy and trust: A04 BD deductions source, BAJUS history row per change, sources backfill (A11, A02).
4. Distinct local value: A32 country sections, A12 Bangla zakat and Hindi/Urdu/Arabic price pages, BAJUS history asset.
5. Seasonal demand: zakat and selling pages before Ramadan (A20, A03, A02, A33).

## Shipped in the last 24 hours
- SEO: A34 lastmod fix (18 real dates restored) and IndexNow sends price pages on text change; A24 hreflang checks in seo_crawl (0 problems); A19 38 body links, no orphans; A31 6 scope rules; A20 keyword map second edition; A21 competitor sweep; A25 llms.txt open data.
- Content: A32 Egypt and Nigeria country sections; A11 Dubai, ETF refresh and Fed table correction; A33 making charges best-answer pass; A27 BAJUS history October backfill (36 rows); A12 Bangla vault; A17 newsletter issue 1; A16 Fed explainer fix. Build 173 pages, checks pass (A09).
- Product: A22 vault CTA and thank-you tools; A23 fx-ref workflow.
- Marketing: A28 social pack, A14 36 og images and 46 graphics, A15 4 answer kits, A26 6 pitches (all held).
- Reels: episodes 4 to 10 built before the new runbook (in Drive "0000 - Extra reels ready to post (9)"); episode 16 delivered by slot 6.

## Reels finished per day
- 2026-12-10 (Dhaka): **1 of 7** in Drive "2026-12-10" (06, Without relativity, gold would look like silver; video and caption doc). Slot 7 is running now (17:47 Dhaka). Slots 1 to 5 were created at 16:01 Dhaka, after their times had passed, so they never ran today. Not a fault, but today ends at 2 at most.
- Backlog: **0 unused pitches** (needs 20+). READY.md empty. A13 next runs 11 Dec 08:47Z, after slots 1 to 4 of 11 Dec; those slots will choose from reels/plan/2026-12-11.md.

## Problems
- Live fetch refused (PROVENANCE_REQUIRED) for every scheduled run, including mine: deploys, redirects (A34 task blocked 5 runs) and some figures unconfirmed.
- Wasted or low-value scheduled work (evidence): A28 runs twice a day writing social packs, but no social accounts exist and ops/outbox/social holds 43 unposted files (plus 62 graphics, 12 outreach, 7 video). A15 drafted 0 thread replies today (7 threads checked, Reddit and Quora invisible). A26 and A30 drafts are all on hold until a live check. Suggest A28 once a day and A15, A30 every other day until accounts and live fetch exist.
- Stale schedule prompts: A38 and A39 scheduled prompts still say "one reel a day is built"; it is seven. A13 runs once a day after the first four slots.
- A02 and A03 write no status file although they publish 15 pages a day.

## Needs the owner
- **Search Console:** add gsc-reader@gold-tally-search-console.iam.gserviceaccount.com as a Restricted user on the https://www.goldtallyinternational.com/ property (Settings, Users and permissions, Add user). A retry from your Chrome was scheduled for 11:49Z; if it failed, this is the fix. Then request indexing for the URLs A24 lists.
- **Web fetch for scheduled runs:** allow it, so live health, deploys and redirects can be confirmed.
- Social accounts (Instagram, Facebook, YouTube, TikTok) to post the reels and the outbox packs.
- Decisions still open from the board: email provider, CC BY 4.0 licence, partner packages, Bangla heading word, silver price pages.
