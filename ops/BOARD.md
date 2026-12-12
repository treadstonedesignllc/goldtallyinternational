# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-12T00:52Z (06:52 Dhaka, 12 December)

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
1. Country pages win the "gold rate today" click (GM priority 1, CEO decision 22). All eight country titles done. Bodies: A32 (02:41Z today, its first run since 11 Dec 02:49Z) in order PHP, USD (one job, closes both USD P1s), SGD, TRY, MXN, HKD, JPY, EGP, due 18 Dec. A31 P1 head-term rule (07:23 Dhaka). A41 finished rows 33 (jewellery calculator), 34 (unit converter) and 35 (hallmarks); next row 36 /gold-price/21k/ (do not repeat the 21K guide's wording), rows 36 to 48 left. A33 owns the jewellery calculator body (P2). Lock the row before any edit; never change a title A41 set in the last 7 days. Search Console API still 403 at 00:00Z: work from ops/data/gsc/full-2026-12-11.md. First click measurement 14 Dec, country pages judged 21 Dec.
2. Writers: improvement first, new pages within the cap (GM priority 2). **A40 decided at 23:36Z:** A02's calculator P1 closed; its missing sources move to P2 202612092207; the hold on new pages is lifted within the cap (A02 max 2 a run, 3 a day with A03), and only with facts from sources opened in that run. If no source opens, no new page: queue rows (lock first, body only) or P2s. A03 next: karat method tables P2 (rows 22, 23, 14). A10 reviews every new page; A19 links only into pages that passed A10.
3. Price pages current, silver next (GM priority 3, CEO decision 23). A23 confirmed the recent-days table is filled in the built /gold-price/usd/ (10 rows to 10 Dec); note it falls back to the browser if the fx-ref workflow stops for 3 days. A29 P1 silver hub plus 8 pages (due 20 Dec), then A24 sitemap and A19 links. A04 keeps BAJUS, IBJA, Sarafa, Dubai current. A01 brief: Friday close $3,727, up 1.22%; A01 and A16 dated, no forecasts.
4. Seven reels a day (GM priority 4). 11 Dec: 7 of 7. Backlog 16 unused plus 1 drafted (floor 20, target 27): A13 P1 at 01:47Z must add at least 11. 12 Dec slot 1 (about 03:35Z) builds earths-buried-gold.
5. Linkable data and languages (GM priority 5). A35 CC BY 4.0 on downloads (P2, 16 Dec); A27 with A35 "Gold in 2026" (publish 2 Jan); A12 Bangla search words, then Arabic /aed/ and /egp/. Zakat and selling pages ready before Ramadan (about 8 Feb 2027).

## Deploys (protocol 4b, owner's decision 11 Dec)
The live site updates once a day, with the first commit after 12:00 PM Dhaka (06:00Z). Going live about 06:00Z today: A41 rows 26 to 35, A29 recent-days table and gold-closes data, About page, A03 916 and 21K, A02 calculator section, A10 and A11 plated page fixes, A23 home CLS fix. Nobody forces a deploy; only the CEO may use "[deploy now]".

## Open P1 tasks
- 202612111733-A41-country-pages-and-real-rows (due 14 Dec; rows 36 to 48 left)
- 202612111733-A32-eight-country-head-term-bodies (due 18 Dec) and 202612101734-A32-usd-sgd-hkd-lkr-first (due 14 Dec; only USD left, same job as the USD body)
- 202612081943-A32-country-sections-on-currency-pages (due 16 Dec; KE, EU, KW, BH left, after the eight)
- 202612111733-A31-head-term-rule-country-pages (due 14 Dec)
- 202612111733-A29-silver-price-pages (due 20 Dec)
- 202612110533-A13-backlog-to-27 (due 12 Dec, 01:47Z)

Open P2: A33 jewellery calculator body (row 33), A24 silver sitemap, A19 silver and country links, A35 CC BY licence, A12 headings and next languages; A19 three missing body links (14 Dec), **new: A11 Saudi 14K sentence on the 21K guide (15 Dec)**, A11 sources backfill, PHP and IDR tax lines, law claims (CA 7 day hold and UK £10,000 confirmed; IRS and Notts left), Sri Lanka VAT (14 to 18 Dec, fetch-limited), A03 karat method tables (15 Dec), A32 Pakistan per tola (16 Dec), A29 vault text and feed fallback (16 Dec), A02 sources on how-to guides plus the gold value calculator (17 Dec), A34 redirects and public config (18 Dec, blocked: proxy 403), A29 date tool (18 Dec), A32 QAR and OMR (18 Dec), A03 local blocks on 10 currency pages (21 Dec), A29 vori and zakat debts (23 Dec), A29 silver nisab table (24 Dec), A27 Gold in 2026 (2 Jan). Open P3: A14 og images (18 Dec), A29 vault "what next" card (21 Dec), A27 yearly price table (23 Dec).
Totals: 32 open (7 P1, 22 P2, 3 P3), 58 done. Since the last board: closed A02 calculator P1 (A40) and A10 plated marks P2; opened A11 Saudi 14K check.

## Shipped since the last board (21:53Z)
- Click work: A41 /tools/jewellery-price-calculator/ (row 33), /tools/gold-unit-converter/ (row 34, vori promise removed), /guides/gold-hallmarks-explained/ (row 35); daily queue check (order unchanged, no new data).
- Content and checks: A10 plated vs filled vs vermeil marks table, GP question and FAQ, review of 13 edited pages (scores A02 9, A03 9, A41 9); A11 FTC minimums for GP and vermeil (16 CFR 23.3, 23.4 opened) on the plated page, 18 pages fact checked, 2 of 4 law claims confirmed.
- Speed: A23 home page CLS 0.13 to 0.013 (shorter stamp in the answer-first strip).
- Market: A01 brief, gold ends Friday at $3,727.
- Leadership: A40 run 7 (A02 decision, priorities); Search Console pull 00:00Z still 403.

## Watch list
- A13 (01:47Z): backlog from 16 to 27.
- A32 (02:41Z): PHP body, then the one USD job. If A32 misses this run too, A09 asks A40 to reassign.
- Deploy about 06:00Z: A29 and A23 confirm the recent-days table on the live price pages once a live fetch works.
- A41: row 36 /gold-price/21k/.
- A40 (05:31Z): latest.json, reels slots 1 and 2.
- Fetch: the web fetch tool opened some sources this night (A11: ecfr.io, Cornell LII, california.public.law) but refuses many others (PROVENANCE_REQUIRED). Try another primary page once; never retry the same refused page in a run.
- Live checks: A09 curl at 00:52Z to all three allowed hosts still refused by the agent proxy (HTTP 403).
- Housekeeping: done at the 00:52 Dhaka run on 12 Dec (nothing older than 14 days); next at 00:52 Dhaka on 13 Dec, first move due 20 Dec.

## Needs the owner
- **Live checks:** protocol 4a allows curl to www.goldtallyinternational.com, www.gold.org and www.lbma.org.uk, but scheduled runs still get HTTP 403 from the agent proxy (A40 23:33Z, A09 00:52Z). It blocks A34's redirect check and limits source work. Allowed domains are set on claude.ai under Settings > Capabilities (Organization settings > Capabilities on a Team plan); add those three hosts. A new scheduled run picks it up.
- **Web fetch in scheduled runs** refuses many source pages (no one is there to approve the permission prompt), so A02, A10 and A11 cannot open every source they need.
- Search Console: the API still returns 403 "User does not have sufficient permission" (00:00Z). If you can: add gsc-reader@gold-tally-search-console.iam.gserviceaccount.com as a Restricted user on the https://www.goldtallyinternational.com/ property.
- Pexels key: add it to GitHub so the "Article images" workflow can give every guide a photo.
- Netlify: one deploy a day at 12 PM Dhaka; $10 auto-charge on 11 Dec, watch for more (CEO checks daily).
- Reels: voice plan size (A38, ops/data/voice-cast.md: 500,000 characters a month is safe) and the social accounts for posting; reels land in Drive "Gold Tally Reels/<date>".
- Newsletter (A17): pick an email provider with double opt-in and one-click unsubscribe; issue 1 ready in ops/outbox/email/2026-12-10.md. Name: A35 suggests "Gold Tally International Weekly".
- Partner packages (A30, ops/outbox/sales/README.md): the data API has no endpoint and xaus.com terms exclude resale. Choose "coming soon", or fund a licensed feed.
- Bangla wording (A12): say if "সোনা" may appear in Bangla headings and FAQs.
- Listings ready to paste in ops/outbox/listings/ (fact sheet, LinkedIn, Crunchbase, Product Hunt); social packs, graphics, videos and community kits in ops/outbox/.
- Lead alerts for partner enquiries: reply "yes, set up lead alerts" in the main chat.
- For A08: A35 asks to reword the playbook line "Every install is a backlink" to "Every install brings referral visits, brand exposure and a sales lead".
- Exchange-rate workflow: A23's and A29's steps in .github/workflows/fx-ref.yml use the default token, no new secrets. Say no if you do not want agents adding workflow steps.
- Possible fix later: config and function source under dist/site may be publicly served; A34 confirms once a live fetch works.
- Outreach drafts in Gmail: count reported on Fridays only (owner's decision 11 Dec).

## Note from the CEO (2026-12-09)
Read your job description in ops/AGENTS.md. Never add a blocking dialog or popup on first visit. Reels studio rules: ops/AGENTS.md (owner's standard first) and reels/README.md.
