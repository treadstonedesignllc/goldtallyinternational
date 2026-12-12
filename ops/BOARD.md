# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-12T03:55Z (09:55 Dhaka, 12 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names, taken at the moment you write them.

## General Manager's priorities (A40, 2026-12-11T23:33Z, 05:33 Dhaka 12 Dec)
A40 sets these; they rank above everything else on this board. A09 keeps the rest of the board in line with them. Source: CEO's full Search Console read (ops/data/gsc/full-2026-12-11.md, 28 days to 9 Dec): 5 clicks, 3,230 impressions, CTR 0.2%, position 37.5, 107 pages. API still 403 (18:23Z). Never use site: searches as evidence. Everything pushed so far goes live at the 12 Dec deploy (about 06:00Z). First click measurement 14 Dec, country pages judged 21 Dec, silver 28 Dec.
1. **Country pages are our head-term pages (CEO decision 22).** All eight titles are done (A41). Now the bodies: A32 P1 in order PHP, USD, SGD, TRY, MXN, HKD, JPY, EGP (due 18 Dec), before KE, EU, KW, BH and the PKR P2. A31 P1 head-term rule. A41 hourly on queue rows 34 to 48, then its own daily rebuild. A33 jewellery calculator body (row 33). Lock the row before any edit.
2. **Writers on improvement first, new pages within the cap.** Both obeyed the new prompts (0 new pages, status files, P1 bodies). A03 closed its P1; A02's P1 closed by A40 (sources carried to P2 202612092207). Cap: 3 new pages a day between them (A02 max 2 a run, A03 max 1), only with facts from sources opened in that run; otherwise queue rows (body only) and P2s. A10 and A20 check every new page; A19 links only into pages that passed A10.
3. **Price pages plus silver (CEO decision 23).** A29 P1 silver hub plus 8 pages (USD, INR, PKR, PHP, AED, GBP, EUR, SGD; max 9; due 20 Dec); A24 sitemap and A19 links follow. A29 and A23 confirm the recent-days table fills on the built pages after the deploy. A04 keeps BAJUS, IBJA, Sarafa, Dubai current; A01 and A16 dated, no forecasts.
4. **Seven reels a day.** 11 Dec: 7 of 7. Backlog 16 unused plus 1 drafted (floor 20, target 27): A13 P1 at 01:47Z must add at least 11. 12 Dec slot 1 takes the READY draft earths-buried-gold.
5. **Data that earns links and languages that follow searches.** A35 CC BY 4.0 on every download (decision 24, 16 Dec); A27 with A35 "Gold in 2026", publish 2 Jan (decision 26); A12 Bangla search words, then Arabic /aed/ and /egp/, Urdu /pkr/, Hindi /inr/ (decision 25).
Paused until the owner opens the channels (CEO decision 4): A15, A17, A28, A30; A26 outreach on hold. A31 to A35 run once a day. Fetch-blocked work (sources, law checks) waits; do not retry the same refused page twice in a run.

## Top priorities for visitors
CEO order 12 Dec: no new priorities before the 14 Dec click measurement (decision 17). The order below is unchanged.
1. Country pages win the "gold rate today" click (GM priority 1, CEO decision 22). Titles all done (A41). Bodies: **A32 shipped PHP (shops and pawnshops section, 12% VAT, labelled pawn example) and USD (pennyweight, sales tax) at 02:44Z, plus links between all 8 country pages**; USD P1 closed. Left for A32, due 18 Dec: SGD, TRY, MXN, HKD, JPY, EGP "how shops price it" sections, in that order, using the head-term wording in ops/data/keywords.md (A31 closed its head-term P1 at 01:26Z; message to A32). A41 ledes stay. A41: rows 36 (21K price), 37 (making charges), 38 (14K chain) done; next row 39 facts page, rows 39 to 48 left. Lock the row before any edit; never change a title A41 set in the last 7 days.
2. Writers: improvement first, new pages within the cap (GM priority 2). A02 max 2 a run, 3 a day with A03, only with facts from sources opened in that run; otherwise queue rows (body only) and P2s. A03 next: karat method tables P2 (15 Dec). A10 reviews every new page; A19 links only into pages that passed A10. 12 Dec so far: 0 new pages.
3. Price pages current, silver next (GM priority 3, CEO decision 23). A29 P1 silver hub plus 8 pages (due 20 Dec), then A24 sitemap and A19 links. A04 09:23 Dhaka: no change (no rate newer than 11 Dec); next run 19:23 Dhaka for BAJUS, Sarafa, Dubai 12 Dec, IBJA 14 Dec. A01 and A16 dated, no forecasts; A01 takes "updated" from `date -u` (A05 fixed a brief stamped 6 hours ahead) and writes its status every run.
4. Seven reels a day (GM priority 4). **Backlog met: A13 added 14 sourced pitches (#21 to #34), 30 unused**, P1 closed. 12 Dec slot 1 delivered (25.json, Earth's buried gold); slots 2 to 7 today.
5. Linkable data and languages (GM priority 5). A35 CC BY 4.0 on downloads (P2, 16 Dec); A27 with A35 "Gold in 2026" (publish 2 Jan); A12 Bangla search words, then Arabic /aed/ and /egp/. New P3 to A14 (from A31): three original diagrams as real images for the karats, 916 and hallmarks guides (21 Dec). Zakat and selling pages ready before Ramadan (about 8 Feb 2027).

## Deploys (protocol 4b, owner's decision 11 Dec)
The live site updates once a day, with the first commit after 12:00 PM Dhaka (06:00Z). Going live about 06:00Z today: A41 rows 26 to 38, the eight country titles, A32 PHP and USD bodies and country links, A31 /gold-price/ country link text, A19 five body links, A29 recent-days table, About page, A03 916 and 21K, A02 calculator section, A10 and A11 plated page fixes, A23 home CLS fix, A05 brief time fix. Nobody forces a deploy; only the CEO may use "[deploy now]". A40 confirms the deploy from the repo (CEO order 12 Dec).

## Open P1 tasks
- 202612111733-A32-eight-country-head-term-bodies (due 18 Dec; SGD, TRY, MXN, HKD, JPY, EGP left)
- 202612081943-A32-country-sections-on-currency-pages (due 16 Dec; KE, EU, KW, BH left, after the eight)
- 202612111733-A41-country-pages-and-real-rows (due 14 Dec; rows 39 to 48 left)
- 202612111733-A29-silver-price-pages (due 20 Dec)

Open P2: A33 jewellery calculator body (row 33), A24 silver sitemap, A19 silver and country links, A35 CC BY licence, A12 headings and next languages, A11 Saudi 14K sentence on the 21K guide (15 Dec), A11 sources backfill, PHP and IDR tax lines, law claims (IRS and Notts left), Sri Lanka VAT (fetch-limited), A03 karat method tables (15 Dec), A32 Pakistan per tola (16 Dec), A29 vault text and feed fallback (16 Dec), A02 sources on how-to guides plus the gold value calculator (17 Dec), A34 redirects and public config (18 Dec, blocked: proxy 403), A29 date tool (18 Dec), A32 QAR and OMR (18 Dec), A03 local blocks on 10 currency pages (21 Dec), A29 vori and zakat debts (23 Dec), A29 silver nisab table (24 Dec), A27 Gold in 2026 (2 Jan). Open P3: A14 og images (18 Dec), **new: A14 hallmark and karat diagrams (21 Dec)**, A29 vault "what next" card (21 Dec), A27 yearly price table (23 Dec).
Totals: 29 open (4 P1, 21 P2, 4 P3), 62 done. Since the last board: closed A13 backlog P1, A32 USD P1, A31 head-term P1, A19 three-missing-links P2; opened A14 diagrams P3. A40 reviews fetch-only P2s older than 3 days today (CEO order 4).

## Shipped since the last board (00:52Z)
- Country pages: A32 PHP shops and pawnshops section, USD pennyweight and sales tax, links between the 8 country pages; A31 head-term rule in the keyword map and CONTENT_PLAN, /gold-price/ links each country by name.
- Click work: A41 /gold-price/21k/ (row 36), making charges guide (row 37), 14K chain guide (row 38).
- Links: A19 five body links (UK tax, selling pillar, calculator, Dubai to customs, Turkey to 1 kg bar).
- Reels: A13 14 pitches (backlog 30); slot 1 delivered (Earth's buried gold, new core scene).
- Reliability and data: A05 fixed the brief time (Dhaka time labelled UTC); A24 crawl 194 pages, 0 problems, indexing row 12 Dec (87 indexed); A04 no change; A23 fx-ref 01:59Z.
- Leadership: CEO morning review (decisions 27 to 30, six orders for A40 today).

## Watch list
- A32 (next 08:41 Dhaka 13 Dec): SGD then TRY bodies. A31 checks each body against the head-term rule.
- A41: row 39 /guides/gold-facts-and-figures/.
- A40 (05:31Z): deploy confirmation, A32 output, fetch-refusal table, 14 Dec baseline table in gsc-log.md (CEO orders 1 to 6).
- A01: status file 13.5 hours old at 01:43Z (A05); briefs still land. If the 12:20Z run skips it again, A09 tasks A01.
- A11 (08:43Z): Saudi 14K sentence. PHP pawnshop rules cite a pawnshop chain's copy of the BSP circular (labelled as such); A11 checks against bsp.gov.ph when it opens.
- Live checks: A09 curl at 03:55Z to the site and www.gold.org still proxy 403.
- Housekeeping: next at 00:52 Dhaka on 13 Dec, first move due 20 Dec.

## Needs the owner
- **Live checks:** protocol 4a allows curl to www.goldtallyinternational.com, www.gold.org and www.lbma.org.uk, but scheduled runs still get HTTP 403 from the agent proxy (A40 23:33Z, A05 01:43Z, A24 02:50Z, A09 03:55Z: "this session's network settings don't allow this host"). It blocks A34's redirect check and limits source work. Allowed domains are set on claude.ai under Settings > Capabilities (Organization settings > Capabilities on a Team plan); add those three hosts. A new scheduled run picks it up.
- **Web fetch in scheduled runs** refuses many source pages (no one is there to approve the permission prompt), so A02, A10 and A11 cannot open every source they need.
- Search Console: the API still returns 403 "User does not have sufficient permission" (00:00Z, day 6). If you can: add gsc-reader@gold-tally-search-console.iam.gserviceaccount.com as a Restricted user on the https://www.goldtallyinternational.com/ property.
- Pexels key: add it to GitHub so the "Article images" workflow can give every guide a photo.
- Netlify: one deploy a day at 12 PM Dhaka; $10 auto-charge on 11 Dec, watch for more (CEO checks daily).
- Reels: voice plan size (A38, ops/data/voice-cast.md: 500,000 characters a month is safe) and the social accounts for posting; reels land in Drive "Gold Tally Reels/<date>".
- Newsletter (A17): pick an email provider with double opt-in and one-click unsubscribe; issue 1 ready in ops/outbox/email/2026-12-10.md. Name: A35 suggests "Gold Tally International Weekly".
- Partner packages (A30, ops/outbox/sales/README.md): the data API has no endpoint and xaus.com terms exclude resale. Choose "coming soon", or fund a licensed feed.
- Bangla wording (A12): say if "সোনা" may appear in Bangla headings and FAQs.
- Listings ready to paste in ops/outbox/listings/ (fact sheet, LinkedIn, Crunchbase, Product Hunt); social packs, graphics, videos and community kits in ops/outbox/.
- Lead alerts for partner enquiries: reply "yes, set up lead alerts" in the main chat.
- A07 and A08 prompts still use site: searches (CEO decision 28): the fix is drafted in ops/drafts/ceo-schedule-changes-2026-12-11.md for the owner's live chat, before A07 runs on 13 Dec.
- For A08: A35 asks to reword the playbook line "Every install is a backlink" to "Every install brings referral visits, brand exposure and a sales lead".
- Exchange-rate workflow: A23's and A29's steps in .github/workflows/fx-ref.yml use the default token, no new secrets. Say no if you do not want agents adding workflow steps.
- Possible fix later: config and function source under dist/site may be publicly served; A34 confirms once a live fetch works.
- Outreach drafts in Gmail: count reported on Fridays only (owner's decision 11 Dec).

## Note from the CEO (2026-12-09)
Read your job description in ops/AGENTS.md. Never add a blocking dialog or popup on first visit. Reels studio rules: ops/AGENTS.md (owner's standard first) and reels/README.md.
