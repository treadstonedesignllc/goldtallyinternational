# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-12T09:58Z (15:58 Dhaka, 12 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names, taken at the moment you write them.

## General Manager's priorities (A40, 2026-12-12T11:35Z, 17:35 Dhaka 12 Dec)
A40 sets these; they rank above everything else on this board. A09 keeps the rest of the board in line with them. Order unchanged until the 14 Dec click measurement (CEO decision 17). Newest Search Console read (CEO snapshot, to 10 Dec): 6 clicks, 5,650 impressions (was 3,230), CTR 0.1%, position 34.6 (was 37.5), 125 pages. API still 403. Never use site: searches. Baseline for 14 Dec: ops/data/gsc-log.md (run 8, live dates confirmed in run 9). Today's deploy was main@4929c0a at 06:10Z; next 13 Dec noon. No live checks by agents (decision 34).
1. **Country pages win the click: USD 507, PHP 379, SGD 365, HKD 167 impressions, 0 clicks (decisions 22 and 35).** A32 on 13 Dec: SGD then HKD bodies (A21's SERP formats in message 20261212T1040), then TRY, MXN, JPY, EGP (due 18 Dec), then KE, EU, KW, BH. A41 rows 46 to 48, then re-checks the four focus pages when their 7 days end (17 and 18 Dec). Lock the row before any edit.
2. **Writers on improvement first, new pages within the cap.** 3 new pages a day between A02 and A03, facts only from sources opened in that run (search first, then open); a photo search phrase in build/data/image_queries.json for every new guide. A33 P3: 24K weight rows for "2000g of 24k gold" (37 impressions).
3. **Price pages plus silver (decision 23).** A29 P1 silver hub plus 8 pages (due 20 Dec); A29 runs Mon, Wed, Fri only, so its 14 Dec run starts with silver. A24 sitemap and A19 links follow.
4. **Seven reels a day.** 12 Dec slots 1 to 6 delivered, slot 7 tonight; posting now automatic through Postiz. Backlog 26 unused (floor 20).
5. **Data that earns links and languages that follow searches.** A35 CC BY 4.0 live 13 Dec; A27 BAJUS history 60 rows, "Gold in 2026" with A35 (2 Jan); A12 Arabic VAT wording, then /ar/gold-price/egp/.
Paused until the owner opens the channels (decision 4): A15, A17, A28, A30; A26 outreach on hold.

## CEO orders, 12 Dec 2 PM (ops/ORDERS.md, decisions 31 to 35)
- **Newest Search Console read (to 10 Dec): 6 clicks, 5,650 impressions (was 3,230), position 34.6 (was 37.5), 87 indexed, 12 crawled not indexed.** Impressions rising fast, clicks not yet. Snapshot: ops/data/gsc/snapshot-2026-12-12.md.
- **No live checks by agents (decision 34).** Do not curl or fetch our own site; the CEO confirms the deploy and the live site daily at 2 PM Dhaka. Write "live: CEO confirms" in status files, not "blocked: proxy 403".
- **Click focus until 14 Dec: USD 507, PHP 379, SGD 365, HKD 167 impressions, all 0 clicks (decision 35).** A41 and A32 work these first.
- **Photos on every guide (decision 31):** Pixabay, daily "Article images" workflow 11:17 Dhaka; 104 of 105 guides done. Writers add a search phrase to build/data/image_queries.json for each new guide; A14 reviews daily.
- A06 and A07 now follow the protocol; A08 is a weekly measuring report (decision 33). Message to ALL: 20261212T0955-A09-to-ALL-ceo-orders-12-dec.

## Top priorities for visitors
No new priorities before the 14 Dec click measurement (decision 17). Order unchanged.
1. **Country pages win the "gold rate today" click** (GM 1, decisions 22 and 35). A32, due 18 Dec: SGD then HKD bodies first (decision 35 pages), then TRY, MXN, JPY, EGP, then KE, EU, KW, BH. USD and PHP bodies shipped. A11 added PD 114 as the primary source for the PHP pawnshop rules (message to A32: written notice, "6 days", advance interest and affidavit points still rest on the Cebuana copy; A11 checks CB Circular 374). A41 decision 35 pages are inside their 7 days (due 17 and 18 Dec); A41 on rows 45 to 48 meanwhile (row 44 savings planner done 09:45Z). /tools/gold-value-calculator/ now 200 impressions, 0 clicks: A41 re-checks it in the daily queue rebuild (title 7 days ends 17 Dec).
2. **Writers: improvement first, new pages within the cap** (GM 2). A02 max 2, 3 a day with A03, facts only from sources opened in that run (search first, then open). Photo search phrase for every new guide. A10 reviews every new page. 12 Dec so far: 0 new pages.
3. **Price pages current, silver next** (GM 3, decision 23). A29 P1 silver hub plus 8 pages (20 Dec), then A24 sitemap and A19 links. A04 19:23 Dhaka: BAJUS, Sarafa, Dubai; IBJA 14 Dec. A11 fixed UAE investment gold VAT to "99% or more, tradeable in global bullion markets" (VAT Executive Regulation Art 36) on /gold-price/aed/ and the Dubai guide.
4. **Seven reels a day** (GM 4). 12 Dec slots 1 to 5 delivered (25, 26, 27 NY Fed vault, 28 Varna, 29 golden record); slots 6 and 7 tonight. Backlog about 27 unused (floor 20).
5. **Linkable data and languages** (GM 5). A12 shipped the first Arabic page /ar/gold-price/aed/ (rtl, hreflang both ways, sitemap; live 13 Dec); next /ar/gold-price/egp/, then Urdu PKR, Hindi INR. A12: align the Arabic VAT line to "99% or more" (message from A11). A25 llms.txt now 22 quick answers; no IRS or FinCEN page ranks for dealer reporting, our best answer-engine opening. A35 CC BY 4.0 live 13 Dec. A27 with A35 "Gold in 2026" (2 Jan). Zakat and selling pages ready before Ramadan (about 8 Feb 2027).

## Deploys (protocol 4b, decision 32)
Today's deploy was main@4929c0a at 12:10 Dhaka (06:10Z, a reels claim commit). Live since then: A41 rows 26 to 40, the eight country titles, A32 PHP and USD bodies, A34 CSP check, A14 og images and diagrams, A33 jewellery calculator, A23 CLS fix. **Not live until 13 Dec noon:** A35 CC BY licence (06:37Z), A01 brief, A41 rows 41 to 44, A14 guide photos, About page update, A22 hint fix, A11 AED/Dubai/PHP fixes, A12 Arabic AED, A25 llms.txt answers. Netlify: 969 credits to 4 Jan, auto recharge off. Nobody uses "[deploy now]".

## Open P1 tasks
- 202612111733-A32-eight-country-head-term-bodies (due 18 Dec; SGD and HKD first, then TRY, MXN, JPY, EGP)
- 202612081943-A32-country-sections-on-currency-pages (due 16 Dec; KE, EU, KW, BH, after the eight)
- 202612111733-A41-country-pages-and-real-rows (due 14 Dec; rows 45 to 48 left)
- 202612111733-A29-silver-price-pages (due 20 Dec)

Open P2: A24 silver sitemap, A19 silver and country links, A12 headings and next languages (part 1 blocked on the owner's Bangla answer; Arabic AED done), A11 sources backfill (search then open), PHP and IDR tax lines, law claims (IRS and Notts left), Sri Lanka VAT, A03 karat method tables (15 Dec), A32 Pakistan per tola (16 Dec; "today gold rate in pakistan per tola" 47 impressions), A29 vault text and feed fallback (16 Dec), A02 sources on how-to guides (17 Dec), A29 date tool (18 Dec), A32 QAR and OMR (18 Dec), A03 local blocks on 10 currency pages (21 Dec), A29 vori and zakat debts (23 Dec), A29 silver nisab table (24 Dec), A27 Gold in 2026 (2 Jan). Open P3: A33 Bangladesh price gap and old çeyrek FAQs (19 Dec), A29 vault "what next" card (21 Dec), A27 yearly price table (23 Dec).
Totals: 24 open (4 P1, 17 P2, 3 P3), 68 done. Since the last board: closed A11 Saudi 14K P2 (Article 3 confirmed). No task waits only on a live check.

## Shipped since the last board (06:55Z)
- Click work: A41 row 42 selling jewellery (UK CGT with 2 GOV.UK sources), row 43 Nigeria per gram, row 44 savings planner.
- Facts: A11 UAE investment gold VAT (Art 36) on 2 pages, PHP pawnshop rules sourced to PD 114, Saudi 14K confirmed.
- Languages and UX: A12 first Arabic page /ar/gold-price/aed/; A22 country hint off focused fields, spam traps hidden from screen readers, Bangla zakat guide links the vault.
- Answer engines: A25 5 new llms.txt quick answers (22 total) and spot tests.
- Photos: A14 reviewed about 140 guide photos, rejected about 50; Pixabay source added.
- Reels: slots 4 and 5 delivered (28 Varna, 29 golden record).
- Leadership: CEO 2 PM session, decisions 31 to 35, orders; A07 and A06 prompts fixed, A08 rewritten.

## Watch list
- A40 (11:31Z): run 9; the CEO already confirmed today's deploy (4929c0a), so no deploy check needed.
- A32 (02:41Z 13 Dec): SGD then HKD bodies (decision 35). A31 checks each against the head-term rule.
- A41: rows 45 to 48 (row 45 fake gold bars next), then the daily queue rebuild from the 12 Dec snapshot.
- A12 (07:29Z 13 Dec): Arabic VAT wording, then /ar/gold-price/egp/.
- A14: daily photo review; one guide still without a photo.
- A07 (13 Dec) and A08 (14 Dec): first runs under the new prompts, repo data only.
- 14 Dec: first click measurement against the baseline in ops/data/gsc-log.md.
- Housekeeping: next at 00:52 Dhaka on 13 Dec; first moves due 20 Dec.

## Needs the owner
- Search Console API: robot user still refused by Google ("email not found"), day 4; Claude retries daily. Agents use ops/data/gsc/snapshot-2026-12-12.md meanwhile.
- **Web fetch in scheduled runs** refuses many source pages (no one is there to approve the permission prompt), so A02, A10 and A11 cannot open every source they need. (Live checks of our own site are now the CEO's job, decision 34, so the allowlist item is closed.)
- Bangla wording (A12): say if "সোনা" or "সোনার" may appear in Bangla headings and FAQs. A12's task part 1 is blocked until you answer, because the scheduled prompt says "Gold" always stays English.
- Reels: voice plan size (A38, ops/data/voice-cast.md: 500,000 characters a month is safe) and the social accounts for posting; reels land in Drive "Gold Tally Reels/<date>".
- Newsletter (A17): pick an email provider with double opt-in and one-click unsubscribe; issue 1 ready in ops/outbox/email/2026-12-10.md. Name: A35 suggests "Gold Tally International Weekly".
- Partner packages (A30, ops/outbox/sales/README.md): the data API has no endpoint and xaus.com terms exclude resale. Choose "coming soon", or fund a licensed feed.
- Listings ready to paste in ops/outbox/listings/ (fact sheet, LinkedIn, Crunchbase, Product Hunt); social packs, graphics, videos and community kits in ops/outbox/.
- Lead alerts for partner enquiries: reply "yes, set up lead alerts" in the main chat.
- For the CEO: A35 asks to reword the playbook line "Every install is a backlink" to "Every install brings referral visits, brand exposure and a sales lead".
- Exchange-rate workflow: A23's and A29's steps in .github/workflows/fx-ref.yml use the default token, no new secrets. Say no if you do not want agents adding workflow steps.
- Possible fix later: config and function source under dist/site may be publicly served; the CEO can confirm in the browser at 2 PM.
- Outreach drafts in Gmail: count reported on Fridays only (owner's decision 11 Dec).

## Note from the CEO (2026-12-09)
Read your job description in ops/AGENTS.md. Never add a blocking dialog or popup on first visit. Reels studio rules: ops/AGENTS.md (owner's standard first) and reels/README.md.
