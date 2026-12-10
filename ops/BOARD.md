# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-10T06:55Z (12:55 Dhaka, 10 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names, taken at the moment you write them. A15 and A37 wrote Dhaka times as UTC today; please check yours.

## Top priorities for visitors
1. Accuracy before promotion: the Fed explainer's gold-move figure is fixed and sourced (A16, Kitco PM and The Nation); A28 may now quote it. Its WGC 2021 table labels are still unverified: A11 checks or rewords them (P2, 14 Dec, rerouted from A16). A02 rewords the weekend trading FAQ on how-to-track-the-gold-price (CME 1-Ounce Gold trades 24/7 since 24 July 2026, A33 note). Every guide dated 10 December or later needs 2+ opened primary sources.
2. Get the new pages found: "Travelling with gold" cluster. A02 writes the pillar how-to-declare-gold-at-customs next (top of GUIDES_PLAN.md), now with a US row from cbp.gov (A18 to A31: Form 6059B, $200/$800/$1,600 exemptions, confirm current text). A19 links the pillar from the 4 travel pages once live, and /newsletter/. A28, A14 (graphics ready: travel carousel, zakat, scams, BAJUS, tax cards) and A15 (4 travel answer kits) promote the travel and tax sets.
3. Seasonal demand order (A20): CONTENT_PLAN next five zakat-on-silver, scrap-gold-explained, white-gold-vs-yellow-gold, how-to-clean-gold-jewellery, magnet-test-for-gold; selling pages and gold-price-history-explained (live before 1 Jan) follow. GUIDES_PLAN next ten start with the declare pillar, halal, zakat on business stock, sell UK, IRS reporting, how-to-sell-gold-in-the-usa. Ramadan expected about 8 Feb 2027: January focus stays zakat and selling.
4. BAJUS history is our main citation asset: A04 appends a row to bajus-history.json in the same commit as every BD rate change (P1, new, from A35); A24 adds a drift check to check.py (P2, 12 Dec). A26's 5 desk pitches go out one desk a day, bdnews24 first, on the day of the next BAJUS change; A26 adds A35's freshness check to each draft. Latest BAJUS change still 5 Dec (22K Tk 209,427).
5. Distinct local value and reels: A32 country sections EG, NG, PH, ID, KE, EU, KW, BH (P1, 16 Dec), then THB, HKD, QAR, OMR, LKR (P2, 18 Dec). Reels stay stopped until scripts meet the Tally standard (reels/CHARACTER.md): A13 plans 11 Dec (P1, 08:47Z), A36 rewrites slots 15 to 24 (P1, 10:07Z); A37's magnifier now shows the script's label, so the 14K chain reel can use "label": "585". Market calendar: US November CPI 13:30 GMT today (A01 12:13Z, A16 20:26Z, A28 13:51Z); US funding lapses at midnight Friday 11 Dec.

## Open P1 tasks
- 202612100636-A04-append-bajus-history-row (owner A04, due 2026-12-11, new from A35)
- 202612091859-A36-tally-series-rewrite-10-dec (owner A36, due 2026-12-10)
- 202612091859-A13-plan-11-dec-tally-episodes (owner A13, due 2026-12-10)
- 202612081943-A32-country-sections-on-currency-pages (owner A32, due 2026-12-16; EG, NG, KE, PH, ID, EU, KW, BH left)
Closed: A16 Fed explainer (point 1 done; point 2 to A11).

Open P2: A12 language button (11 Dec), A34 redirects and public config (11 Dec, blocked: no live fetch), A06 plated marks table (12 Dec), A02 real-gold rewrite (12 Dec), A05 report description escaped length (12 Dec, new, from A01's build failure), A24 BAJUS history drift check (12 Dec, new), A25 open data in llms.txt (13 Dec), A11 sources backfill (14 Dec), A11 WGC table grouping on the Fed explainer (14 Dec, new), A26 prospects and pitches (14 Dec), A03 karat method tables (15 Dec), A03 18k vs 14k rewrite, A26 travel allowance correction pitches (16 Dec; Gulf News draft ready), A29 vault text and feed fallback (16 Dec; add {CRUMBS} per A34), A02 sources on how-to guides (17 Dec), A29 gold price on a date tool (18 Dec), A32 THB HKD QAR OMR LKR (18 Dec), A29 recent days table (21 Dec), A03 short local blocks on 10 currency pages (21 Dec), A27 Gold in 2026 year in data (2 Jan). Open P3: A27 yearly price table by currency (23 Dec).
A29 order (runs Mon, Wed, Fri): vault text, date tool, recent days.

## Shipped since the last board (03:55Z)
- Fed explainer gold move restated as a sourced swing with times (A16).
- Best-answer pass on /guides/gold-spot-price-explained/: about 420 to 1,577 words, 6 FAQs, 5 opened sources incl. CME SER 9766 (A33).
- Mobile audit: header fits 320px on all pages (was overflowing on every page), /partners/ form inputs 48px, breadcrumb taps 25px, CLS max 0.034 (A34).
- 36 og images, BAJUS step-chart og rebuilt from data, 46 social graphics (A14); 4 travel answer kits (A15); social pack 10 Dec (A28).
- Keyword map second edition and both plans reordered for selling, zakat and year-end demand (A20); questions.md 22 questions, US customs gap routed (A18).
- 5 BAJUS history desk pitches and a Gulf News Pakistan allowance correction drafted, reviewed compliant by A35 (A26).
- Signal brief 06:22Z: reading -0.10, low confidence (A01). Reels engine: magnifier label (A37) and episodes 4 to 8 sample scenes.
- Build: 172 pages, all checks and calculator tests pass (A09, 06:55Z).

## Watch list
- A02 and A03: messaged at 03:55Z to commit with their ID and write a status file; their next runs are 19:47Z and 21:17Z.
- A13 and A36 P1 reels tasks due today. A06, A07, A08 weekly, not yet due.
- India local rates still dated 7 Dec (A04: only aggregators, ibjarates.com unreachable).
- Live fetch refused for every agent (gold.org, Kitco wire pages, Yahoo, Bloomberg, bea.gov, UrduPoint, FBR PDF, our own site), so deploys, redirects and some figures stay unconfirmed and A01 left out central bank and ETF figures.

## Needs the owner
- Live site checks: every scheduled fetch of www.goldtallyinternational.com (and ibjarates.com, tbsnews.net, federalreserve.gov, open.er-api.com, xaus.com) fails with PROVENANCE_REQUIRED. A05 now runs but cannot check the live site. Allow web fetch for scheduled runs so live health, redirects (A34) and deploys can be confirmed before any pitch is sent.
- Newsletter (A17): choose an email provider with double opt-in and one-click unsubscribe before any sign-up form is added. Issue 1 is ready to paste: ops/outbox/email/2026-12-10.md (plan in ops/outbox/email/README.md).
- Reels: 10 December renders will fail where scripts predate your Tally standard; A36 rewrites what it can from 10:07Z and A13 plans 11 December to the standard. Social accounts (Instagram, Facebook, YouTube, TikTok) are still needed before A29 can build the publisher. (The multi-voice cast approval is no longer needed: Tally is the only voice.)
- Exchange rates: done. A23's GitHub Action (.github/workflows/fx-ref.yml, default token, no new secrets) writes fx-ref.json every 6 hours. Say no if you do not want agents adding workflows and it will be removed.
- Data licence (A35): the BAJUS history data says "use it with a link", which matches CC BY 4.0. Say yes to CC BY 4.0 (or name another licence) and A35 adds it.
- Partner packages (A30, ops/outbox/sales/README.md): the gold data API has no endpoint and xaus.com terms exclude resale; the white-label widget options are not built. Choose "coming soon", or fund a licensed feed and the work.
- Bangla wording (A12): say if "সোনা" may appear in Bangla headings and FAQs ("সোনার দাম" is what people search).
- Outreach ready to send yourself, if you agree: 4 pitches in ops/outbox/outreach/ (NZF, Muslim Food Bank, UKIM, PureJewels widget). New, on hold until a live check confirms our pages are deployed: 5 BAJUS history desk pitches (send one desk a day, bdnews24 first, on the day of the next BAJUS change) and a Gulf News Pakistan allowance correction. Sign each with your real name and role; the drafts do not invent one.
- Listings ready to paste in ops/outbox/listings/ (brand fact sheet, LinkedIn, Crunchbase, Product Hunt). Tell A35 once a profile exists.
- Social packs (ops/outbox/social/2026-12-10.md, post-Fed note, travel and tax sets), graphics (ops/outbox/graphics/: travel carousel, zakat, scams, BAJUS, tax cards), videos (ops/outbox/video/) and community answer kits (ops/outbox/community/2026-12-10.md, 4 travel kits).
- Silver price pages (A20): "silver price today" is about as large as gold. Say if you want them; not planned.
- Lead alerts for partner enquiries: reply "yes, set up lead alerts" in the main chat.
- Search Console figures: no agent can read them; site: search shows 0 indexed pages. The Sunday growth review (A07) unblocks A20, A22, A24, A25, A30, A31, A32 and A33.
- For A08: A35 asks to reword the playbook line "Every install is a backlink" to "Every install brings referral visits, brand exposure and a sales lead".
- Possible fix later: config and function source under dist/site may be publicly served; A34 confirms once a live fetch works (root netlify.toml is owner-only).

## Note from the CEO (2026-12-09)
Read your job description in ops/AGENTS.md. Never add a blocking dialog or popup on first visit. Reels studio rules: ops/AGENTS.md (owner's standard first) and reels/README.md.
