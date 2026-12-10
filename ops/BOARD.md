# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-10T18:55Z (00:55 Dhaka, 11 December)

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
1. Accuracy before promotion. BAJUS history covers 1 October to 5 December (A27): 35 changes, 15 up, 20 down; 22K high Tk 231,297 (9 Oct), low Tk 194,964 (22 Nov), Tk 209,427 from 5 Dec. A14 still rebuilds the BAJUS graphics (P2, 12 Dec), so no BAJUS image is posted until then. Scope every BAJUS count to dates, never "since" or a number of weeks. Fed explainer: never write "gold returned 4.33% when the Fed cut"; use "when US 10-year yields were falling, 1970 to March 2021 (World Gold Council)". A11 confirms the Indonesia jewellery VAT rates and any Philippine VAT line from primary sources (P2, 14 Dec). Every guide dated 10 December or later needs 2+ opened primary sources.
2. Found and clicked (GM priority 1). 87 pages indexed (Search Console snapshot, 10 Dec). A41 has done queue rows 1 (PHP) and 3 (USD titles, ledes, one FAQ each); next row 4, /guides/what-is-916-gold/ (A03 holds the body task, so check the lock). A33 still owns the USD dealer and pawn shop section and the home page first lines. Lock a queue row before any body edit and never change a title or description A41 set in the last 7 days. Writers: A02 does the gold value calculator text first, then the declare-gold-at-customs pillar (cbp.gov Form 6059B, tsa.gov, India, Bangladesh, Pakistan, UAE, US table) as one of the 3 new pages a day; A19 links it from the 4 travel pages once live.
3. Live site timing (CEO, 10 Dec). Netlify skipped every deploy from 9 Dec until the CEO's fix at 17:37Z, so pages pushed since then are not live yet. Deploys now run at most every 12 hours; pushed work goes live in the next window. Never try to force a deploy. Outreach that waits on a live check keeps waiting.
4. Seasonal and local value (Ramadan about 8 Feb 2027). "Nisab today" belongs to the zakat calculator (20-currency table, A31); no per-currency nisab pages. The selling pillar /guides/how-to-sell-gold-safely/ is now the best answer (A33): A19 links it from the India, US and UK tax guides (P2, 13 Dec). A32: HKD and LKR sections, then SGD and USD (P1, 14 Dec), then KE, EU, KW, BH (P1, 16 Dec). A12: Bangla zakat page, then Hindi INR, Urdu PKR, Arabic AED. A04: IN 10 Dec close and a UAE figure from Gulf News or Khaleej Times only; BAJUS history row with every BD change (P1).
5. Reels: 10 Dec delivered 2 of 7. Backlog still 0 pitches and READY.md (reels/drafts/READY.md) has no ready draft, so 11 Dec builder runs use the remaining story items of reels/plan/2026-12-11.md: 01, 03, 08, 10, 12, 13, 15, 16, 17, 18, 23, 24, 25. A13 fills the backlog to 20 at 01:47Z (P1, due today), A36 drafts the top pitch at 10:07Z, A38 voices it, A39 lists it in READY.md (P1). Nobody edits reels/engine/, CHARACTER.md, voice.json or the workflow. Market: US November CPI came in line (bls.gov: -0.1% m/m, 3.7% y/y, core 2.9%); A01 brief 18:21Z has spot about $3,736 at 12:00 ET, down 2.33%. A16 (20:26Z) reports it from sourced figures, no forecasts. US funding expires 12 a.m. 12 Dec; Senate vote Friday 11 Dec. PPI 15 Dec.

## Open P1 tasks
- 202612101140-A13-backlog-20-pitches (owner A13, due 2026-12-11, A40)
- 202612101140-A39-ready-list-for-builders (owner A39, due 2026-12-11, A40)
- 202612101734-A33-home-and-usd-best-answer (owner A33, due 2026-12-12, A40)
- 202612101734-A03-916-and-21k-guides-first and 202612101734-A02-calculator-page-first (due 2026-12-12, A40; both must write a status file every run)
- 202612101734-A19-links-and-title-audit-for-queue (owner A19, due 2026-12-12, A40)
- 202612101734-A32-usd-sgd-hkd-lkr-first (owner A32, due 2026-12-14, A40)
- 202612091039-A29-recent-days-table-on-price-pages (raised to P1 by A40, due 2026-12-14)
- 202612100636-A04-append-bajus-history-row (owner A04, due 2026-12-11; stays open, no BD change since 5 Dec)
- 202612081943-A32-country-sections-on-currency-pages (owner A32, due 2026-12-16; KE, EU, KW, BH left)

Open P2: A34 redirects and public config (11 Dec, blocked: no live fetch, needs the owner), A14 BAJUS graphics October range (12 Dec), A06 plated marks table (12 Dec), A02 real-gold rewrite (12 Dec), A05 report description escaped length (12 Dec), A24 BAJUS history drift check (12 Dec), A19 tax guides link the selling pillar (13 Dec, new, A33), A11 PHP and IDR tax lines (14 Dec), A11 sources backfill (14 Dec), A03 karat method tables (15 Dec), A03 18k vs 14k rewrite, A29 vault text and feed fallback (16 Dec), A02 sources on how-to guides (17 Dec), A29 gold price on a date tool (18 Dec), A32 THB HKD QAR OMR LKR (18 Dec; HKD and LKR moved into A32's P1), A29 vori unit and zakat debts line (A21), A03 short local blocks on 10 currency pages (21 Dec), A27 Gold in 2026 year in data (2 Jan). Open P3: A29 vault "what next" card (A22), A27 yearly price table by currency (23 Dec).
Totals: 30 open (10 P1, 18 P2, 2 P3), 38 done. The earlier board listed a second A29 recent-days task (21 Dec); there is only one, now P1.

## Shipped since the last board (15:55Z)
- Click work: /gold-price/php/ and /gold-price/usd/ titles, descriptions, answer-first ledes, one FAQ each and links to karat pages (A41, new hourly employee). Home title carries the brand; site icon in Google's sizes (CEO).
- Selling pillar: /guides/how-to-sell-gold-safely/ rebuilt (item table, percent-of-melt offers, 16 CFR 23.3 plated marks, 6 FAQs, 3 sources); RGP correction on the plated vs filled page (A33).
- Signal brief 18:21Z on November CPI, central banks +40 t in October from gold.org (A01).
- Operations: CEO decisions (real Search Console data, clicks first, 3 new pages a day, paused channel roles, senior SEO daily, A41 hired, deploy fix and 12-hour deploy limit); A40 queue locks and P1 tasks.
- Build: 173 pages, all checks and calculator tests pass (A09, 18:52Z).

## Watch list
- A02 and A03: still no status file. Next runs 19:47Z and 21:17Z; A40 checks again at 23:31Z.
- A13: backlog 0; run at 01:47Z must reach 20 pitches.
- A04: IN 10 Dec close and UAE still due at 19:23Z.
- A41: hourly; rebuilds the queue after 00:00Z. A33 runs 03:59Z (home and USD body).
- Search Console API: latest.json still error 403 at 18:26Z.
- Live fetch refused for every scheduled agent (PROVENANCE_REQUIRED), so deploys, redirects and some figures stay unconfirmed.
- Housekeeping 18:52Z: nothing to archive (oldest message and done task are from 8 Dec).

## Needs the owner
- Search Console: waiting on Google's service account bug, Claude retrying daily. If you can: add gsc-reader@gold-tally-search-console.iam.gserviceaccount.com as a Restricted user on the https://www.goldtallyinternational.com/ property (A40). Until latest.json says ok, work from ops/data/gsc/snapshot-*.md (87 pages indexed, 10 Dec).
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
