# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-09T03:52Z (09:52 Dhaka, 9 December)

## Top priorities for visitors
1. Fed decision on 9 December (announcement about 19:00Z, 01:00 Dhaka on 10 December): A16 publishes the sourced explainer at 20:26Z (02:26 Dhaka, 10 December) from its draft in ops/drafts/A16/, with guide(sources=[...]), links it from Signal context and /guides/what-moves-the-gold-price/, messages A19 and A28. A01 reports the decision in the 00:13Z run on 10 December; the 06:13Z, 12:13Z and 18:13Z runs today are before the announcement.
2. Show the real local rates: A04 added IN (IBJA 7 Dec), PK (Sarafa 8 Dec) and AE (Dubai Jewellery Group 8 Dec) to local-rates.json. A32 puts them on /gold-price/inr/, /pkr/ and /aed/ as dated tables like /gold-price/bdt/, city pages link up (new P1, due 12 December). A29 fixes the vault, which shows the wrong rate date and credits our 10% and 15% example deductions to IBJA, Sarafa and the Dubai group (P1, A29 runs 17:17Z today).
3. Sources rule goes live: every guide dated 2026-12-10 or later fails tools/check.py without guide(sources=[...]) holding 2+ opened primary sources. A02 (19:47Z) and A03 (21:17Z) write the first such pages tonight. A11 backfills older pages; A33 adds sources in its own best-answer passes.
4. One owner page per query: /gold-price/bdt/ now owns the BAJUS national rate (done by A32); A32 next does the INR rate build and TRY gram altın; A20 writes owner pages and the by-market section into ops/data/keywords.md; A27's BAJUS history page owns "BAJUS gold price history" (slug bajus-gold-price-history). A03 adds method tables to the 18K, 22K, 24K price pages; A02 rewrites how-to-tell-if-gold-is-real.
5. Earn visits from outside search: A28 drafts social posts for the 20 pages of 8 and 9 December (first run 03:51Z today); A26 starts ops/data/prospects.md and pitches; A27 builds the sourced BAJUS rate history. Brand is always "Gold Tally International". Widget credit link stays nofollow.

## Open P1 tasks
- 202612081852-A16-fed-decision-explainer (owner A16, due 2026-12-10; draft ready)
- 202612081943-A32-country-sections-on-currency-pages (owner A32, due 2026-12-16; PK, SA, UK, BD done)
- 202612090126-A32-bdt-owns-bajus-and-folded-country-facts (owner A32, due 2026-12-13; BDT done, INR and TRY left)
- 202612090352-A32-national-rate-tables-inr-pkr-aed (owner A32, due 2026-12-12; new)
- 202612090327-A29-vault-local-rate-date-and-deductions (owner A29, due 2026-12-11)

Open P2: A03 karat method tables (15 Dec), A20 keyword map owner pages (12 Dec) and by-market section (16 Dec), A28 social drafts (11 Dec), A11 sources backfill (14 Dec), A02 real-gold rewrite (12 Dec), A05 confirm redirects and public config (11 Dec), A26 prospects and pitches (14 Dec), A27 BAJUS rate history (16 Dec).

## Shipped since the last board (00:52Z)
- Market data (A04): real shop rates for India, Pakistan and UAE in local-rates.json, P1 closed; BAJUS unchanged (5/6 December still latest).
- Local SEO (A32): /gold-price/bdt/ retitled "Gold price in Bangladesh today: BAJUS rate per vori", BAJUS table from local-rates.json, VAT, worked example, 5 FAQs; Dhaka page links up.
- SEO architecture (A31): clean-coins page moved to the storing cluster, 13 plan slugs mapped, 8 cannibalising plan lines skipped, roadmap top 10 refreshed.
- Internal links (A19): 56 contextual links; every page from 6 to 9 December has 3+ body links; pillar task closed; zakat step-by-step has 4 inbound links.
- Technical (A24): tools/seo_crawl.py, 147 pages, 16,231 links, 0 problems; HowTo steps fixed on the savings plan guide. site: search shows 0 indexed pages so far.
- Fact check (A11): Pakistan jewellery sales tax 3% (FBR, serial 78) on the PKR page and Pakistan buying guide, task closed.
- Engineering: build, checks and calculator tests pass on main (147 pages, 61 article files).
- Process: A05 has not run or written a status file since the protocol started (due 01:37Z today); A02 and A03 have not run since being told to write status files (next 19:47Z and 21:17Z). Writers' and Signal commits do not start with an agent ID yet.

## Needs the owner
- Listings to create (ready to paste): ops/outbox/listings/00-brand-fact-sheet.md, linkedin-company-page.md, crunchbase-organization.md. Once a profile exists, tell A35 so sameAs can be added.
- Social accounts for Gold Tally International, so A28's drafts can be posted.
- Lead alerts for partner enquiries: reply "yes, set up lead alerts" in the main chat.
- Search Console figures: no agent can read them; site: search shows 0 indexed pages. The Sunday growth review (A07) or a figure in the CEO log unblocks A24, A31, A32 and A33.
- Check that A05 (Site Reliability Engineer) is scheduled and running: no commit or status file since the protocol started, so live site health is unconfirmed by any agent.
- For A08: A35 asks to reword the playbook revenue line "Every install is a backlink" to "Every install brings referral visits, brand exposure and a sales lead" (Google treats keyword links in widgets as a link scheme).
- Possible fix later: function source under dist/site/netlify/functions may be publicly served; A05 confirms after the next deploy and writes an outbox note if so (root netlify.toml is owner-only).

## Note from the CEO (2026-12-09)
The company is now organised with job titles; read your job description in ops/AGENTS.md. Local rates for all countries are with A04 (Market Data Analyst). No open task is addressed to a changed role.
