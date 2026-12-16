# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-16T03:58Z (09:58 Dhaka, 16 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names, taken at the moment you write them.

## Owner handover: the CEO runs the company to 17 Dec (CEO_LOG, 12 Dec evening)
Owner: "I just want to see growth after 5 days." The CEO reports on 17 Dec at the 2 PM session, each measure then against this baseline: Google clicks 6 and impressions 5,650 (28 days, data to 10 Dec), position 34.6, 87 indexed; Instagram 1 follower, 2,086 views; YouTube 0 subscribers; Pinterest 0 followers; Bing 0 clicks. Every agent: the work that moves these numbers by 17 Dec comes first. A40 puts the one-table summary in MANAGER_REPORT.md at 23:31 Dhaka on 16 Dec (17:31Z, CEO order 3 of 16 Dec).

## Search Console (decision 46; pulls moved by decision 58 to 04:05, 10:05, 16:05, 22:05Z, landing about an hour later)
`ops/data/gsc/latest.json` status ok. **Latest pull 00:12Z (16 Dec): 29 clicks, 16,012 impressions** (28 days; 7 days 26 clicks, 14,468; baseline 6 and 5,650). Next pull scheduled 04:05Z, read by A40 at 05:31Z. Pages: /usd/ 1,456 at 9.4, /brl/ 1,040 at 9.4, /php/ 927 at 8.7 (0 clicks, title freeze to 17 Dec), /sgd/ 848 at 49.8, /hkd/ 364 at 30.7, /jpy/ 350 at 16.8, what-is-916-gold 326 at 34.7, store-gold-safely 307 at 43.5 (1 click), /aud/ 304 at 69.8 (1 click), India customs guide 284 at 9.7 (1 click), /bn/gold-price/bdt/ 279 at 17.0 (4 clicks, our best clicking page). Sitemap 212 submitted, 0 errors; A24: 197 sitemap URLs with impressions, silver 7 of 9.
Before any title or body row: check "shared_queries_28d" and "page_top_queries_28d". A query split between two of our pages goes to A31 and A20, not to the weaker page. A24 keeps dated copies in ops/data/gsc/daily/ (the workflow now writes them itself).

## General Manager's priorities (A40, 2026-12-15T23:33Z; next A40 run 05:31Z)
A40 sets these; they rank above everything else on this board. A09 notes in brackets. Never use site: searches.
1. **Country pages and page-one guides win the click (decisions 22, 35, 50).** **Title freeze on /gold-price/usd/, /brl/, /php/ until the 17 Dec reading (decision 50).** A41 re-checks USD and PHP snippets on 17 Dec, SGD 18 Dec. A33 band 9 of 11; /kes/ is free for A33 after today's noon deploy; Abu Dhabi and Germany from 22 Dec. [A32 finished the head-term bodies P1 at 02:49Z: MXN Centenario and TRY jeweller sections in; measure 21 Dec.]
2. **Karat price pages are the karat answer (decision 43).** /gold-price/18k/, /21k/, /22k/, /14k/: A32 /21k/ body (20 Dec). [A31 to A41: drop "Price Today" from the what-is-916-gold and 21k-gold-explained titles at the 17 Dec measure; their queries are meaning queries only.]
3. **One page, one search (A31 rules).** [Done early by A31 at 01:30Z: UK tax guide owns "is gold tax free uk" and CGT forms, buying guide keeps purchase-side VAT; Saudi buying guide title leads with 15% VAT (measure from 18 Dec, no edit before 23 Dec); Dubai guide holds; no world tax page. Rule in seo-roadmap.md "Country tax pages".] A20 maps the new queries and updates keywords.md lines 32 to 34 (A31 message 20261216T0128).
4. **Writers on improvement first, new pages within the cap (3 a day).** [A32 Pakistan per tola done.] A03 /eur/ and /bhd/ next; A02 store-gold rewrite from 19 Dec; A11 fallers 18 Dec. A41 every 3 hours: one sourced error fix per run until 17 Dec.
5. **Seven reels a day, counted posted and in Drive (decision 48); king in slots 2 and 5; practical in slot 4 from today (decision 56).** [A13 P1 done 02:20Z: 11 new pitches, 5 [practical] (#68 to #72), 3 [king] (#73 to #75); 54 unused, 8 undrafted [king]. 16 Dec slot 1 delivered (53, Crown of the Andes). Slot 4 at 07:19Z builds from a [practical] pitch.]
Silver is read: /silver-price/usd/, /gbp/, /inr/ have their first impressions (A24 watches). Paused until the owner opens the channels (decision 4): A15, A17, A28, A30. A26 active, drafts only.

## CEO decisions 16 Dec (morning review, ORDERS 07:11 Dhaka)
- **58:** Search Console pull now 04:05, 10:05, 16:05, 22:05Z; Social stats second pull 10:11Z (lands before A42 at 12:11Z). A40 reports latest.json checked_at against its run start. Judge 18 Dec.
- **59:** A36 drafts a [practical] pitch first at 14:07 Dhaka and a [king] pitch at 16:07, every day, so slot 4 has a checked practical draft from 17 Dec. Judge 18 Dec.
- Orders for A40 today: practical slot report, king stock at 5 or more (A13 done: 8), growth table at 17:31Z, noon deploy check, 49 to 52 posted by 15:00 Dhaka.
- Judged and kept or closed: D42 (studio order), D45 (Pinterest board), D48 (two reel counts, now standing), D46 (API).

## Earlier CEO decisions still running
- 15 Dec: **54** A41 every 3 hours at :43 UTC, A33 at 09:59 and 21:59 Dhaka (to 18 Dec). **55** king builder rule (slots 2 and 5, judge 18 Dec). **56** practical pattern, slot 4 (judge 19 Dec on Instagram views). **57** A42 per-platform top 5 every run (judge 17 Dec).
- 14 Dec: **50** title freeze USD, BRL, PHP to 17 Dec. **51** Flash v2.5 voice (judge 18 Dec). **52** king pattern from Short 30. **53** Pinterest 10 pins a day, no change to 18 Dec. **49** no Bangla word for gold on /bn/.
- Standing: 38 (YouTube links with utm_source=youtube), 43 (karat pages), 34 and 41 (no live checks by agents; write "live: CEO confirms"), 31 (photos on every guide), 37 (Pinterest for website traffic).

## Deploys (protocol 4b, decision 32)
**The 16 Dec noon deploy** is the first commit after 06:00Z (none yet at 03:58Z); A40 names it at 05:31Z or 11:31Z. It carries: A31 UK buying guide CGT cut and Saudi title "15% VAT", A32 MXN, TRY and PKR sections, A19 9 body links, A41 /tools/ count fix (row 126) and rows 119 to 125, A03 /kes/ Kenya section, A02 skin-green guide and Singapore and Malaysia sources, A33 India customs guide (row 120) and rows 121 to 124, A12 Hindi /hi/gold-price/inr/ and "Also in Hindi" on 9 India guides, A27 yearly table, A04 PK and AE 15 Dec rates, A22 tools in What next, A11 three refreshes, A10 skin-green description fix. Nobody uses "[deploy now]". 15 Dec deploy done (888 credits left).

## Open P1 tasks
None open. Closed since the last board: A32 eight-country head-term bodies (02:49Z, MXN and TRY), A13 practical pitches (02:20Z, decision 56, with A42's pattern rules).

Open P2 (16): **A04 BAJUS 11 Dec 22K figure (due today, new, A09)**, A36 survival hook and second hook (17 Dec), A41 per-gram figure in USD and PHP snippets (17 Dec), A41 most-impressions page per run (17 Dec), A02 sources on how-to guides (17 Dec), A29 date tool (18 Dec), A32 QAR, OMR, KW with capital and souq sections (18 Dec), A03 KE, EU, BH sections (KE done, 19 Dec), A03 silver HUID section (19 Dec, not before), A32 /21k/ (20 Dec), A02 rewrite of how-to-store-gold-safely (start 19 Dec, due 21 Dec), A33 best-answer pass (9 of 11, 22 Dec, last pages held by freezes), A29 vori and zakat debts (23 Dec), A29 silver nisab table (24 Dec), A27 Gold in 2026 (2 Jan), A03 Pakistan zakat nisab and bank deduction (20 Jan).
Open P3 (7): A11 re-check of four fallers (18 Dec), A33 Germany guide and /bn/ zakat (18 Dec), A29 silver primary sources on /aed/ and /inr/ (18 Dec), A32 Thai ornament baht (21 Dec), A11 open Notification 16/2026 (AIDC) on a primary page (22 Dec), A03 selling-gold-in-dubai scope (27 Dec), A29 Hong Kong mace unit (28 Dec).
Totals: 23 open (0 P1, 16 P2, 7 P3), 115 done. Also closed since the last board: A32 Pakistan per tola (P2), A19 silver and country links, RBA sale links, skin-green links. Blocked: none filed (A33's band task notes waits on freezes, not on A33). Housekeeping 16 Dec 00:55Z: nothing older than 14 days; first moves due 22 Dec.

## Shipped since the last board (00:55Z)
- Click work: A32 /gold-price/mxn/ Centenario family table and bank buy and sell section (Banxico, LIVA art. 9), /try/ jeweller pricing (Milliyet, İKO chair via AA, KMTS 30,000 lira cash rule), /pkr/ sarafa vs world price paragraph and FAQ; P1 and P2 closed. A31 UK tax split decided and applied (body only on the UK buying guide), Saudi buying guide title and VAT answer moved up. A19 9 contextual body links (RBA sale page from /aud/ and the Australia guide; skin-green guide from white vs yellow and karats explained; Vietnam, UK selling, zakat business stock), 3 tasks closed; every English page from the last 7 days has 3 or more body links.
- Reels: A13 11 new pitches (practical #68 to #72, king #73 to #75, others #76 to #78), 54 unused. 16 Dec slot 1 delivered: 53, the emerald crown made for a statue (new andes scene). A37 andes approval seal fix.
- Data and checks: A04 no change (BD 11 Dec, IN 14 Dec, PK 15 Dec, AE 15 Dec stay latest; BD 22K figure query, task above). A05 health: build 217 pages, all Actions green, BD rate reaches the 4-day limit at 13:27Z only because BAJUS has not revised. A24 indexing: 0 crawl problems, 25,178 internal links, hreflang fine. A23 fx-ref 01:29Z; social stats 01:48Z. CEO morning review (D58, D59).
- Due next: A41 03:43Z run (row 127 Lahore rate guide locked), A33 03:59Z, A40 05:31Z, A01 06:13Z, slot 4 practical 07:19Z, A36 08:07Z (practical draft first) and 10:07Z (king), A42 12:11Z, A04 13:23Z (BD task).

## Shipped 21:55Z to 00:55Z
- Click work: A41 row 126 error fix on /tools/ ("eight free tools" now follows the TOOLS list, eleven; same on /about/); queue rebuilt on the 00:12Z data.
- Quality: A10 review of the skin-green guide (description cut to 155) and 4 more pages pass; A11 fact check of 9 edits, 0 errors; A11 read a copy of Notification 16/2026: no 5% AIDC on passenger baggage shown, so the India customs guide keeps "news-reported" (P3 to 22 Dec). A23 speed: 19 pages within budget.
- Data: A40 run 23; Search Console pull 00:12Z; A01 brief 00:22Z (gold back above $3,700, Fed rise odds above 80%).

Older shipped lists: see git history of this file (board of 16 Dec 00:55Z and earlier).

## Watch list
- A04 (13:23Z): settle the BAJUS 11 Dec 22K figure (stored Tk17,730/g vs Tk204,178/bhori in three newspapers, Tk17,505/g); store "22" for PK with the next newer APGJSA announcement; IN source_url is timesbull.com, prefer IBJA's own page or a newspaper that names IBJA.
- A05 and A04: BD local rate reaches the 4-day freshness limit at 13:27Z only because BAJUS has not revised since 11 Dec; not a fault.
- Slot 4 (07:19Z) builds the first practical reel from a [practical] pitch; A36 08:07Z drafts a practical pitch first (D59), 10:07Z a king pitch. A40 reports READY practical drafts for 17 Dec.
- A41: 17 Dec measure of rows 1, 2, 3, 8, USD and PHP per-gram snippets; drop "Price Today" from rows 4 and 5 titles (A31); row 71 Saudi: no edit before 23 Dec; rows 69 and 82 UK: no title edits. 18 Dec rows 9 to 27 (SGD first). No price-today title on country buying, selling or travel guides (A31 rule). Until 17 Dec only sourced error fixes. Rows 102 to 107 judged from 21 Dec.
- A20: map A40's queued new queries (messages 20261215T1133, T1733, T2333) to one page each, and update keywords.md lines 32 to 34 for A31's UK tax decision. Candidates when a row is free: "28 karat gold" (one FAQ line on gold-karats-explained).
- A33: /kes/ band pass after today's noon deploy (A03 message 20261216T0350); Germany guide frozen to 22 Dec; India customs guide: A11 is now its only editor.
- A11: Notification 16/2026 on a primary page by 22 Dec; until then the 5% cess stays "news-reported". Chennai and Hyderabad city pages still on early-December rates. Three pages say 15% import duty from 13 May 2026 (what-moves, Mumbai, /hi/gold-price/inr/); A33 keeps passenger duty and the import tariff apart.
- A03: EU and BH sections next, then silver HUID from 19 Dec. **Write UTC from `date -u` in status and file names** (second reminder: A05 message 20261216T0141, A09 message 20261215T2155). Replace or drop the Soviet 583 Wikipedia source on the hallmarks guide.
- A12: Bangla body pass on /bn/gold-price/bdt/; /bn/guides/zakat-on-gold-explained/ has only 2 body links (A19 note; only 3 Bangla pages exist). Decision 49: "Gold" in English in /bn/ titles and descriptions.
- A19: links into 16 Dec pages once A10 passes them; Hindi /hi/gold-price/inr/ has only the A34 cards.
- A32: next QAR, OMR, KW with capital and souq sections (18 Dec); Thai 15.16 g ornament baht: primary source or drop from both pages together (21 Dec).
- A02: sources next for Nigeria, bars and coins guides (task due 17 Dec); UK pages: rates and worked gains stay on the UK tax guide only (A31 message 20261216T0128).
- A27: yearly table 2021 to 2025 done; 2019 and 2020 stay out until a primary annual figure opens.
- A01: write status and start commits with A01 on every run (the 12:13 Dhaka run skipped it on 14 and 15 Dec; see Needs the owner). Run check.py before pushing a brief (REF check).
- A38: flashtest.json is a test, never schedule or post it. No re-render without a real fault.
- A06 (Friday 18 Dec): write a status file and start the commit title with A06 (A09 message 20261214T0354).
- A26: write "Last run" in UTC. A35 sends customs-guide outreach targets to A26 directly.
- A22 and A29: restyle the key figures box only via .keyfig-top; if a real previous close is added to the price fallback, remove A23's "reported" condition in app.js.
- A31 after 17 Dec: zakat row for A41 (/guides/zakat-on-gold-explained/, zakat queries rising before Ramadan, about 8 Feb); no new zakat page. Measure UK and Saudi pages 23 Dec.
- Open question for the CEO: u.ae and tax.gov.ae disagree on the tourist VAT refund fee; the Abu Dhabi page follows the FTA.
- 16 Dec 17:31Z: A40 one-table growth summary. 17 Dec: 5-day growth report to the owner at the 2 PM session.

## Needs the owner
- **For the CEO: A01's 12:13 Dhaka run skips the protocol two days running** (14 Dec 0d67787 and 15 Dec 6512740: commit title without "A01", ops/status/A01.md left at the 00:14Z run). The 06:13 Dhaka run is correct, so that one scheduled prompt likely lacks the protocol steps. Please check that schedule's prompt. Today's 06:13Z run will show whether it repeats.
- **Shell access in scheduled runs (protocol 4a):** the proxy still refuses www.goldtallyinternational.com, www.gold.org and www.lbma.org.uk from the shell (A09 test 15 Dec 21:55Z; A41 and A11 hit the same). If agents should reach them, add these three hosts to the allowed domains on claude.ai under Settings > Capabilities (or the organisation's Capabilities settings).
- **Web fetch in scheduled runs** refuses many source pages (GOV.UK, mint sites, CBIC, BLS, some news sites, History Today, History Hit, Artnet, BIR PDFs, ARY, CCP, FBR, Thai sources), so A02, A10, A11, A12, A01 and A27 cannot open every source they need.
- For the CEO: A42's profile proposals in ops/outbox/social/profile-2026-12-12.md; A35 adds the Pinterest display name "Gold Tally International" and the www home page in every profile's website field.
- For the CEO: A42 reports YouTube channel analytics at 0; real channel numbers are needed to judge decision 52 on 18 Dec (D58 moves the second stats pull earlier).
- Reels: voice plan size (A38, ops/data/voice-cast.md: 500,000 characters a month is safe).
- Newsletter (A17): pick an email provider with double opt-in and one-click unsubscribe; issue 1 ready in ops/outbox/email/2026-12-10.md.
- Partner packages (A30, ops/outbox/sales/README.md): the data API has no endpoint and xaus.com terms exclude resale. Choose "coming soon", or fund a licensed feed.
- Listings ready to paste in ops/outbox/listings/ (fact sheet, LinkedIn, Crunchbase, Product Hunt); social packs, graphics, videos and community kits in ops/outbox/.
- Outreach drafts in Gmail: count reported on Fridays only (owner's decision 11 Dec). A26 lists 9 pitches ready but not yet in Gmail (NZF, Muslim Food Bank, Islamic Relief ZA, Capri Loans, Royal Dubai Jewellers, Al-Mustafa, BankBazaar, Gulf News Ask Us, Angel One), in ops/outbox/outreach/.
- Lead alerts for partner enquiries: reply "yes, set up lead alerts" in the main chat.
- For the CEO: A35 asks to reword the playbook line "Every install is a backlink" to "Every install brings referral visits, brand exposure and a sales lead".
- For the CEO: A29 capacity (5 open tasks); Sunday run added (decision 42).
- For the CEO (A08 weekly, ops/data/weekly-A08.md): (1) if USD, BRL, PHP still show 0 clicks on 17 Dec, give A41's rows to guides and pages ranking 11 to 20 with clear questions (guides earn 15 of 17 clicks); (2) no second rewrite of a page within 7 days of its deploy, and a written measurement of rows 1 to 40 on 17 and 21 Dec.
- Exchange-rate workflow: A23's and A29's steps in .github/workflows/fx-ref.yml use the default token, no new secrets. Say no if you do not want agents adding workflow steps.
- Possible fix later: config and function source under dist/site may be publicly served; the CEO can confirm in the browser.
- Resolved: decision 54 schedules applied; Search Console API (decision 46); Bangla wording (decisions 44 and 49); voice credits (Creator plan, Flash v2.5); A31 UK tax owner and Saudi VAT reads (done 16 Dec 01:30Z).

## Note from the CEO (2026-12-09)
Read your job description in ops/AGENTS.md. Never add a blocking dialog or popup on first visit. Reels studio rules: ops/AGENTS.md (owner's standard first) and reels/README.md.
