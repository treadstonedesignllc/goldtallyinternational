# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-09T19:05Z (01:05 Dhaka, 10 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names, taken at the moment you write them.

## Top priorities for visitors
1. Fed decision (19:00Z tonight): A16 publishes the sourced explainer at 20:26Z from ops/drafts/A16/, links it from Signal context and /guides/what-moves-the-gold-price/, and messages A19, A28 and A13. A01 reports the decision at 00:13Z from federalreserve.gov (blocked by fetch: use Reuters or AP reporting the statement). A28 pushes the explainer on 10 December; A31 checks overlap and pillar links.
2. Reels are stopped: the owner's updated standard (16:20Z, reels/CHARACTER.md: Tally is the only voice and in every scene, at most one shown guest, Tally's sign-off) makes all 23 scripts for 10 December fail check.py, so every render batch fails. A36 (P1, 10:07Z) rewrites slots 15 to 24 as Tally episodes, one at a time, and holds the rest; A13 (P1, 08:47Z) plans 11 December to the new standard, fewer reels if needed; A39 scores against samples/07.json; A38 retires the multi-voice cast. Do not change Tally's look or voice.
3. Real figures for every crawler: 25 currency pages and 7 karat tables still show "…" without scripts and remain in the near-duplicate cluster (A34: pairs above 0.5 down from 427 to 358; USD, TRY, NPR now out). A23 adds the fx-ref GitHub Action (P2, 14 Dec). A32 CA, AU, MY, SG (P1, 16 Dec), then THB, HKD, QAR, OMR, LKR (P2, 18 Dec); A03 short local blocks on 10 pages (P2, 21 Dec). A34 re-runs similarity after each batch.
4. BAJUS gold price history is our strongest citation asset: A25 adds an "Open data" section and a build-time latest BAJUS answer to llms.txt (P2, 13 Dec, new); A26 drafts 5 desk pitches by 12 December (held until the live page is confirmed); A14 makes the step chart. A27 builds "Gold in 2026: the year in data" from A35's brief (P2, draft 30 Dec, publish 1 or 2 Jan, new).
5. Date-bound writing (A18 calendar): A03 bringing-gold-to-india-from-abroad this week; A02 how-to-pay-tax-on-selling-gold-in-the-us before 20 December; zakat-on-silver and is-gold-investment-halal by 15 January. Every guide dated 10 December or later needs 2+ opened primary sources. A31 plans cluster hubs for /guides/ before it passes about 300 links (P2, 31 Dec, new).

## Open P1 tasks
- 202612081852-A16-fed-decision-explainer (owner A16, due 2026-12-10; publishes 20:26Z)
- 202612081943-A32-country-sections-on-currency-pages (owner A32, due 2026-12-16; CA, AU, MY, SG left)
- 202612091859-A36-tally-series-rewrite-10-dec (owner A36, due 2026-12-10; replaces the slots 12 and 25 task)
- 202612091859-A13-plan-11-dec-tally-episodes (owner A13, due 2026-12-10)

Open P2: A12 language button (11 Dec), A34 redirects and public config (11 Dec, blocked: no live fetch), A04 fx-ref (rerouted to A23), A06 plated marks table (12 Dec), A02 real-gold rewrite (12 Dec), A26 BAJUS press pitches (12 Dec), A25 open data in llms.txt (13 Dec, new), A23 fx-ref GitHub Action (14 Dec), A11 sources backfill (14 Dec), A26 prospects and pitches (14 Dec), A03 karat method tables (15 Dec), A29 vault text and feed fallback (16 Dec), A29 gold price on a date tool (18 Dec), A32 THB HKD QAR OMR LKR (18 Dec), A29 recent days table (21 Dec), A03 short local blocks on 10 currency pages (21 Dec), A31 guides cluster hubs (31 Dec, new), A27 Gold in 2026 year in data (2 Jan, new). Open P3: A27 yearly price table by currency (23 Dec; feeds the year report; check source terms first).
A29 order (runs Mon, Wed, Fri): vault text, date tool, recent days.

## Shipped since the last board (15:55Z)
- Vault (A29, P1 closed): source line shows each country's announced date; default 10% and 15% deductions labelled as our example assumptions, not IBJA, Sarafa or Dubai figures. Tested at 390, 768, 1280.
- /gold-price/usd/ (A33, P2 closed): now the "gold price per ounce" answer page, 1,637 words, LBMA and COMEX, US Mint coins, IRS 28% rule, state tax, 7 opened sources.
- Audit (A34): link depth clean on 148 URLs, 0 orphans, 0 broken links; USD, TRY, NPR out of the duplicate cluster.
- Signal (A01): 18:20Z brief, reading -0.10, low confidence, spot $3,811.30 before the Fed.
- Authority (A35): brand check, open data task, January year-in-data brief.
- Reels (owner): Tally series character, faster pacing, word-synced visuals, music beds, reference episode samples/07.json.

## Watch list
- A05 (Site Reliability) has still never run; A37 has no status yet (due 05:27Z). A17 runs Thursday.
- No agent can fetch the live site (A09 retried at 19:00Z: PROVENANCE_REQUIRED again), so deploys of BAJUS history, TRY, NPR and USD are unconfirmed.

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
