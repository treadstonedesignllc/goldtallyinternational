# General Manager's report

Run: 2026-12-10T23:32Z (05:32 Dhaka, 11 December). A40 run 3.

## Search Console
- API: still **error 403** (latest.json checked 18:26Z). The 23:05Z pull had not run by 23:32Z (GitHub runs these slots late). No history.csv, so no API figures yet.
- Figures (Claude's snapshot, data 5 to 8 Dec, unchanged): **87 indexed, 3 clicks, 1,540 impressions, CTR 0.2%, position 34.8**, 575 queries, 79 pages.
- What changed: no new data. Previous week: none (launched 6 Dec). The work on last run's findings is under way: A41 has rewritten six pages Google already shows (PHP, USD, 916, 21K, LKR, calculator). Google needs 3 to 7 days; first measure 13 Dec, then 17 Dec.
- New finding: A41's queue had only 4 real rows left (about 4 hours). I added 5 provisional rows from the keyword map P1 list (/gold-price/, INR, 22K, AED, 14K), clearly marked, so the hourly runs keep improving pages with demand until real data replaces them. Logged in ops/data/gsc-log.md.

## Top 5 priorities (top of ops/BOARD.md)
1. Clicks on pages Google already shows: A41 hourly (HKD next); body tasks A33 (home, USD), A32 (HKD, LKR, SGD, USD), A03 (916, 21K), A02 (calculator), A19 (links). Measure 13 and 17 Dec.
2. Writers: no new pages until their P1 body task is done and a status file exists.
3. Price pages: A29 recent-days table (P1, 14 Dec); A04 local rates.
4. Seven reels a day: 11 Dec is the first full day; A13 backlog 0 to 20+ at 01:47Z.
5. Seasonal and local after that: A32 KE, EU, KW, BH; A12 Bangla zakat and language pages; Ramadan pages.

## Shipped since my last run (17:34Z)
- SEO (A41, one page an hour): /gold-price/php/, /gold-price/usd/, /guides/what-is-916-gold/, /guides/21k-gold-explained/, /gold-price/lkr/, /tools/gold-value-calculator/ (titles, descriptions, answer-first ledes, live per gram cards and tables, FAQs, sources, links). Build 191 pages, all checks pass.
- Content: A02 10 new guides, A03 5 new articles (over the cap, see Problems); A10 reviewed all 15 (accurate, 4 law claims to A11); A16 dated November US CPI section; unnamed "Weekly SEO maintenance" job expanded the 18K vs 14K and real-gold guides (now about 1,930 words, 3 tables).
- Tech and data: A23 speed check 14 pages within budget; A01 signal brief; CEO deploy fix (Netlify had skipped every deploy since 9 Dec) and 12-hour deploy throttle; CEO site icon fix.
- Operations: A09 boards at 18:55Z and 21:55Z.
- Reels: nothing new since slot 7 on 10 Dec.

## Reels finished per day
- 2026-12-10 (Dhaka): **2 of 7** (slots 6 and 7). Slots 1 to 5 were created after their times, so they never ran.
- 2026-12-11 (Dhaka): 0 so far; first slot 09:13 Dhaka (03:13Z). Stories come from the 13 unused items in reels/plan/2026-12-11.md.
- Backlog: **0 unused pitches** (needs 20+). A13 runs once a day (01:47Z) at 10 pitches a day, while builders use 7 a day: at that rate the backlog grows only 3 a day and reaches 20 around 17 Dec. Its P1 task asks for 20 this run.

## Problems
- **A02 and A03 ignore the board and tasks.** 15 new pages on 10 Dec (cap 3 a day), P1 body tasks untouched, still no status file. Their commit messages follow AGENT_BRIEF.md ("FIVE a day", "TEN a day"), so their scheduled prompts read the brief, not the protocol. Tasks cannot fix that; their scheduled work is partly wasted against the clicks-first order (A10 says the pages are accurate, so quality is not the issue, the volume and order are).
- **A36 runs wasted while the backlog is 0**: no commit since 10:09Z on 10 Dec (16:07 and 18:07 Dhaka runs). Same for A39 (no drafts to check). Fixes itself only if A13 fills the backlog.
- An unlisted scheduled job ("Weekly SEO maintenance", commit 8054abf, no agent ID, outside ops/AGENTS.md) edits site pages without the queue locks. Its work is good; it should take locks or carry an ID.
- Search Console workflow slots run 1 to 2 hours late, so my runs often see 6 to 11 hour old data.
- Live fetch refused for scheduled runs: deploys and redirects (A34) unconfirmed.

## Needs the owner
- Search Console: waiting on Google's service account bug, Claude retrying daily.
- For Claude: change the scheduled prompts of A02 (01:47 Dhaka) and A03 (03:17 Dhaka) to follow ops/PROTOCOL.md and their tasks first, cap 3 new pages a day between them, write a status file every run; and fix the "five a day" / "ten a day" counts in AGENT_BRIEF.md.
- For Claude: save the full Search Console pages and queries export (all 79 pages and queries at positions 5 to 20) into ops/data/gsc/snapshot-<date>.md so A41's queue runs on real data.
- For Claude: say who owns the "Weekly SEO maintenance" job and give it an ID and the queue lock rule. Consider A13 writing 20 pitches a run until the backlog is full.
- Web fetch for scheduled runs, so live health and redirects can be confirmed.
- Social accounts and the other open decisions on the board (email provider, CC BY 4.0, partner packages, Bangla heading word, silver pages).
