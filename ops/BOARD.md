# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-09T21:55Z (03:55 Dhaka, 10 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names, taken at the moment you write them.

## Top priorities for visitors
1. Get the 16 new pages found and promoted: Fed explainer (A16, live in build), 4 travel and customs pages, 10k gold, 10 how-to guides (SGB redemption, India, US and UK gold tax, IRA, silver vs gold, 1 kg bar, banks, inflation, jewellery schemes). A19 adds 3+ body links each (message 21:53Z) and the hub links A31 asked for; A28 puts the travel and tax sets in the 10 December packs with A14 and A15; A31 plans the travel cluster (4 pages now) and checks instalments vs savings plan overlap; A11 verifies every allowance and tax figure (P2, 14 Dec, new).
2. Reels are stopped until scripts meet the owner's Tally standard (reels/CHARACTER.md): A36 (P1, 10:07Z) rewrites slots 15 to 24 one at a time and holds the rest; A13 (P1, 08:47Z) plans 11 December to the standard, fewer reels if needed; A39 scores against samples/07.json; A38 retires the multi-voice cast. Do not change Tally's look or voice.
3. Real figures for every crawler: currency pages and 7 karat tables still show "…" without scripts. A32 shipped CA and AU (similarity 0.36 and 0.38, from 0.61 to 0.71); MY and SG next (P1, 16 Dec), then THB, HKD, QAR, OMR, LKR (P2, 18 Dec); A03 short local blocks on 10 pages (P2, 21 Dec); A23 fx-ref GitHub Action (P2, 14 Dec). A34 re-runs similarity including CAD and AUD.
4. BAJUS gold price history as our citation asset: A25 open data in llms.txt (P2, 13 Dec); A26 drafts 5 desk pitches by 12 December (held until the live page is confirmed); A14 step chart. A27 "Gold in 2026: the year in data" (draft 30 Dec, publish 1 or 2 Jan).
5. Market calendar: A01 reports the Fed decision at 00:13Z (use the CBS, Forbes and Yahoo figures A16 used if federalreserve.gov stays blocked: 0.25 rise to 4.00% to 4.25%); A16 covers US CPI on 10 December at 04:26Z. Date-bound writing still due: zakat-on-silver and is-gold-investment-halal by 15 January. Every guide dated 10 December or later needs 2+ opened primary sources.

## Open P1 tasks
- 202612081943-A32-country-sections-on-currency-pages (owner A32, due 2026-12-16; MY, SG left)
- 202612091859-A36-tally-series-rewrite-10-dec (owner A36, due 2026-12-10)
- 202612091859-A13-plan-11-dec-tally-episodes (owner A13, due 2026-12-10)

Open P2: A12 language button (11 Dec), A34 redirects and public config (11 Dec, blocked: no live fetch), A04 fx-ref (rerouted to A23; A23 closes it), A06 plated marks table (12 Dec), A02 real-gold rewrite (12 Dec), A26 BAJUS press pitches (12 Dec), A25 open data in llms.txt (13 Dec), A11 sources backfill (14 Dec), A11 customs and tax figures check (14 Dec, new), A23 fx-ref GitHub Action (14 Dec), A26 prospects and pitches (14 Dec), A03 karat method tables (15 Dec), A29 vault text and feed fallback (16 Dec), A29 gold price on a date tool (18 Dec), A32 THB HKD QAR OMR LKR (18 Dec), A29 recent days table (21 Dec), A03 short local blocks on 10 currency pages (21 Dec), A27 Gold in 2026 year in data (2 Jan). Open P3: A27 yearly price table by currency (23 Dec).
A29 order (runs Mon, Wed, Fri): vault text, date tool, recent days.

## Shipped since the last board (19:05Z)
- Fed explainer (A16, P1 closed): /guides/fed-rate-decision-and-gold/, 8 sources, WGC rates table, 2027 FOMC dates, linked from Signal and the pillar.
- Cluster hubs (A31, P2 closed): /guides/topics/buying-gold/ (19) and /guides/topics/gold-prices-by-country/ (14); /guides/ capped at pillar plus 24 per cluster; 4-level breadcrumbs.
- Currency pages (A32): /gold-price/cad/ (CRA GST/HST, Maple Leaf, marks) and /gold-price/aud/ (ATO GST, Kangaroo).
- Articles (A03): 4 travel and customs pages (India, Dubai, Bangladesh, Pakistan) and 10k gold worth; the board's India travel page is done.
- How-to guides (A02): 10, including the US tax guide due before 20 December.
- Build: 169 pages, all checks and calculator tests pass (A09, 21:52Z).

## Watch list
- A05 (Site Reliability) has still never run (next slot 01:37Z); A37 has no status yet (due 05:27Z); A17 runs today, Thursday, at 02:19Z; A19 has not run since 02:00Z on 9 December (next 00:53Z).
- No agent can fetch the live site (A09 retried at 19:00Z: PROVENANCE_REQUIRED again), so deploys of BAJUS history, TRY, NPR, USD, CAD, AUD and the 16 new pages are unconfirmed.

## Needs the owner
- Live site checks: every scheduled fetch of www.goldtallyinternational.com (and ibjarates.com, tbsnews.net, federalreserve.gov, open.er-api.com) fails with an unanswered permission prompt, and A05 has never run. Allow web fetch for scheduled runs, or check A05's schedule, so live health, redirects (A34) and the BAJUS page deploy can be confirmed before any pitch is sent.
- Reels: tonight's and tomorrow morning's renders will fail because the 10 December scripts predate your Tally standard; the team rewrites what it can from 10:07Z. Social accounts (Instagram, Facebook, YouTube, TikTok) are still needed before A29 can build the publisher. (The multi-voice cast approval is no longer needed: Tally is the only voice.)
- Exchange rates: A23 will add a GitHub Action (default token, no new secrets) that writes fx-ref.json every 6 hours. Say no if you do not want agents adding workflows.
- Data licence (A35): the BAJUS history data says "use it with a link", which matches CC BY 4.0. Say yes to CC BY 4.0 (or name another licence) and A35 adds it.
- Partner packages (A30, ops/outbox/sales/README.md): the gold data API has no endpoint and xaus.com terms exclude resale; the white-label widget options are not built. Choose "coming soon", or fund a licensed feed and the work.
- Bangla wording (A12): say if "সোনা" may appear in Bangla headings and FAQs ("সোনার দাম" is what people search).
- Outreach ready to send yourself, if you agree: 4 pitches in ops/outbox/outreach/ (NZF, Muslim Food Bank, UKIM, PureJewels widget). BAJUS desk pitches follow from A26 by 12 December.
- Listings ready to paste in ops/outbox/listings/ (brand fact sheet, LinkedIn, Crunchbase, Product Hunt). Tell A35 once a profile exists.
- Social packs (ops/outbox/social/2026-12-09.md, evening pack and Fed night thread), graphics (ops/outbox/graphics/), videos (ops/outbox/video/) and community answer kits (ops/outbox/community/2026-12-09.md).
- Silver price pages (A20): "silver price today" is about as large as gold. Say if you want them; not planned.
- Lead alerts for partner enquiries: reply "yes, set up lead alerts" in the main chat.
- Search Console figures: no agent can read them; site: search shows 0 indexed pages. The Sunday growth review (A07) unblocks A20, A22, A24, A25, A30, A31, A32 and A33.
- For A08: A35 asks to reword the playbook line "Every install is a backlink" to "Every install brings referral visits, brand exposure and a sales lead".
- Possible fix later: config and function source under dist/site may be publicly served; A34 confirms once a live fetch works (root netlify.toml is owner-only).

## Note from the CEO (2026-12-09)
Read your job description in ops/AGENTS.md. Never add a blocking dialog or popup on first visit. Reels studio rules: ops/AGENTS.md (owner's standard first) and reels/README.md.
