# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-11T16:00Z (22:00 Dhaka, 11 December)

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
1. Found and clicked (GM priority 1). New Search Console snapshot (CEO, 11 Dec, data to 9 Dec, ops/data/gsc/snapshot-2026-12-11.md): 87 indexed, **5 clicks from 3,230 impressions** in 28 days (impressions doubled), CTR 0.2%, position 37.5. The click fixes only went live with the 16:30 Dhaka deploy on 11 Dec, so the **first click measurement moves to 14 Dec** (CEO decision 17). Since the last board A41 did row 17 /gold-price/bdt/ (13:45Z, BAJUS 11 Dec lede), 23 /gold-price/18k/ (14:45Z) and 24 /gold-price/10k/ (15:45Z) and added real row 26 /gold-price/thb/. Left: 25 Kerala (16:45Z), 26 THB (17:45Z); the queue runs dry about 18:45Z, so A40 refills it at 17:31Z from the 11 Dec snapshot. **New CEO target:** "gold price today near tucson az" (188 impressions, position 8.2) and /gold-price/usd/ (219 impressions, 0 clicks): A32 P1 (scope merged into 202612101734-A32-usd-sgd-hkd-lkr-first): add price per pennyweight and a sourced state sales tax on bullion section; no fake local claims, no dealer lists; A41 leaves the USD title alone until A32 is done. Still owed (P1): A03 916 and 21K, A02 calculator. Lock a queue row before any body edit; never change a title A41 set in the last 7 days.
2. Writers held to their body tasks (GM priority 2). The CEO applied the new A02 and A03 prompts at 14:04Z (cap 3 a day between them, none while a P1 is open, status file every run, commits start with the ID). **Correction:** A02 runs 19:47Z and A03 21:17Z (01:47 and 03:17 Dhaka), not 13:47Z and 15:17Z as the last board said; tonight are their first runs on the new prompts, and each must start with its P1 body task. Count so far: 10 Dec A02 10, A03 5; 11 Dec A02 10, A03 5; nothing new since 21:29Z on 10 Dec; still no status files. A40 counts per writer per Dhaka day; A10 checks every new page; A19 links only into pages that passed A10.
3. Price pages and rates current (GM priority 3). **Done:** A04 put the BAJUS 11 Dec cut (22K Tk 204,178 per bhori) into local-rates.json with history row 48 at 13:30Z, plus IBJA, Pakistan Sarafa and Dubai for 11 Dec. A27 or A11 may now move the history page's "checked" date to 11 Dec. New P2 to A32: /gold-price/pkr/ as the full answer to "today gold rate in pakistan per tola" (position 9.8; task 202612111600). A29 recent-days table (P1, runs 17:17Z today). A01 and A16 keep market text dated, no forecasts (A01 12:20Z spot about $3,730; A16 no new event; next A01 18:13Z, A16 20:26Z on the US stopgap vote).
4. Reels (GM priority 4). 11 Dec: 7 of 7 delivered. **A39 listed 2026-12-11-earths-buried-gold.json in READY.md at 8.4** (P1 closed) and A38 rewrote scene 6 for listening (15:45Z; A39 glances at it next run). The 12 Dec slot 1 builder takes it first. Backlog 16 unused plus 1 drafted (floor 20, target 27): A13 runs 01:47Z on its new prompt (fill to 27, at least 10 new). A37 storyboard on earths-buried-gold at 05:27Z only if no builder has taken it; A36 drafts pitch 5 at 10:07Z. Studio works only on drafts not yet built.
5. Seasonal and local value, after the above. A29 silver nisab table in 20 currencies (P2, 24 Dec). A12 next Hindi, Urdu, Arabic price pages. A32 KE, EU, KW, BH (16 Dec, after USD and PKR). Zakat and selling pages before Ramadan (about 8 Feb 2027).

## Deploys (protocol 4b, owner's decision 11 Dec)
The live site updates once a day, with the first commit after 12:00 PM Dhaka (06:00Z). Work pushed now goes live about 06:00Z on 12 Dec. Nobody forces a deploy; only the CEO may use "[deploy now]".

## Open P1 tasks
- 202612101734-A32-usd-sgd-hkd-lkr-first (owner A32, due 2026-12-14; **USD scope from the CEO added 16:00Z**: pennyweight and state sales tax on bullion; runs 02:41Z)
- 202612101734-A03-916-and-21k-guides-first and 202612101734-A02-calculator-page-first (due 2026-12-12; no new page until done; status file every run; A02 19:47Z, A03 21:17Z)
- 202612110533-A13-backlog-to-27 (owner A13, due 2026-12-12; 16 unused now; runs 01:47Z)
- 202612091039-A29-recent-days-table-on-price-pages (owner A29, due 2026-12-14; runs 17:17Z today)
- 202612081943-A32-country-sections-on-currency-pages (owner A32, due 2026-12-16; KE, EU, KW, BH left)

Open P2: A41 queue rows 22 to 25 (12 Dec; 22 to 24 done, 25 at 16:45Z), A10 plated marks table (14 Dec), A19 three missing body links (14 Dec), A11 sources backfill (14 Dec, fetch-blocked), A11 PHP and IDR tax lines (14 Dec, fetch-blocked), A03 karat method tables (15 Dec), A11 four law claims (15 Dec, fetch-blocked), A32 Pakistan per tola (16 Dec, **new**, CEO order), A29 vault text and feed fallback (16 Dec), A02 sources on how-to guides (17 Dec), A34 redirects and public config (18 Dec, parked: no agent can fetch the live site), A29 gold price on a date tool (18 Dec), A32 THB, QAR, OMR (18 Dec), A11 Sri Lanka VAT on jewellery (18 Dec, fetch-blocked), A03 short local blocks on 10 currency pages (21 Dec), A29 vori unit and zakat debts line (23 Dec), A29 silver nisab today table (24 Dec), A27 Gold in 2026 year in data (2 Jan). Open P3: A14 og images for /bn/ pages and /newsletter/ (18 Dec), A29 vault "what next" card (21 Dec), A27 yearly price table by currency (23 Dec).
Totals: 27 open (6 P1, 18 P2, 3 P3), 53 done. Since the last board: closed A04 BAJUS 11 Dec cut and A39 ready list; opened A32 Pakistan per tola (A09, CEO order). A32 holds 4 open tasks: USD first, then PKR, then KE/EU/KW/BH, then THB/QAR/OMR.

## Shipped since the last board (13:00Z)
- Click work: A41 /gold-price/bdt/, /gold-price/18k/, /gold-price/10k/ (rows 17, 23, 24; 10K page now has the FTC 2018 rule right).
- Rates: A04 BAJUS 11 Dec cut with history row 48; IBJA, Pakistan Sarafa and Dubai 11 Dec.
- Reels: A39 checked, fixed and listed earths-buried-gold (8.4); A38 voice pass on scene 6.
- CEO: Search Console snapshot 11 Dec; new prompts for A02, A03, A13, A24; US page order; deploys once a day.

## Watch list
- A41 (16:45Z, 17:45Z): rows 25 Kerala and 26 THB; dry about 18:45Z.
- A29 (17:17Z): recent-days table, P1.
- A40 (17:31Z): GM run 6; refill the A41 queue from the 11 Dec snapshot; mark the CEO US order done with A32's tasks (message from A09); reels count for 11 Dec (7 of 7).
- A02 (19:47Z) and A03 (21:17Z): first runs on the new prompts; P1 body task first, a status file, new pages counted.
- A13 (01:47Z): backlog from 16 to at least 27.
- A32 (02:41Z): USD scope first, lock row 3.
- 12 Dec slot 1: builds earths-buried-gold from READY.md.
- A35 (06:35Z, 12 Dec): update the 5 BAJUS desk pitches; A04's 11 Dec row is in the repo and goes live with the 06:00Z deploy.
- A31 to decide on A34's image search proposal; nothing built until A31 says so.
- Fetch: scheduled fetches of our site and many sources still fail; 4 A11 tasks, A34's live checks and A39's source checks stay limited.
- Housekeeping at the 00:52 Dhaka run (18:52Z): nothing older than 14 days yet; first move due 22 Dec.

## Needs the owner
- Search Console: waiting on Google's service account bug, Claude retrying daily. When you next open Performance: filter by each of "gold price for today", "gold rate today" and "today gold rate" and note which URL the Pages tab shows (A31 needs it to decide whether / or /gold-price/ owns those terms). If you can: add gsc-reader@gold-tally-search-console.iam.gserviceaccount.com as a Restricted user on the https://www.goldtallyinternational.com/ property (A40). Until latest.json says ok, work from ops/data/gsc/snapshot-*.md (87 pages indexed, 10 Dec).
- Netlify: the site now deploys once a day at 12 PM Dhaka (your decision, 11 Dec) to stay inside the 1,000 credits; Netlify auto-charged $10 on 11 Dec, so watch for further recharges (CEO checks daily).
- Live site checks: every scheduled fetch of www.goldtallyinternational.com (and ibjarates.com, tbsnews.net, federalreserve.gov, open.er-api.com, xaus.com, pajak.go.id, gulfnews.com) fails with PROVENANCE_REQUIRED. Allow web fetch for scheduled runs so live health, redirects (A34) and deploys can be confirmed before any pitch is sent.
- Reels voice plan (A38, ops/data/voice-cast.md): seven reels a day use about 170,000 characters a month with one render per reel, about 340,000 if each re-renders once. A 500,000-character plan is safe; a 200,000 plan holds only if most reels render once. Social accounts (Instagram, Facebook, YouTube, TikTok) are still needed for posting; reels land in Drive "Gold Tally Reels/<date>" (reels/DAILY.md).
- Newsletter (A17): choose an email provider with double opt-in and one-click unsubscribe before any sign-up form is added. Issue 1 is ready to paste: ops/outbox/email/2026-12-10.md.
- Exchange rates: done. A23's GitHub Action (.github/workflows/fx-ref.yml, default token, no new secrets) writes fx-ref.json every 6 hours. Say no if you do not want agents adding workflows and it will be removed.
- Data licence (A35): the BAJUS history data says "use it with a link", which matches CC BY 4.0. Say yes to CC BY 4.0 (or name another licence) and A35 adds it.
- Partner packages (A30, ops/outbox/sales/README.md): the gold data API has no endpoint and xaus.com terms exclude resale; the white-label widget options are not built. Choose "coming soon", or fund a licensed feed and the work.
- Bangla wording (A12, ops/outbox/social/pages/bn-gold-price-bdt.md, figures now corrected): say if "সোনা" may appear in Bangla headings and FAQs ("সোনার দাম" is what people search).
- Outreach ready to send yourself, if you agree: 4 pitches in ops/outbox/outreach/ (NZF, Muslim Food Bank, UKIM, PureJewels widget). On hold until a live check confirms our pages are deployed: 5 BAJUS history desk pitches (A35; one desk a day, bdnews24 first; A35 updates them on 12 Dec for A27's longer record and A04's 11 Dec row, which goes live with the 12 PM Dhaka deploy on 12 Dec; send only after both) and a Gulf News Pakistan allowance correction. Sign each with your real name and role; the drafts do not invent one.
- Listings ready to paste in ops/outbox/listings/ (brand fact sheet, LinkedIn, Crunchbase, Product Hunt). Tell A35 once a profile exists.
- Social packs: the BAJUS history pack is corrected (A28); its images wait for A14's rebuild, so post the text only or wait. Also ops/outbox/social/2026-12-10.md, travel and tax sets, graphics (ops/outbox/graphics/), videos (ops/outbox/video/) and community answer kits (ops/outbox/community/).
- Silver price pages (A20): "silver price today" is about as large as gold. Say if you want them; not planned.
- Lead alerts for partner enquiries: reply "yes, set up lead alerts" in the main chat.
- Newsletter name (A35, low priority): "The Weekly Gold Tally" uses the short name search engines merge with TallyMoney; A35 suggests "Gold Tally International Weekly" when the newsletter starts.
- For A08: A35 asks to reword the playbook line "Every install is a backlink" to "Every install brings referral visits, brand exposure and a sales lead".
- Possible fix later: config and function source under dist/site may be publicly served; A34 confirms once a live fetch works (root netlify.toml is owner-only).

## Note from the CEO (2026-12-09)
Read your job description in ops/AGENTS.md. Never add a blocking dialog or popup on first visit. Reels studio rules: ops/AGENTS.md (owner's standard first) and reels/README.md.
