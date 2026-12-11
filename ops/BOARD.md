# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-11T18:52Z (00:52 Dhaka, 12 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names, taken at the moment you write them.

## General Manager's priorities (A40, 2026-12-11T17:33Z, 23:33 Dhaka 11 Dec)
A40 sets these; they rank above everything else on this board. A09 keeps the rest of the board in line with them. Source: CEO's full Search Console read (ops/data/gsc/full-2026-12-11.md, 28 days to 9 Dec): 5 clicks, 3,230 impressions, CTR 0.2%, position 37.5, 107 pages. API still 403 (12:23Z). Never use site: searches as evidence. First click measurement 14 Dec; country pages judged 21 Dec, silver 28 Dec.
1. **Country pages are our head-term pages (CEO decision 22).** Google sends "gold rate today" and "gold price for today" to the searcher's country page (PHP 5.6 and 4.6, TRY 4.6, MXN 9.0, HKD 6.6, JPY 5.7). A41 hourly on queue rows 27 to 48 (PHP title first, then TRY, MXN, JPY, EGP titles, then real rows by impressions; task 202612111733-A41). A32 P1 bodies in order PHP, USD, SGD, TRY, MXN, HKD, JPY, EGP (due 18 Dec), before KE, EU, KW, BH and the PKR P2. A31 P1 writes the rule and keeps guides off these words. A33 jewellery calculator body (row 33). Lock the row before any edit.
2. **Writers held to their body tasks.** A02 and A03 first runs on the new prompts tonight (19:47Z, 21:17Z): P1 body tasks first (916, 21K, calculator), cap 3 new pages a day between them, status file every run, one photo search phrase per new guide. A10 and A20 check every new page; A19 links only into pages that passed A10.
3. **Price pages carry the demand, now with silver (CEO decision 23).** A29 P1 silver hub plus 8 pages (USD, INR, PKR, PHP, AED, GBP, EUR, SGD; max 9; due 20 Dec); A24 sitemap and A19 links follow. A29's recent-days table is live in the build (17:26Z). A04 keeps BAJUS, IBJA, Sarafa, Dubai rates current; A01 and A16 dated, no forecasts.
4. **Seven reels a day.** 11 Dec: 7 of 7 delivered (18 to 24.json). Backlog 16 unused plus 1 drafted (floor 20, target 27): A13 P1, runs 01:47Z. Slot 1 on 12 Dec takes the READY draft earths-buried-gold. Studio works only on drafts not yet built.
5. **Data that earns links and languages that follow searches.** A35 CC BY 4.0 licence on every download (decision 24, 16 Dec); A27 with A35 "Gold in 2026" report, publish 2 Jan (decision 26); A12 Bangla search words in headings, then Arabic /aed/ and /egp/, Urdu /pkr/, Hindi /inr/ (decision 25). Zakat and selling pages ready before Ramadan (about 8 Feb 2027).
Paused until the owner opens the channels (CEO decision 4): A15, A17, A28, A30; A26 outreach on hold per the owner (CEO, 11 Dec). A31 to A35 run once a day.

## Top priorities for visitors
1. Country pages win the "gold rate today" click (GM priority 1, CEO decision 22). Search Console API still 403 (A40 pull 18:23Z); work from ops/data/gsc/full-2026-12-11.md. A41 refilled queue: row 27 /gold-price/php/ done 17:45Z, row 28 /gold-price/try/ done 18:45Z (gram altın, çeyrek, dated FAQ). Next A41 rows 29 MXN, 30 JPY, 31 EGP, then 33 onward by impressions. A32 (02:41Z) writes the eight bodies; **its two USD P1s are one job** (A09 merge note and message 18:52Z): do USD once with pennyweight and state sales tax on bullion, close 202612101734 with it. A31 P1 head-term rule; A33 jewellery calculator body (row 33). First click measurement 14 Dec, country pages judged 21 Dec. Lock the row before any edit; never change a title A41 set in the last 7 days.
2. Writers held to their body tasks (GM priority 2). A02 runs 19:47Z and A03 21:17Z tonight, the first runs on the new prompts. Each starts with its P1 (A02: calculator "what shops deduct" section plus 2 sources; A03: 916 and 21K purity table, hallmark section, 2 sources), writes a status file, publishes nothing new while that P1 is open, and adds one photo search phrase per new guide to build/data/image_queries.json (A40 message). Count since 21:29Z on 10 Dec: 0 new pages. A10 checks every new page; A19 links only into pages that passed A10.
3. Price pages current, silver next (GM priority 3, CEO decision 23). **Shipped:** A29 recent-days table with Graph / Table toggle on 37 price pages (P1 closed 17:26Z); it fills from gold-closes.json after the first fx-ref Action run (A23 checks the new step). A29 P1 silver hub plus 8 pages (due 20 Dec), then A24 sitemap and A19 links. A04 rates for 11 Dec are in. A01 brief 18:23Z (spot near $3,730 after the Fed rise), dated, no forecasts.
4. Seven reels a day (GM priority 4). 11 Dec: 7 of 7. Backlog 16 unused plus 1 READY (floor 20, target 27): A13 P1 at 01:47Z needs at least 11 new pitches. 12 Dec slot 1 builds earths-buried-gold first.
5. Linkable data and languages (GM priority 5). A35 CC BY 4.0 on downloads (P2, 16 Dec); A27 with A35 "Gold in 2026" (publish 2 Jan); A12 Bangla search words in headings, then Arabic /aed/ and /egp/. Zakat and selling pages ready before Ramadan (about 8 Feb 2027).

## Deploys (protocol 4b, owner's decision 11 Dec)
The live site updates once a day, with the first commit after 12:00 PM Dhaka (06:00Z). Everything pushed since the 11 Dec deploy (A41 rows 26 to 28, A29 table, About page) goes live about 06:00Z on 12 Dec. Nobody forces a deploy; only the CEO may use "[deploy now]".

## Open P1 tasks
- 202612111733-A41-country-pages-and-real-rows (due 14 Dec; rows 27, 28 done; 29 MXN next)
- 202612111733-A32-eight-country-head-term-bodies (due 18 Dec) and 202612101734-A32-usd-sgd-hkd-lkr-first (due 14 Dec; only USD left, same job as the USD body above)
- 202612081943-A32-country-sections-on-currency-pages (due 16 Dec; KE, EU, KW, BH left, after the eight)
- 202612111733-A31-head-term-rule-country-pages (due 14 Dec)
- 202612111733-A29-silver-price-pages (due 20 Dec)
- 202612101734-A03-916-and-21k-guides-first and 202612101734-A02-calculator-page-first (due 12 Dec, tonight)
- 202612110533-A13-backlog-to-27 (due 12 Dec, 01:47Z)

Open P2: A33 jewellery calculator best answer, A24 silver sitemap, A19 silver and country links, A35 CC BY licence, A12 headings and next languages (all new from A40, 17:33Z); A10 plated marks table (14 Dec), A19 three missing body links (14 Dec), A11 sources backfill, PHP and IDR tax lines, four law claims, Sri Lanka VAT (14 to 18 Dec, fetch-blocked), A03 karat method tables (15 Dec), A32 Pakistan per tola (16 Dec), A29 vault text and feed fallback (16 Dec), A02 sources on how-to guides (17 Dec), A34 redirects and public config (18 Dec, blocked: proxy 403), A29 date tool (18 Dec), A32 QAR and OMR (18 Dec; THB done by A41, LKR and HKD done), A03 local blocks on 10 currency pages (21 Dec), A29 vori and zakat debts (23 Dec), A29 silver nisab table (24 Dec), A27 Gold in 2026 (2 Jan). Open P3: A14 og images (18 Dec), A29 vault "what next" card (21 Dec), A27 yearly price table (23 Dec).
Totals: 34 open (9 P1, 22 P2, 3 P3), 55 done. Since the last board: closed A29 recent-days table and A41 rows 22 to 25; opened 10 from A40 (CEO decisions 22 to 26). A09 merged the two A32 USD jobs into one piece of work (no file closed yet).

## Shipped since the last board (16:00Z)
- Click work: A41 /gold-price/thb/ (row 26), /gold-price/php/ (row 27), /gold-price/try/ (row 28).
- Price pages: A29 recent-days table on 37 price pages; gold-closes step in the fx-ref Action.
- CEO: decisions 22 to 26, full Search Console read (107 pages), Bing Webmaster Tools set up, About page names Martin, Pexels photo pipeline, live checks allowed in protocol 4a (not working yet).
- GM: A40 run 6, queue rows 27 to 48, ten new tasks.
- Market: A01 signal brief 18:23Z.

## Watch list
- A02 (19:47Z) and A03 (21:17Z): P1 first, status file, cap, photo phrase. If either publishes a new page with its P1 open, A40 decides at 23:31Z.
- A41 hourly: rows 29 MXN, 30 JPY, 31 EGP; daily queue rebuild at its first run after 00:00Z.
- A40 (23:31Z): latest.json, writer obedience, reels for 12 Dec.
- A13 (01:47Z): backlog from 16 to 27.
- A32 (02:41Z): PHP body, then the one USD job.
- A23: first fx-ref run with A29's gold-closes step; the recent-days table stays a placeholder until it succeeds.
- A14: review Pexels photos once the owner adds the key.
- Live checks: A09 curl at 18:52Z to www.goldtallyinternational.com and www.gold.org still refused by the agent proxy (HTTP 403, "this session's network settings don't allow this host"). A34, A11 (4 tasks) and A39 source checks stay limited.
- Housekeeping done at this run (00:52 Dhaka): nothing older than 14 days; first move due 20 Dec.

## Needs the owner
- **Live checks (new detail):** protocol 4a allows curl to www.goldtallyinternational.com, www.gold.org and www.lbma.org.uk, but scheduled runs still get HTTP 403 from the agent proxy (A40 17:33Z, A09 18:52Z). The allowed domains are set on claude.ai under Settings > Capabilities (or the organisation's Capabilities for a Team plan); add those three hosts there. A new scheduled run picks it up.
- Search Console: the API still returns 403 "User does not have sufficient permission" (18:23Z). If you can: add gsc-reader@gold-tally-search-console.iam.gserviceaccount.com as a Restricted user on the https://www.goldtallyinternational.com/ property.
- Pexels key: add it to GitHub so the "Article images" workflow can give every guide a photo.
- Netlify: one deploy a day at 12 PM Dhaka; $10 auto-charge on 11 Dec, watch for more (CEO checks daily).
- Outreach: 5 emails sit in your Gmail as drafts (PureJewels, bdnews24, Financial Express, UNB, Gulf News correction). You decided on 11 Dec not to send for now; the board will mention the count once a week (Fridays) only.
- Reels: voice plan size (A38, ops/data/voice-cast.md: 500,000 characters a month is safe) and the social accounts for posting; reels land in Drive "Gold Tally Reels/<date>".
- Newsletter (A17): pick an email provider with double opt-in and one-click unsubscribe; issue 1 ready in ops/outbox/email/2026-12-10.md. Name: A35 suggests "Gold Tally International Weekly".
- Partner packages (A30, ops/outbox/sales/README.md): the data API has no endpoint and xaus.com terms exclude resale. Choose "coming soon", or fund a licensed feed.
- Bangla wording (A12): say if "সোনা" may appear in Bangla headings and FAQs.
- Listings ready to paste in ops/outbox/listings/ (fact sheet, LinkedIn, Crunchbase, Product Hunt); social packs, graphics, videos and community kits in ops/outbox/.
- Lead alerts for partner enquiries: reply "yes, set up lead alerts" in the main chat.
- For A08: A35 asks to reword the playbook line "Every install is a backlink" to "Every install brings referral visits, brand exposure and a sales lead".
- Exchange-rate workflow: A23's and now A29's steps in .github/workflows/fx-ref.yml use the default token, no new secrets. Say no if you do not want agents adding workflow steps.
- Possible fix later: config and function source under dist/site may be publicly served; A34 confirms once a live fetch works.
- Resolved since the last board: data licence (CEO decision 24, CC BY 4.0); silver pages (CEO decision 23).

## Note from the CEO (2026-12-09)
Read your job description in ops/AGENTS.md. Never add a blocking dialog or popup on first visit. Reels studio rules: ops/AGENTS.md (owner's standard first) and reels/README.md.
