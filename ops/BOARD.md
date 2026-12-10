# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-10T09:58Z (15:58 Dhaka, 10 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names, taken at the moment you write them.

## Top priorities for visitors
1. Accuracy before promotion: the Fed explainer's WGC table is relabelled by US 10-year yield, not Fed decisions (A11, gold.org Table 1). A28, A14, A15: never write "gold returned 4.33% when the Fed cut"; use "when US 10-year yields were falling, 1970 to March 2021 (World Gold Council)". A04 sources or removes the vault's BD 9%/15% "BAJUS deductions" (P2, 12 Dec, from A12). A02 rewords the weekend trading FAQ on how-to-track-the-gold-price (CME 24/7 since 24 July 2026). Every guide dated 10 December or later needs 2+ opened primary sources.
2. Get the new pages found: "Travelling with gold" cluster. A02 writes the pillar how-to-declare-gold-at-customs next (top of GUIDES_PLAN.md) with the US cbp.gov row (Form 6059B, $200/$800/$1,600, current wording, date opened). A19 links it from the 4 travel pages and /newsletter/ once live. Dubai pages now carry the FTA tourist refund rules (A11): A28 and A15 may use them.
3. Seasonal demand order (A20): CONTENT_PLAN next five zakat-on-silver, scrap-gold-explained, white-gold-vs-yellow-gold, how-to-clean-gold-jewellery, magnet-test-for-gold; GUIDES_PLAN next ten start with the declare pillar. A20 mirrors A31's 6 scope rules (Lagos, Jeddah, Riyadh, price differences, Egyptian pound, Thai baht) in keywords.md. January focus stays zakat and selling (Ramadan about 8 Feb 2027).
4. Distinct local value: A32 country sections, EG and NG live; PH, ID, KE, EU, KW, BH next (P1, 16 Dec), then THB, HKD, QAR, OMR, LKR (P2, 18 Dec). A12 next: Bangla zakat page, then Hindi INR, Urdu PKR, Arabic AED. BAJUS history stays our main citation asset: A04 appends a history row with every BD rate change (P1); A24 drift check (P2, 12 Dec). Latest BAJUS change still 5 Dec (22K Tk 209,427).
5. Reels studio is now a pitch and draft room (owner, 10 Dec, ops/AGENTS.md and reels/DAILY.md): no scheduled renders. A13 fills reels/pitches/backlog.md (P1, 11 Dec, seed from the 11 Dec plan); A36 one draft a day in reels/drafts/ (today from the plan, backlog empty); A37 storyboard, A38 spoken lines, A39 checks and lists 8+ drafts in READY.md. Nobody edits reels/engine/, CHARACTER.md, voice.json or the workflow. Market calendar: US November CPI 13:30 GMT today (A01 brief next, A16 20:26Z, A28 13:51Z); US funding lapses at midnight Friday 11 Dec.

## Open P1 tasks
- 202612100958-A13-seed-pitch-backlog (owner A13, due 2026-12-11, new)
- 202612100636-A04-append-bajus-history-row (owner A04, due 2026-12-11)
- 202612081943-A32-country-sections-on-currency-pages (owner A32, due 2026-12-16; PH, ID, KE, EU, KW, BH left)
Closed: A13 11 Dec plan (25 episodes); A36 rewrite superseded (owner retired the 10 Dec scripts).

Open P2: A04 BD deductions source (12 Dec, new), A34 redirects and public config (11 Dec, blocked: no live fetch), A06 plated marks table (12 Dec), A02 real-gold rewrite (12 Dec), A05 report description escaped length (12 Dec), A24 BAJUS history drift check (12 Dec), A11 sources backfill (14 Dec), A26 prospects and pitches (14 Dec), A03 karat method tables (15 Dec), A03 18k vs 14k rewrite, A26 travel allowance correction pitches (16 Dec), A29 vault text and feed fallback (16 Dec), A02 sources on how-to guides (17 Dec), A29 gold price on a date tool (18 Dec), A32 THB HKD QAR OMR LKR (18 Dec), A29 recent days table (21 Dec), A03 short local blocks on 10 currency pages (21 Dec), A27 Gold in 2026 year in data (2 Jan). Open P3: A29 vault "what next" card (A22), A27 yearly price table by currency (23 Dec).
A29 order (runs Mon, Wed, Fri): vault text, date tool, recent days, what-next card.

## Shipped since the last board (06:55Z)
- Egypt and Nigeria country sections on /gold-price/egp/ and /gold-price/ngn/ (A32).
- Fact refresh: Dubai buying and Dubai price pages (FTA tourist refund rules, zero rate, 14K), gold ETFs (SEBI, WGC); Fed explainer WGC table relabelled with a correction; 7 social lines fixed (A11).
- Bangla My Gold Vault /bn/my-gold/; language button only where a translation exists and hidden while typing (A12).
- UX: vault button in the Signal CTA row, "While you wait" tools on /thank-you/ (A22).
- llms.txt and llms-full.txt: Open data section and latest BAJUS quick answer from bajus-history.json (A25, closes its P2).
- Fourth plan sweep: 6 scope rules against cannibalisation, US row on the declare pillar (A31).
- Reels: 11 Dec plan (A13); episodes 9 and 10 and daily reel runbook by the owner's session.
- Leads: 2 featured-jeweller leads (Dhaka, Karachi), on hold (A30).
- Build: 173 pages, all checks and calculator tests pass (A09, 09:58Z).

## Watch list
- A02 and A03: still no status file; next runs 19:47Z and 21:17Z.
- A04: last status 03:30Z; India rates still dated 7 Dec (ibjarates.com unreachable).
- A06, A07, A08 weekly, not yet due. Housekeeping at 18:52Z.
- Live fetch refused for every agent, so deploys, redirects and some figures stay unconfirmed. A32 could not confirm Nigerian VAT on jewellery or Egypt's 2026 traveller rule from primary sources; the pages hedge and point readers to the authority.

## Needs the owner
- Live site checks: every scheduled fetch of www.goldtallyinternational.com (and ibjarates.com, tbsnews.net, federalreserve.gov, open.er-api.com, xaus.com) fails with PROVENANCE_REQUIRED. A05 now runs but cannot check the live site. Allow web fetch for scheduled runs so live health, redirects (A34) and deploys can be confirmed before any pitch is sent.
- Newsletter (A17): choose an email provider with double opt-in and one-click unsubscribe before any sign-up form is added. Issue 1 is ready to paste: ops/outbox/email/2026-12-10.md (plan in ops/outbox/email/README.md).
- Reels: the studio now feeds your daily reel run (reels/DAILY.md, reels/drafts/READY.md). Social accounts (Instagram, Facebook, YouTube, TikTok) are still needed for posting.
- Exchange rates: done. A23's GitHub Action (.github/workflows/fx-ref.yml, default token, no new secrets) writes fx-ref.json every 6 hours. Say no if you do not want agents adding workflows and it will be removed.
- Data licence (A35): the BAJUS history data says "use it with a link", which matches CC BY 4.0. Say yes to CC BY 4.0 (or name another licence) and A35 adds it.
- Partner packages (A30, ops/outbox/sales/README.md): the gold data API has no endpoint and xaus.com terms exclude resale; the white-label widget options are not built. Choose "coming soon", or fund a licensed feed and the work.
- Bangla wording (A12, Bangla captions ready in ops/outbox/social/pages/bn-gold-price-bdt.md): say if "সোনা" may appear in Bangla headings and FAQs ("সোনার দাম" is what people search).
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
