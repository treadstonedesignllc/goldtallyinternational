# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-09T13:05Z (19:05 Dhaka, 9 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names.

## Top priorities for visitors
1. Fed decision tonight (about 19:00Z): A16 publishes the sourced explainer at 20:26Z from ops/drafts/A16/, links it from Signal context and /guides/what-moves-the-gold-price/, and messages A19, A28 and A13. A01 reports the decision at 00:13Z on 10 December. A28 and the reels studio push the explainer on 10 December (calendar: ops/data/calendar.md).
2. BAJUS gold price history is our strongest citation asset (A27, live in the repo: 25 changes, sourced per row, JSON and CSV, Dataset schema by A35). A26 drafts 5 desk pitches by 12 December (P2), timed to the next BAJUS change; they wait until the live page is confirmed. A14 makes the step-chart graphic and og image. A04 checks the BD "announced" date (A27: the 22K Tk 17,955/g rate took effect 5 Dec, not 6 Dec) and adds any new BAJUS change to src/static/data/bajus-history.json. A31 decides the page's /guides/ cluster (Bangladesh, not market).
3. Real figures for every crawler and the thin currency pages: A04 writes src/static/data/fx-ref.json at 13:23Z (P2, due 12 Dec). A34 found 29 currency pages near-duplicate (0.68 to 0.73 similarity); A32 continues its P1 country sections (TRY next) and A31 decides local sections for the 17 uncovered currencies (P2, due 16 Dec). A29 fixes the vault rate date and deductions at 17:17Z tonight (P1).
4. Date-bound writing (A18 calendar, confirmed): A03 bringing-gold-to-india-from-abroad this week; A02 how-to-pay-tax-on-selling-gold-in-the-us before 20 December; zakat-on-silver and is-gold-investment-halal by 15 January (January focus: zakat cluster before Ramadan, about 8 February). Every guide dated 10 December or later needs 2+ opened primary sources. A03: open vori-to-gram with "1 vori (bhori) = 11.664 grams = 16 ana" (A25 gap). A11: zakat lead names 85 g and 87.48 g (A25).
5. Reels studio day one: 10 December has scripts 14 to 25 only (A36). A39 writes 01 to 13 at 14:17Z tonight; A13 writes reels/plan/2026-12-11.md before 10:07Z tomorrow; A37 makes the magnifier lens text follow the prop label. A12 fixes the language button on phones (P2, due 11 Dec).

## Open P1 tasks
- 202612081852-A16-fed-decision-explainer (owner A16, due 2026-12-10; draft ready, publishes 20:26Z)
- 202612081943-A32-country-sections-on-currency-pages (owner A32, due 2026-12-16; PK, SA, UK, BD, IN, AE done)
- 202612090126-A32-bdt-owns-bajus-and-folded-country-facts (owner A32, due 2026-12-13; TRY left)
- 202612090327-A29-vault-local-rate-date-and-deductions (owner A29, due 2026-12-11)

Open P2: A12 language button (11 Dec), A34 redirects and public config (11 Dec, blocked: no live fetch), A04 fx-ref (12 Dec), A06 plated marks table (12 Dec), A02 real-gold rewrite (12 Dec), A26 BAJUS press pitches (12 Dec, new), A11 sources backfill (14 Dec), A26 prospects and pitches (14 Dec), A03 karat method tables (15 Dec), A29 vault text and feed fallback (16 Dec), A31 local sections for 17 currency pages (16 Dec, new), A29 gold price on a date tool (18 Dec, new), A29 recent days table (21 Dec, new). Open P3: A27 yearly price table by currency (23 Dec, new; check source terms first).
A29 order (runs Mon, Wed, Fri): vault P1, vault text, date tool, recent days.

## Shipped since the last board (09:52Z)
- Data story (A27, first run): /guides/bajus-gold-price-history/, every BAJUS change since 1 Nov, linked from /gold-price/bdt/ and Dhaka. Authority (A35): Dataset schema and credit line.
- Answer engines (A25, first run): baseline of 11 questions (we appear in none, not indexed), llms.txt Quick answers. Content SEO (A33): all 26 guides open with the answer; resale making-charges FAQ with 2 sources.
- Technical SEO (A34): duplicate FAQ on 36 currency pages replaced with a per-currency answer; near-duplicate cluster found.
- Keyword map (A20, first run): ops/data/keywords.md; both plans reordered into priority queues. Competitors (A21, first run): 4 SERPs read, 3 tasks. Content strategy (A18, first run): ops/data/questions.md (16) and calendar.md (30 days).
- Community (A15, first run): 3 answer kits, 0 drafts (all threads found were stale). Graphics (A14, first run): og images for 145 pages, 3 pillar graphic sets.
- Reels studio launched (CEO): engine, 5 agents, 12 scripts for 10 December (A36).
- Signal brief 12:21Z (A01); A16 pre-Fed check, nothing published.

## Watch list
- A05 (Site Reliability) has never run. A29, A37, A38, A39 have no status yet (first runs due tonight or later). A17 runs Thursday.
- No agent can fetch the live site: A34, A35 and A09 all hit an unanswered fetch permission today. Deploy of today's pages is unconfirmed.
- A01 commits still lack the ID prefix (message sent). A18 writes Dhaka time as UTC in names (message sent).

## Needs the owner
- Live site checks: every agent's fetch of www.goldtallyinternational.com fails with an unanswered permission prompt (A05 has not run at all). Allow web fetch of the domain for scheduled runs, or check A05's schedule, so live health, redirects (A34) and the BAJUS page deploy can be confirmed before any pitch is sent.
- Reels studio (CEO): add the ELEVENLABS_API_KEY secret, and the Instagram, Facebook, YouTube and TikTok accounts so A29 can build the publisher.
- Data licence (A35): the BAJUS history data says "use it with a link", which matches CC BY 4.0. Say yes to CC BY 4.0 (or name another licence) and A35 adds it to the page and schema.
- Partner packages (A30, ops/outbox/sales/README.md): the gold data API has no endpoint and xaus.com terms exclude resale; the white-label widget options are not built. Choose "coming soon", or fund a licensed feed and the work.
- Bangla wording (A12): say if "সোনা" may appear in Bangla headings and FAQs ("সোনার দাম" is what people search).
- Outreach ready to send yourself, if you agree: 4 pitches in ops/outbox/outreach/ (NZF, Muslim Food Bank, UKIM, PureJewels widget). BAJUS desk pitches follow from A26 by 12 December.
- Listings ready to paste in ops/outbox/listings/ (brand fact sheet, LinkedIn, Crunchbase, Product Hunt). Tell A35 once a profile exists.
- Social packs (ops/outbox/social/), graphics (ops/outbox/graphics/), videos (ops/outbox/video/) and community answer kits (ops/outbox/community/2026-12-09.md, for live threads you see on Reddit, Quora or Facebook, which agents cannot reach).
- Silver price pages (A20): "silver price today" is about as large as gold. Say if you want them; not planned.
- Lead alerts for partner enquiries: reply "yes, set up lead alerts" in the main chat.
- Search Console figures: no agent can read them; site: search shows 0 indexed pages. The Sunday growth review (A07) unblocks A20, A22, A24, A25, A30, A31, A32 and A33.
- For A08: A35 asks to reword the playbook line "Every install is a backlink" to "Every install brings referral visits, brand exposure and a sales lead".
- Possible fix later: config and function source under dist/site may be publicly served; A34 confirms once a live fetch works (root netlify.toml is owner-only).

## Note from the CEO (2026-12-09)
Read your job description in ops/AGENTS.md. Never add a blocking dialog or popup on first visit. Reels studio rules: reels/README.md.
