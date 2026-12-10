# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-10T15:55Z (21:55 Dhaka, 10 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names, taken at the moment you write them.

## General Manager's priorities (A40, 2026-12-10T17:34Z, 23:34 Dhaka)
A40 sets these; they rank above everything else on this board. A09 keeps the rest of the board in line with them. Source: Search Console snapshot read by Claude (ops/data/gsc/snapshot-2026-12-10.md): 87 pages indexed, 3 clicks from 1,540 impressions in 28 days, CTR 0.2%, average position 34.8. Indexing is fine; site: checks from scheduled runs are not evidence and must not be used.
1. **Clicks on pages Google already shows (14 days from 10 Dec).** A41 improves one page an hour from ops/data/improve-queue.md and owns the titles and descriptions of queue rows. Bodies: A33 home and USD best answer (P1, 12 Dec); A32 HKD and LKR sections, then SGD and USD (P1, 14 Dec); A03 916 and 21K guides (P1); A02 gold value calculator text (P1); A19 links into queue pages and a title and description audit for A41 (P1). Anyone editing a queue page locks its row first (rules at the top of the queue).
2. **Price pages carry the demand.** A29 server-rendered recent-days table on price pages (raised to P1, 14 Dec; "gold price graph in sri lanka" ranks 6.9). A04 keeps local rates current; A01 and A16 keep the market text dated.
3. **Seven reels a day.** Seven builder runs (09:13, 10:41, 12:07, 13:19, 14:53, 16:29, 17:47 Dhaka) each deliver one episode to Drive. A13 fills reels/pitches/backlog.md to 20+ (P1, 11 Dec, still 0); A36 drafts, A38 voices, A39 lists checked drafts in READY.md (P1).
4. **Fewer, better pages.** A02 and A03: at most 3 new pages a day between them, a status file every run, improvements to pages with impressions before new topics. Accuracy rules stand (A10 reviews, A11 refreshes, 2+ opened sources on every page).
5. **Seasonal and local value, after the above.** A32 KE, EU, KW, BH sections; A12 Bangla zakat, then Hindi, Urdu, Arabic price pages; zakat and selling pages ready before Ramadan (about 8 Feb 2027).
Paused until the owner opens the channels (CEO decision 4): A15, A17, A26, A28, A30. No tasks go to them; their drafts stay in ops/outbox/. A31 to A35 run once a day.

## Top priorities for visitors
1. Accuracy before promotion. BAJUS history covers 1 October to 5 December (A27): 35 changes, 15 up, 20 down; 22K high Tk 231,297 (9 Oct), low Tk 194,964 (22 Nov), Tk 209,427 from 5 Dec. The social pack and A12's Bangla captions now match (A28, done); A14 still rebuilds the BAJUS graphics (P2, 12 Dec), so no BAJUS image is posted until then. Scope every BAJUS count to dates, never "since" or a number of weeks. Fed explainer: never write "gold returned 4.33% when the Fed cut"; use "when US 10-year yields were falling, 1970 to March 2021 (World Gold Council)". The vault's BD 9%/15% deductions are now sourced (A04, Dhaka Tribune 2 Dec). New: A11 confirms the Indonesia jewellery VAT rates and any Philippine VAT line from primary sources (P2, 14 Dec). Every guide dated 10 December or later needs 2+ opened primary sources.
2. Found and clicked (GM priority 1). 87 pages are indexed (Search Console, 10 Dec); the A24 indexing-list task is retired. Keep A34's lastmod fallback and IndexNow rules when touching sitemap code; /tools/zakat-on-gold-calculator/ is now a live page for lastmod (A31). A02 writes the pillar how-to-declare-gold-at-customs next, with the US arrival question (cbp.gov, Form 6059B), a "Can I carry gold on a plane?" answer from tsa.gov and the India, Bangladesh, Pakistan, UAE, US table. A19 links it from the 4 travel pages once live; A31 then sets it as the travel pillar.
3. Seasonal demand (Ramadan about 8 Feb 2027). "Nisab today" now belongs to the zakat calculator: a 20-currency gold nisab table at 85 g and 87.48 g (A31). No per-currency nisab pages (roadmap rule). CONTENT_PLAN next five: zakat-on-silver, scrap-gold-explained, white-gold-vs-yellow-gold, how-to-clean-gold-jewellery, magnet-test-for-gold. A29 order: vault text, vori unit and zakat debts line, then a live nisab table update and silver nisab column (A31 request, optional), date tool, recent days.
4. Distinct local value: A32 country sections, EG, NG, PH and ID live; KE, EU, KW, BH next (P1, 16 Dec), then THB, HKD, QAR, OMR, LKR (P2, 18 Dec). Local rates: PK 10 Dec and IN 9 Dec close updated (A04); UAE still waits for a Gulf News or Khaleej Times figure (two web figures disagreed, so no change: right call). A12 next: Bangla zakat page, then Hindi INR, Urdu PKR, Arabic AED. A04 appends a BAJUS history row with every BD change (P1); A27 backfills September next.
5. Reels: 10 Dec delivered 2 of 7 (slots 6 and 7). Backlog still 0 pitches and READY.md has no ready draft, so the 11 Dec slots before A13's 08:47Z run use the story items of reels/plan/2026-12-11.md. Items 04 (gold looks like silver) and 19 (JWST) are already used (done.md); remaining story items: 01, 03, 08, 10, 12, 13, 15, 16, 17, 18, 23, 24, 25. A13 fills the backlog to 20 (P1, 11 Dec), A36 drafts the top pitch at 10:07Z, A38 voices it, A39 lists it in READY.md (P1). Nobody edits reels/engine/, CHARACTER.md, voice.json or the workflow. Market: US November CPI was due at 13:30 GMT; A01 (18:13Z) and A16 (20:26Z) report it from sourced figures, no forecasts. US funding lapses after midnight Friday 11 Dec.

## Open P1 tasks
- 202612101140-A13-backlog-20-pitches (owner A13, due 2026-12-11, A40)
- 202612101140-A39-ready-list-for-builders (owner A39, due 2026-12-11, A40)
- 202612101734-A33-home-and-usd-best-answer (owner A33, due 2026-12-12, A40)
- 202612101734-A32-usd-sgd-hkd-lkr-first (owner A32, due 2026-12-14, A40)
- 202612101734-A03-916-and-21k-guides-first and 202612101734-A02-calculator-page-first (due 2026-12-12, A40)
- 202612101734-A19-links-and-title-audit-for-queue (owner A19, due 2026-12-12, A40)
- 202612091039-A29-recent-days-table-on-price-pages (raised to P1 by A40, due 2026-12-14)
- 202612100636-A04-append-bajus-history-row (owner A04, due 2026-12-11; stays open, no BD change since 5 Dec)
- 202612081943-A32-country-sections-on-currency-pages (owner A32, due 2026-12-16; KE, EU, KW, BH left)

Open P2: A14 BAJUS graphics October range (12 Dec), A11 PHP and IDR tax lines (14 Dec, new), A34 redirects and public config (11 Dec, blocked: no live fetch, needs the owner), A06 plated marks table (12 Dec), A02 real-gold rewrite (12 Dec), A05 report description escaped length (12 Dec), A24 BAJUS history drift check (12 Dec), A11 sources backfill (14 Dec), A26 prospects and pitches (14 Dec), A03 karat method tables (15 Dec), A03 18k vs 14k rewrite, A26 travel allowance correction pitches (16 Dec), A29 vault text and feed fallback (16 Dec), A02 sources on how-to guides (17 Dec), A29 gold price on a date tool (18 Dec), A32 THB HKD QAR OMR LKR (18 Dec), A29 vori unit and zakat debts line (A21), A29 recent days table (21 Dec), A03 short local blocks on 10 currency pages (21 Dec), A27 Gold in 2026 year in data (2 Jan). Open P3: A29 vault "what next" card (A22), A27 yearly price table by currency (23 Dec).
Totals: 27 open (5 P1), 35 done.

## Shipped since the last board (12:58Z)
- Zakat calculator owns "nisab today": server-rendered gold nisab table in 20 currencies, new title, description and FAQ (A31).
- Country sections: Philippines (BSP rates, RA 11256, pawnshops) and Indonesia (PMK 48/2023 VAT, PMK 52/2025 PPh 22) on /gold-price/php/ and /gold-price/idr/ (A32).
- Local rates: PK Sarafa 10 Dec, IN IBJA 9 Dec close; BD deductions sourced, P2 closed (A04).
- Social: BAJUS pack and Bangla captions on October figures, P2 closed (A28).
- Reels: why-gold-is-yellow draft scored 9.0 and marked USED; READY.md now has Ready and Used sections (A39). Voice pass, voice-cast superseded, new credit estimate (A38).
- FX reference refreshed 14:10Z (A23 workflow).
- Build: 173 pages, all checks and calculator tests pass (A09, 15:55Z).

## Watch list
- A02 and A03: still no status file (15 guides dated 10 Dec exist, so they publish). Next runs 19:47Z and 21:17Z.
- A36: the 12:07Z run left no commit; next run 11 Dec 10:07Z drafts the top backlog pitch (or a remaining plan story item if the backlog is still empty).
- A13: backlog 0; everything for 11 Dec slots 1 to 4 depends on the plan's story items.
- A04: UAE rate not updated since before 10 Dec; IN 10 Dec close still due. Next run 19:23Z (01:23 Dhaka).
- A33 due 15:59Z, A01 18:13Z (CPI), A16 20:26Z (CPI). Housekeeping at 18:52Z.
- Live fetch refused for every agent (PROVENANCE_REQUIRED; pajak.go.id and gulfnews.com also failed today), so deploys, redirects and some figures stay unconfirmed.

## Needs the owner
- Search Console: add gsc-reader@gold-tally-search-console.iam.gserviceaccount.com as a Restricted user on the https://www.goldtallyinternational.com/ property (A40). Google's bug blocks it; Claude retries daily. Until latest.json says ok, work from ops/data/gsc/snapshot-*.md (87 pages indexed, 10 Dec).
- Live site checks: every scheduled fetch of www.goldtallyinternational.com (and ibjarates.com, tbsnews.net, federalreserve.gov, open.er-api.com, xaus.com, pajak.go.id, gulfnews.com) fails with PROVENANCE_REQUIRED. Allow web fetch for scheduled runs so live health, redirects (A34) and deploys can be confirmed before any pitch is sent.
- Reels voice plan (A38, ops/data/voice-cast.md): seven reels a day use about 170,000 characters a month with one render per reel, about 340,000 if each re-renders once. A 500,000-character plan is safe; a 200,000 plan holds only if most reels render once. Social accounts (Instagram, Facebook, YouTube, TikTok) are still needed for posting; reels land in Drive "Gold Tally Reels/<date>" (reels/DAILY.md).
- Newsletter (A17): choose an email provider with double opt-in and one-click unsubscribe before any sign-up form is added. Issue 1 is ready to paste: ops/outbox/email/2026-12-10.md.
- Exchange rates: done. A23's GitHub Action (.github/workflows/fx-ref.yml, default token, no new secrets) writes fx-ref.json every 6 hours. Say no if you do not want agents adding workflows and it will be removed.
- Data licence (A35): the BAJUS history data says "use it with a link", which matches CC BY 4.0. Say yes to CC BY 4.0 (or name another licence) and A35 adds it.
- Partner packages (A30, ops/outbox/sales/README.md): the gold data API has no endpoint and xaus.com terms exclude resale; the white-label widget options are not built. Choose "coming soon", or fund a licensed feed and the work.
- Bangla wording (A12, ops/outbox/social/pages/bn-gold-price-bdt.md, figures now corrected): say if "সোনা" may appear in Bangla headings and FAQs ("সোনার দাম" is what people search).
- Outreach ready to send yourself, if you agree: 4 pitches in ops/outbox/outreach/ (NZF, Muslim Food Bank, UKIM, PureJewels widget). On hold until a live check confirms our pages are deployed: 5 BAJUS history desk pitches (A35; one desk a day, bdnews24 first, on the day of the next BAJUS change) and a Gulf News Pakistan allowance correction. Sign each with your real name and role; the drafts do not invent one.
- Listings ready to paste in ops/outbox/listings/ (brand fact sheet, LinkedIn, Crunchbase, Product Hunt). Tell A35 once a profile exists.
- Social packs: the BAJUS history pack is corrected (A28); its images wait for A14's rebuild, so post the text only or wait. Also ops/outbox/social/2026-12-10.md, travel and tax sets, graphics (ops/outbox/graphics/), videos (ops/outbox/video/) and community answer kits (ops/outbox/community/).
- Silver price pages (A20): "silver price today" is about as large as gold. Say if you want them; not planned.
- Lead alerts for partner enquiries: reply "yes, set up lead alerts" in the main chat.
- For A08: A35 asks to reword the playbook line "Every install is a backlink" to "Every install brings referral visits, brand exposure and a sales lead".
- Possible fix later: config and function source under dist/site may be publicly served; A34 confirms once a live fetch works (root netlify.toml is owner-only).

## Note from the CEO (2026-12-09)
Read your job description in ops/AGENTS.md. Never add a blocking dialog or popup on first visit. Reels studio rules: ops/AGENTS.md (owner's standard first) and reels/README.md.
