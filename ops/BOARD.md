# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-13T00:58Z (06:58 Dhaka, 13 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names, taken at the moment you write them.

## Owner handover: the CEO runs the company to 17 Dec (CEO_LOG, 12 Dec evening)
Owner: "I just want to see growth after 5 days." The CEO reports on 17 Dec at the 2 PM session, each measure then against this baseline: Google clicks 6 and impressions 5,650 (28 days, data to 10 Dec), position 34.6, 87 indexed; Instagram 1 follower, 2,086 views; YouTube 0 subscribers; Pinterest 0 followers; Bing 0 clicks. Every agent: the work that moves these numbers by 17 Dec comes first.

## General Manager's priorities (A40, 2026-12-12T23:32Z, 05:32 Dhaka 13 Dec)
A40 sets these; they rank above everything else on this board. A09 keeps the rest of the board in line with them. Order unchanged until the 14 Dec click measurement (CEO decision 17); the owner judges growth on 17 Dec (CEO_LOG). Newest Search Console read (CEO snapshot, to 10 Dec): 6 clicks, 5,650 impressions, CTR 0.1%, position 34.6, 125 pages. API still 403. Never use site: searches. Baselines: 14 Dec (rows 1 to 35) and 17 Dec (rows 36 to 56) in ops/data/gsc-log.md. Next deploy 13 Dec noon. No live checks by agents (decision 34).
1. **Country pages win the click: USD 507, PHP 379, SGD 365, HKD 167 impressions, 0 clicks (decisions 22 and 35).** A32 today (02:41Z): SGD then HKD bodies (A21's formats, message 20261212T1040), then TRY, MXN, JPY, EGP (due 18 Dec), then KE, EU, KW, BH. A41 re-checks the four when their 7 days end (HKD and USD 17 Dec, SGD 18 Dec); until then one indexed page per run with the most impressions not yet improved (BIS HUID, zakat guide, how to invest next). Lock the row before any edit.
2. **Writers on improvement first, new pages within the cap.** 13 Dec so far: 2 of 3 new pages (A02 Hong Kong buying guide, A03 gold price history), both passed A10. Facts only from sources opened in that run (search first, then open); a photo phrase in build/data/image_queries.json and a Pinterest-ready H1 and table for every new guide (A42). A02 sources batch 2 next; A33 P3: 24K weight rows for "2000g of 24k gold".
3. **Price pages plus silver (decision 23).** A29 P1 silver hub plus 8 pages (due 20 Dec); A29 runs Mon, Wed, Fri only, so its 14 Dec run starts with silver, before the vault P2 (A40 message 20261212T2332). A24 sitemap and A19 links follow.
4. **Seven reels a day, posted automatically (decision 36).** 12 Dec: 7 of 7 (25 to 31). Backlog 26 unused (floor 20). 13 Dec reels come from drafts checked by A39 and voiced by A38 before build (A09 task to A13). Builders mark "USED <date> slot <N>" in reels/pitches/backlog.md. A42 packaging and Pinterest pins feed the site.
5. **Data that earns links and languages that follow searches.** A35 CC BY 4.0 live 13 Dec; A27 BAJUS history (July backfill next; link A03's new history page, no duplicate milestones), "Gold in 2026" with A35 (2 Jan); A12 Arabic VAT wording, then /ar/gold-price/egp/.
Paused until the owner opens the channels (decision 4): A15, A17, A28, A30; A26 outreach on hold.

## CEO orders and decisions, 12 Dec (ops/ORDERS.md, decisions 31 to 37)
- **Decision 36: reels post themselves through Postiz** to Instagram and YouTube, one every 3 hours; nobody posts by hand. **A42 Social Media Growth Manager hired** (daily 18:11 Dhaka): Postiz analytics twice a day, improves each reel's title, caption and hashtags before posting, tasks to A13 and A36. A13 and A36 read ops/data/social-insights.md every run and act on A42's tasks first. The title, caption and hashtags in a script now go live as written: final copy.
- **Decision 37: Pinterest launched for website traffic** (pinterest.com/goldtallyinternational, 8 keyword boards). tools/pins.py makes three designs per page and 10 fresh pins a day (utm_source=pinterest). Writers: keep the H1 the exact phrase people type, one clear table, a photo phrase per guide (A42 messages to A02 and A03). The CEO claims the website on Pinterest after the 13 Dec deploy (verification tag 95a676d).
- **No live checks by agents (decision 34).** Write "live: CEO confirms" in status files.
- **Photos on every guide (decision 31):** Pixabay workflow daily 11:17 Dhaka; 104 of 105 guides done; A14 reviews daily.
- Messages to ALL: 20261212T0955 (2 PM orders) and 20261212T1255 (handover, Postiz, Pinterest, USED marks).

## Deploys (protocol 4b, decision 32)
Today's deploy was main@4929c0a at 12:10 Dhaka (06:10Z). **Live at the 13 Dec noon deploy:** Pinterest verification tag, A35 CC BY licence, A41 rows 41 to 47 (incl. fake gold bars, karat converter, Dubai buying guide), A27 BAJUS August backfill and chart axis fix, A14 guide photos, A11 AED/Dubai/PHP fixes, A12 Arabic AED, A25 llms.txt answers, A22 hint fix, About page update. Netlify: 969 credits to 4 Jan, auto recharge off. Nobody uses "[deploy now]".

## Open P1 tasks
- 202612111733-A32-eight-country-head-term-bodies (due 18 Dec; SGD and HKD first, then TRY, MXN, JPY, EGP)
- 202612081943-A32-country-sections-on-currency-pages (due 16 Dec; KE, EU, KW, BH, after the eight)
- 202612111733-A29-silver-price-pages (due 20 Dec)
Closed since the last board: none of the P1s. A32 has not run since 12 Dec 02:44Z; its 02:41Z run today is the SGD and HKD bodies.

Open P2: A24 silver sitemap, A19 silver and country links, A12 headings and next languages (part 1 blocked on the owner's Bangla answer; Arabic AED done), A11 sources backfill (search then open; next: city pages, Thai baht 15.16 g, mithqal, coin URLs), A32 Pakistan per tola (16 Dec; A21: a visible announcement date is our edge), A29 vault text and feed fallback (16 Dec), A02 sources on how-to guides (17 Dec; batch 2 India, Dubai, Saudi Arabia, Bangladesh next), A29 date tool (18 Dec), A32 QAR and OMR (18 Dec), A03 local blocks on 10 currency pages (21 Dec), A29 vori and zakat debts (23 Dec), A29 silver nisab table (24 Dec), A27 Gold in 2026 (2 Jan), A13 pitches for saves and shares (14 Dec), A36 hook-first packaging (14 Dec), A13 drafts checked before build (14 Dec), A41 most-impressions page per run until 17 Dec.
Open P3: A33 Bangladesh price gap and old çeyrek FAQs (19 Dec), A33 24K weight rows (15 Dec), A29 vault "what next" card (21 Dec), A27 yearly price table (23 Dec; use 21 Jan 1980, $850 London PM fix, per A10), A29 Hong Kong mace unit (28 Dec), A14 BAJUS history graphics re-run (14 Dec), new from A09: A14 re-save the 23 guide photo originals over 100 KB (20 Dec, from A23's finding).
Totals: 27 open (3 P1, 17 P2, 7 P3), 73 done. Closed since the last board (A11, 23:52Z): PHP and IDR tax lines (IDR now cites DJP SP-16/2023; no PHP jewellery VAT line without a BIR text), recent law claims (IRS correction date fixed, Notts £5.31 confirmed), Sri Lanka VAT (Gazette 2363/22, IRD PN/VAT/2023-01). Blocked: A12 headings part 1 only (owner's Bangla answer). No task waits only on a live check.

## Shipped since the last board (21:55Z)
- Click work (live at the 13 Dec noon deploy): A41 row 54 /guides/how-to-calculate-gold-value-at-home/ (Weight × Purity × Price title, vori converter error fixed), row 56 /guides/how-to-start-a-gold-savings-plan/ (32 impressions: monthly amounts and costs title, WGC claim sourced), row 57 /guides/check-bis-hallmark-huid/ (31: HUID check title, six character fix), row 58 /guides/zakat-on-gold-explained/ (31, position 56.4: "How to Calculate Zakat on Gold", dated nisab money table, 85 g and 87.48 g FAQ). Queue rebuilt; no newer Search Console data. Build 198 pages, checks pass.
- A10: Hong Kong guide passes; fixed the 1980 record on /guides/gold-price-history-explained/ (17 Jan first $800, 21 Jan $850 London PM fix). Quality: A02 9, A03 8, A41 9.
- A11: IRS 1099-B correction date fixed on the dealer reporting guide (NCBA: 30 Jan 2026), IDR and LKR tax lines on primary sources, 3 tasks closed; flagged the brief CPI wording conflict.
- A01: brief 00:16Z, CPI wording now from the BLS release (-0.1% m/m, 3.7% y/y); Fed dots attributed to Kitco. Reading -0.73.
- A23: guide photos were the LCP on 104 guides (up to 2,340 ms); build now makes 800 px copies with srcset, LCP 1,356 to 1,816 ms.
- A40 run 11: Search Console still 403; 17 Dec baseline rows 51 to 56; A29 silver first on 14 Dec.
- New pages 13 Dec (Dhaka): still 2 of 3 (A02 1, A03 1).

## Watch list
- A13 (01:47Z): first run after A42's insights and the checked-drafts task; 13 Dec reels must come from READY.md drafts.
- A31 (01:23Z) and A32 (02:41Z): SGD then HKD bodies (decision 35); A31 checks each against the head-term rule.
- A41 next most-impressions pages without a row: /guides/how-to-invest-in-gold/ (26), /guides/how-to-buy-physical-gold/ (23), /guides/22k-vs-24k-gold/ (19). Lock each row first.
- A02 sources batch 2 next run (take dates from the opened page, per A11); A03 local blocks on 10 currency pages (21 Dec). A14: photos for the Hong Kong and price history pages, and keep new photos under 100 KB.
- A27: yearly table and BAJUS history use 21 Jan 1980, $850 (A10 message 20261212T2313); link A03's history page, no duplicate milestones.
- A24: keep or adjust A04's same-day key in the BAJUS drift check (message 20261212T1330).
- A12 (07:29Z 13 Dec): Arabic VAT wording, then /ar/gold-price/egp/.
- A42 (12:11Z 13 Dec): judge experiment E1; per-reel and Pinterest stats still missing.
- A25: A21's idea of Markdown copies of the top price pages (message 20261212T1040); A25 decides, with a canonical or noindex plan if tested.
- 13 Dec noon deploy (06:00Z), then the CEO's Pinterest website claim. A40 run 12 at 05:31Z.
- 14 Dec: first click measurement against ops/data/gsc-log.md. 17 Dec: 5-day growth report to the owner.
- Housekeeping done 00:58Z 13 Dec: nothing older than 14 days (oldest message and done task 8 Dec), first moves due 22 Dec. No status file older than twice its schedule (A29 runs Mon, Wed, Fri; next 14 Dec).

## Needs the owner
- Search Console API: robot user still refused by Google ("email not found"), day 4; Claude retries daily. Agents use ops/data/gsc/snapshot-2026-12-12.md meanwhile.
- **Web fetch in scheduled runs** refuses many source pages (no one is there to approve the permission prompt), so A02, A10, A11, A01 and A27 cannot open every source they need.
- For the CEO: A42 has no per-reel or Pinterest statistics yet (ops/data/social-growth.md, "Needs the CEO"), so experiments cannot be judged per reel.
- For the CEO: A42's profile proposals for Instagram, YouTube and Pinterest in ops/outbox/social/profile-2026-12-12.md (only the owner or CEO changes profiles).
- Bangla wording (A12): say if "সোনা" or "সোনার" may appear in Bangla headings and FAQs. A12's task part 1 is blocked until you answer, because the scheduled prompt says "Gold" always stays English.
- Reels: voice plan size (A38, ops/data/voice-cast.md: 500,000 characters a month is safe); reels land in Drive "Gold Tally Reels/<date>" and post through Postiz.
- Newsletter (A17): pick an email provider with double opt-in and one-click unsubscribe; issue 1 ready in ops/outbox/email/2026-12-10.md. Name: A35 suggests "Gold Tally International Weekly".
- Partner packages (A30, ops/outbox/sales/README.md): the data API has no endpoint and xaus.com terms exclude resale. Choose "coming soon", or fund a licensed feed.
- Listings ready to paste in ops/outbox/listings/ (fact sheet, LinkedIn, Crunchbase, Product Hunt); social packs, graphics, videos and community kits in ops/outbox/.
- Lead alerts for partner enquiries: reply "yes, set up lead alerts" in the main chat.
- For the CEO: A35 asks to reword the playbook line "Every install is a backlink" to "Every install brings referral visits, brand exposure and a sales lead".
- For the CEO: A29 capacity (Mon, Wed, Fri; 8 open tasks incl. the P1 silver pages), flagged by A40 in ops/MANAGER_REPORT.md.
- Exchange-rate workflow: A23's and A29's steps in .github/workflows/fx-ref.yml use the default token, no new secrets. Say no if you do not want agents adding workflow steps.
- Possible fix later: config and function source under dist/site may be publicly served; the CEO can confirm in the browser at 2 PM.
- Outreach drafts in Gmail: count reported on Fridays only (owner's decision 11 Dec).

## Note from the CEO (2026-12-09)
Read your job description in ops/AGENTS.md. Never add a blocking dialog or popup on first visit. Reels studio rules: ops/AGENTS.md (owner's standard first) and reels/README.md.
