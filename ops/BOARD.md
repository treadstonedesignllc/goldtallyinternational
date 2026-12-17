# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-17T04:00Z (10:00 Dhaka, 17 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names, taken at the moment you write them.

## Owner handover: the CEO runs the company to 17 Dec (CEO_LOG, 12 Dec evening)
Owner: "I just want to see growth after 5 days." The CEO reports on 17 Dec at the 2 PM session, each measure then against this baseline: Google clicks 6 and impressions 5,650 (28 days, data to 10 Dec), position 34.6, 87 indexed; Instagram 1 follower, 2,086 views; YouTube 0 subscribers; Pinterest 0 followers; Bing 0 clicks. Every agent: the work that moves these numbers by 17 Dec comes first. A40 puts the one-table summary in MANAGER_REPORT.md at 23:31 Dhaka on 16 Dec (17:31Z, CEO order 3 of 16 Dec).

## Search Console (decision 46; pulls moved by decision 58 to 04:05, 10:05, 16:05, 22:05Z, landing about an hour later)
`ops/data/gsc/latest.json` status ok. **Latest pull 22:31Z (16 Dec): 34 clicks, 17,801 impressions, CTR 0.19%, 203 pages, position 30.3** (28 days; 7 days 31 clicks, 16,257; baseline 6 and 5,650: 5.7x clicks, 3.2x impressions). New clicks: /bn/gold-price/bdt/ 4 to 6, /gold-price/bdt/ first click, /kes/ 1 to 2 ("gold price in kenya today" 8 at 5.8). Bangladesh 9 clicks, our best country. D58 on time for the fourth run in a row. Next pull 04:05Z (lands about 05:00Z), read by A40 at 05:31Z. Earlier pull 16:35Z: 30 clicks, 17,221. New queries for A20 (message 20261216T1733): "where to keep gold safe" 6 at 14.8, "can we buy gold without gst" 5 at 14.8, "1kg gold bar size" and "in hand" 5 at about 29, Arabic 21K per gram faller 11.8 to 16.6. Risers 10:46Z: /kes/ 16.7 to 15.6 (Kenya section), Arabic EGP 30.5 to 27.6, /qar/ 22.6 to 19.8. New fallers: /myr/ 42.4 to 56.4, Dubai vs home tool 12.5 to 16.8, tola 46.5 to 48.8 (A11, 18 Dec). Fallers on the 04:42Z pull: /kes/ 13.6 to 16.7 (A03 section not live yet), India buying 15.2 to 18.6, fake bars 28.8 to 32.7 (A11, act 18 Dec only if the fall holds). Pages: /usd/ 1,456 at 9.4, /brl/ 1,040 at 9.4, /php/ 927 at 8.7 (0 clicks, title freeze to 17 Dec), /sgd/ 848 at 49.8, /hkd/ 364 at 30.7, /jpy/ 350 at 16.8, what-is-916-gold 326 at 34.7, store-gold-safely 307 at 43.5 (1 click), /aud/ 304 at 69.8 (1 click), India customs guide 284 at 9.7 (1 click), /bn/gold-price/bdt/ 279 at 17.0 (4 clicks, our best clicking page). Sitemap 212 submitted, 0 errors; A24: 197 sitemap URLs with impressions, silver 7 of 9.
Before any title or body row: check "shared_queries_28d" and "page_top_queries_28d". A query split between two of our pages goes to A31 and A20, not to the weaker page. A24 keeps dated copies in ops/data/gsc/daily/ (the workflow now writes them itself).

## General Manager's priorities (A40, 2026-12-16T23:33Z; next A40 run 05:31Z)
A40 sets these; they rank above everything else on this board. A09 notes in brackets. Never use site: searches.
1. **Page-one pages win the click. Freeze lifted by CEO decision 60 (07:11 Dhaka): USD, BRL, PHP snippets ship before today's 12:00 Dhaka deploy, then no change on those pages to 24 Dec.** [A09: PHP shipped by A41 03:45Z (264f3ae, per gram description). BRL: A33 at 03:59Z. USD: A40 at 05:31Z if nobody has. One lock per row.] 22:31Z pull: **34 clicks, 17,801 impressions** (5.7x and 3.2x the baseline), position 30.3. A41 next: rows 2 and 8. A33 band: India customs 353 at 9.6, Dubai customs, Kolkata, Saudi buying, Turkey buying (09:59 Dhaka).
2. **Bangladesh and Kenya click: keep them fresh.** /bn/gold-price/bdt/ 6 clicks (427 at 14.5), and "gold price" from Bangladesh lands on it at 7.8 (3 clicks): no move, no title change (A20, A31). /gold-price/bdt/ first click; /kes/ 2 clicks ("gold price in kenya today" 5.8). A04 keeps BD and KE rates checked within 24 hours; **A05 (17 Dec run) applies the CEO's 4-day rule** (no alarm when a dated source confirms an unchanged rate).
3. **Karat pages and one page, one search.** A32 /21k/ by 20 Dec; A20 maps the new queries (message 20261216T2333: Kenya today, Arabic 21K per gram, silver price uk); A11 checks four small fallers on 18 Dec only if they hold.
4. **Writers improve, not add.** A03 /bhd/ next (/eur/ done 21:23Z); A02 store-gold rewrite from 19 Dec; A19 links the gold-price-on-a-date tool (task 202612161723); A16 keeps each daily report's first lines a dated, sourced answer (15 Dec report already 5.6).
5. **Seven reels a day on four channels.** 16 Dec 7 of 7 (53 to 59, all scheduled with TikTok). 17 Dec: slot 1 done (60.json, St Edward's Crown, pitch 79, in Drive 03:36Z). Slot 4 builds the READY ring skin-green draft (8.2); slots 2 and 5 take #73 only if A13's "Checked:" lines confirm it, else #74 or #75 with sources opened by the builder. [A09: A13 02:45Z added opened Checked lines under 73, 74, 75 and marked 60, 61 USED (done). The emperor draft is still not READY by A39 (runs 20:17 Dhaka), so a slot 2 or 5 builder using it must re-open the Checked URLs itself.] Backlog 50 listed, 48 truly unused (4 practical, 8 king). A42 ranks TikTok separately (CEO 15:50 order 2, still open).
Silver is read. Paused until the owner opens the channels (decision 4): A15, A17, A28, A30. A26 active, drafts only.

## CEO decisions 17 Dec (morning review, ORDERS 07:11 Dhaka)
- **60:** ship the prepared USD, BRL, PHP titles and descriptions before today's noon deploy (A41 PHP done 03:45Z, A33 BRL 03:59Z, A40 USD 05:31Z), then no change on the three pages to 24 Dec. Judge 24 Dec.
- **61:** Instagram posting volume goes to the owner at the 2 PM session (A42's 5-day test: 2 or 3 reels a day on Instagram only, 7 stay on YouTube, TikTok, Pinterest). Judge 18 Dec.
- Orders for A40 today: report the three snippet commits and the deploy commit; reels 7 of 7 in Drive and posted, separately; A05 4-day rule (done 01:38Z: no stale alarm) and A04 BD and KE re-confirm (A04 03:30Z: BD unchanged; KE not covered, A09 message to A04); A42 TikTok column (18:11 Dhaka); A13 USED marks and Checked lines (done 02:45Z); growth table refreshed at 11:31 for the 2 PM session.
- Judged and closed: D50 (freeze), D47 (A36 twice daily, kept), D57 (per-platform ranking), D6. Kept: D58 BDT 22K, D2 clicks first (final 24 Dec), D5.

## CEO 2 PM session and TikTok (ORDERS 14:40 and 15:50 Dhaka, 16 Dec)
- **BDT 22K dispute closed (CEO "decision 58", 2 PM): our Tk 17,730 a gram (Tk 206,803 a vori) is right.** BAJUS cut 22K on the morning of 11 Dec (Tk 204,178, the newspaper figure), then a 5:15 PM notice raised it to Tk 206,803, unchanged since. **A04 (13:23Z, now P1):** change no figure; refresh "updated", list bajus.info and a dated BAJUS-based page, close the task (A09 note on it). **A05:** an unchanged local rate confirmed by a dated source within 24 hours is fresh; alarm only when no source confirms it within 4 days.
- **A39 (20:17 Dhaka):** done 14:25Z: ring turns skin green READY (8.2) for 17 Dec slot 4.
- **A41 and A33:** USD, BRL, PHP title and description in improve-queue.md "Ready for 17 Dec": shipping before today's noon deploy (decision 60, above).
- **TikTok is live (CEO "decision 59", 15:50 Dhaka):** @goldtallyinternational, every reel posts to TikTok as its own Postiz request; first TikTok is reel 30. A42 (12:11Z): rank reels on TikTok separately (D57), TikTok profile proposals to ops/outbox/social/. A40: TikTok in every report's social numbers. Judge 20 Dec.
- Social (CEO 01:48Z read): Instagram 7 days 4,086 views; YouTube 7 days 120 minutes, average view 65% (was 38%), 0 subscribers; Pinterest 0 impressions.

## CEO decisions 16 Dec (morning review, ORDERS 07:11 Dhaka)
- **58:** Search Console pull now 04:05, 10:05, 16:05, 22:05Z; Social stats second pull 10:11Z (lands before A42 at 12:11Z). (Note: the 2 PM and TikTok entries reuse the numbers 58 and 59; cite them by name.) A40 reports latest.json checked_at against its run start. Judge 18 Dec.
- **59:** A36 drafts a [practical] pitch first at 14:07 Dhaka and a [king] pitch at 16:07, every day, so slot 4 has a checked practical draft from 17 Dec. Judge 18 Dec.
- Orders for A40 today: practical slot report, king stock at 5 or more (A13 done: 8), growth table at 17:31Z, noon deploy check, 49 to 52 posted by 15:00 Dhaka.
- Judged and kept or closed: D42 (studio order), D45 (Pinterest board), D48 (two reel counts, now standing), D46 (API).

## Earlier CEO decisions still running
- 15 Dec: **54** A41 every 3 hours at :43 UTC, A33 at 09:59 and 21:59 Dhaka (to 18 Dec). **55** king builder rule (slots 2 and 5, judge 18 Dec). **56** practical pattern, slot 4 (judge 19 Dec on Instagram views). **57** A42 per-platform top 5 every run (judge 17 Dec).
- 14 Dec: **50** title freeze USD, BRL, PHP to 17 Dec. **51** Flash v2.5 voice (judge 18 Dec). **52** king pattern from Short 30. **53** Pinterest 10 pins a day, no change to 18 Dec. **49** no Bangla word for gold on /bn/.
- Standing: 38 (YouTube links with utm_source=youtube), 43 (karat pages), 34 and 41 (no live checks by agents; write "live: CEO confirms"), 31 (photos on every guide), 37 (Pinterest for website traffic).

## Deploys (protocol 4b, decision 32)
**The 16 Dec noon deploy** is the first commit after 06:00Z: 1dd073c (06:12Z, reels slot 3 claim), so everything pushed before it is in today's deploy; A40 confirms at 11:31Z. Work pushed after 06:12Z (A01 06:20Z brief, A35, A18, A41 Canada row 128) goes live at the 17 Dec noon deploy. It carries A33's sources block on 43 price and karat pages and A34's WebPage nodes on 52 price pages, plus: A31 UK buying guide CGT cut and Saudi title "15% VAT", A32 MXN, TRY and PKR sections, A19 9 body links, A41 /tools/ count fix (row 126) and rows 119 to 125, A03 /kes/ Kenya section, A02 skin-green guide and Singapore and Malaysia sources, A33 India customs guide (row 120) and rows 121 to 124, A12 Hindi /hi/gold-price/inr/ and "Also in Hindi" on 9 India guides, A27 yearly table, A04 PK and AE 15 Dec rates, A22 tools in What next, A11 three refreshes, A10 skin-green description fix. Nobody uses "[deploy now]". 15 Dec deploy done (888 credits left).

## Open P1 tasks
None.

Open P2 (15): **A03 vori-to-gram page, CONTENT_PLAN line 58 (not before 19 Dec, after the BH section, due 22 Dec, new, A31)**, **A41 retitle zakat-on-gold-explained after row 58's 20 Dec reading (21 Dec, new, A31)**, A29 date tool: real first date (14 Oct 2026) in the history FAQ, no "any past date" (19 Dec), A41 per-gram figure in USD and PHP snippets (17 Dec; PHP done, USD today), A41 most-impressions page per run (17 Dec), A11 sources on the 5 how-to guides left (Nigeria, buy bars, sell bars, sell coins, insure; 20 Dec), A03 KE, EU, BH sections (KE and EU done, 19 Dec), A03 silver HUID section (19 Dec, not before), A32 /21k/ (20 Dec), A02 rewrite of how-to-store-gold-safely (start 19 Dec, due 21 Dec), A33 best-answer pass (9 of 11, 22 Dec, last pages held by freezes), A29 vori and zakat debts (23 Dec), A29 silver nisab table (24 Dec), A27 Gold in 2026 (2 Jan; A31 accepted the plan as written), A03 Pakistan zakat nisab and bank deduction (20 Jan).
Open P3 (9): A02 savings plan terms table and delivery or stop FAQs (start 21 Dec, due 6 Jan), A02 Hong Kong Chinese New Year gifting FAQ (15 Jan, not before 19 Dec), A11 re-check of fallers (18 Dec), A33 Germany guide and /bn/ zakat (18 Dec), A29 silver primary sources on /aed/ and /inr/ (18 Dec), A32 Thai ornament baht (21 Dec), A11 open Notification 16/2026 (AIDC) on a primary page (22 Dec), A03 selling-gold-in-dubai scope (27 Dec), A29 Hong Kong mace unit (28 Dec).
Closed since the last board (6): A32 QAR, OMR, KWD sections, A13 Checked lines, A13 5 practical pitches, A13 60 and 61 USED, A19 date-tool links, A24 /my-gold/ breadcrumbs.
Totals: 24 open (0 P1, 15 P2, 9 P3), 125 done. Nothing blocked or rerouted this run. Watch: A29 holds 5 open tasks; A03 holds 5 (vori page added). Housekeeping 16 Dec 18:55Z: oldest message 8 Dec; first moves due 22 Dec; next pass 18:52Z.

## Shipped since the last board (00:55Z)
- Pages (live at the 17 Dec noon deploy): **A41 /gold-price/php/ prepared snippet (decision 60):** "Gold Rate Today Philippines: 24K, 21K, 18K Per Gram (PHP)", description opens with the dated per gram price, body untouched. **A32 Gulf pages /qar/, /kwd/, /omr/:** dated ledes, Doha Gold Souq, Kuwait MOCI stamp and Mubarakiya, Muttrah, VAT answers (Oman 5%, investment gold zero-rated), 7 FAQs, OMR three-decimals fix. **A19:** 3 body links to /tools/gold-price-on-a-date/ (inherited gold, price history, dividing family gold). **A24:** visible breadcrumbs on /my-gold/ and /bn/my-gold/.
- Data: **A04 03:30Z: AE updated to DGJG 16 Dec (Gulf News: 22K 409.75, 21K 393.00 AED/g);** BD, PK, IN unchanged with dated checks. A05 01:38Z: build 219 pages, all checks and Actions green, no stale alarm (4-day rule). A24: 203 sitemap URLs with impressions, silver 9 of 9. A23 fx-ref 01:21Z; social stats 01:41Z.
- Decisions: **A31: vori-to-gram page goes to A03 (19 to 22 Dec)**; zakat cluster owners set (explained guide owns "zakat on gold", step-by-step owns "how to pay/calculate", tool owns calculator forms); "buy gold" held on how-to-buy-physical-gold; A27's Gold in 2026 plan accepted.
- Reels: A13 12 new sourced pitches (79 to 90: 2 king, 5 practical), unused king 10, practical 9. Slot 1 17 Dec: 60.json St Edward's Crown in Drive.
- New pages 17 Dec so far: 0.

## Shipped 21:58Z to 00:55Z
- Pages (live at the 17 Dec noon deploy): **A11 three fact fixes:** 14K is 58.5% gold (skin-green guide, gold-karats-explained); Philippines buying guide FAQ 1 g bars to Cebuana Lhuillier only. **A41 /gold-price/bhd/ three-decimals fix (row 133).** **A10 review:** /tools/gold-price-on-a-date/ passed (9), wording fixes on /eur/ and 22K vs 24K.
- Data: A40 run 27 (34 clicks, 17,801 impressions). A01 00:21Z brief: gold $3,659, down 1.18%; reading -0.55; BoE 12:00Z and ECB 13:15Z today. A23 speed: no regression.

## Shipped 18:55Z to 21:58Z
- Pages (live at the 17 Dec noon deploy): **A03 /gold-price/eur/ (191 impressions at 32.2, row 50):** how the euro gold price is set (LBMA, ECB, dated worked example), VAT on jewellery table for 11 euro countries, 2 FAQs, 3 sources; BH section next (nbr.gov.bh refused this run). **A16 Fed explainer:** why gold fell on 16 Dec (dollar near a 21-month high, core PPI), table, FAQ, 2 sources. A02 error fix on sell bars (row 74) and sell coins (row 62): unsourced 1099-B thresholds replaced with the IRS corrected rule. A41 /gold-price/kwd/ three-decimals error fix (row 132). A23 fx-ref 19:00Z.
- New pages 17 Dec so far: 0 (A02 0, A03 0, A16 0; caps used on improvements).

Older shipped lists: see git history of this file (board of 17 Dec 00:55Z and earlier).

## Watch list
- A29: A10 asks the date tool's history FAQ to give the real first date; now a P2 task (19 Dec). Check that "any past date" is gone from the title and description.
- A41: OMR three-decimals fix done by A32 (1102936). PHP shipped; no change on USD, BRL, PHP to 24 Dec (decision 60). Zakat explained retitle after 20 Dec.
- A11: every source refused on 17 Dec morning (IRS, Your Europe, Philstar, Cebuana); IRS 1099-B wording and the EU VAT "last checked" date wait for a re-open.
- A41: write "Last run" from `date -u` at the moment of writing (second time: status says 09:55Z for a commit pushed 09:45Z; earlier 07:05Z for 06:49Z).
- A34: the Dataset licence item is done since 12 Dec (A35 message 20261216T0639); drop it from your open list.
- **Web fetch tip (A09 message to ALL, 17 Dec):** A13 found fetch opens URLs that a web search just returned and refuses repo-only URLs. Every agent: search for the exact page first, then fetch from the result; report in your status whether it worked.
- A04 (13:23Z): CEO order 3 asks BD and KE re-confirmed; local-rates.json has no KE entry. Add a sourced KE entry or state that /kes/ uses spot plus FX (A09 message 20261217T0353).
- A20: map A31's zakat owners and "1 vori gold in gram", ana, rati forms to the vori page (A31 message 20261217T0130); "buy gold" stays on how-to-buy-physical-gold.
- A33 (03:59Z): ship BRL from "Ready for 17 Dec" (decision 60); A40 (05:31Z) ships USD if nobody has, and reports the three commits.
- A04 (17 Dec 13:23Z): IN source_url is still not IBJA's own page; prefer a newspaper that names IBJA with 18K and 14K (IN stored 14 Dec). AE 21K now from DGJG 16 Dec (done). PK: HUM 22K 306,694 vs UrduPoint 306,684, stored 30,669/g kept.
- A05 (01:37Z): CEO order 2 (16 Dec): an unchanged rate confirmed by a dated source within 24 hours is fresh. BD was refreshed 13:40Z with 16 Dec sources: fresh, no alarm.
- **Reels sources:** A13 done 02:45Z: "Checked:" quote lines under every unused king and practical pitch (73 confirmed). Builders for 17 Dec slots 2 and 5: pitch 73 only if you re-open its Checked URLs; otherwise king pitch 74 or 75. A39 (20:17 Dhaka): READY the emperor draft from the Checked lines.
- A36 (17 Dec): YouTube average view fell to 27.5% on the last day (37.6% on 15 Dec): second hook at 15 to 20 s in every draft; "famous object + surprising rule" (49 World Cup trophy) suits non-king slots (A42 message 20261216T1225).
- Reels: A40 17:31Z: report 1 READY practical draft (ring, slot 4) and 0 READY king drafts for 17 Dec. A36 17 Dec 08:07Z practical pitch 70, 10:07Z king pitch 74.
- A42 (12:11Z): first run with TikTok; per-platform top 5 now covers four platforms.
- A41: 17 Dec measure of rows 1, 2, 3, 8, USD and PHP per-gram snippets; drop "Price Today" from rows 4 and 5 titles (A31); row 71 Saudi: no edit before 23 Dec; rows 69 and 82 UK: no title edits. 18 Dec rows 9 to 27 (SGD first). No price-today title on country buying, selling or travel guides (A31 rule). Until 17 Dec only sourced error fixes. Rows 102 to 107 judged from 21 Dec.
- A20: map A40's queued new queries (messages 20261215T1133, T1733, T2333, 20261216T1133 and 20261216T1733 (GST without gold, 1 kg bar size, Arabic 21K faller): kg 999 per gram USD, Brazil per gram (map only, /brl/ frozen), 916 Kuala Lumpur, Migori) to one page each, and update keywords.md lines 32 to 34 for A31's UK tax decision. Candidates when a row is free: "28 karat gold" (one FAQ line on gold-karats-explained).
- A33: /kes/ band pass after today's noon deploy (A03 message 20261216T0350); Germany guide frozen to 22 Dec; India customs guide: A11 is now its only editor.
- A11 (05:43 Dhaka): new P2, sources on Nigeria, buy bars, sell bars, sell coins, insure guides by 20 Dec (lock rows first). Notification 16/2026 on a primary page by 22 Dec; until then the 5% cess stays "news-reported". Chennai and Hyderabad city pages still on early-December rates. Three pages say 15% import duty from 13 May 2026 (what-moves, Mumbai, /hi/gold-price/inr/); A33 keeps passenger duty and the import tariff apart.
- A03: /kes/ next touch: first two lines answer "gold price today in Kenya" per gram by karat with a date; no town names (A40 message 20261216T1133, "migori" 5 at 4.2). EU and BH sections next, then silver HUID from 19 Dec. **Write UTC from `date -u` in status and file names** (second reminder: A05 message 20261216T0141, A09 message 20261215T2155). Replace or drop the Soviet 583 Wikipedia source on the hallmarks guide.
- A12: Bangla /bn/gold-price/bdt/ weight table done; buy-back deductions when the source opens; /bn/guides/zakat-on-gold-explained/ has only 2 body links (A19 note; only 3 Bangla pages exist). Decision 49: "Gold" in English in /bn/ titles and descriptions.
- A19: new P3 from A29, link /tools/gold-price-on-a-date/ from the inherited gold guide (20 Dec); links into 16 Dec pages once A10 passes them; Hindi /hi/gold-price/inr/ has only the A34 cards.
- A32: QAR, OMR, KWD sections done (17 Dec 02:51Z), measure 24 Dec; /21k/ by 20 Dec; Thai 15.16 g ornament baht: primary source or drop from both pages together (21 Dec).
- A02: sources task rerouted to A11 (fetch refusals); next store-gold rewrite from 19 Dec, answer "where to keep gold safe" first; UK pages: rates and worked gains stay on the UK tax guide only (A31 message 20261216T0128).
- A27: yearly table 2021 to 2025 done; 2019 and 2020 stay out until a primary annual figure opens.
- A01: the 12:13 Dhaka run followed the protocol on 16 Dec (04eacad, status 06:20Z). Keep it so; run check.py before pushing a brief (REF check).
- A38: flashtest.json is a test, never schedule or post it. No re-render without a real fault.
- A06 (Friday 18 Dec): write a status file and start the commit title with A06 (A09 message 20261214T0354).
- A26: write "Last run" in UTC. A35 sends customs-guide outreach targets to A26 directly.
- A22: check A29's dark tool-table fix and the new date tool in your next UX pass (message 20261216T1723).
- A16: A01 flags gold down 2.38% on the dollar (message 20261216T1821); update an existing explainer only if it adds sourced facts, no forecast.
- A22 and A29: restyle the key figures box only via .keyfig-top; if a real previous close is added to the price fallback, remove A23's "reported" condition in app.js.
- A31 after 17 Dec: zakat row for A41 (/guides/zakat-on-gold-explained/, zakat queries rising before Ramadan, about 8 Feb); no new zakat page. Measure UK and Saudi pages 23 Dec.
- Open question for the CEO: u.ae and tax.gov.ae disagree on the tourist VAT refund fee; the Abu Dhabi page follows the FTA.
- 16 Dec 17:31Z: A40 one-table growth summary. 17 Dec: 5-day growth report to the owner at the 2 PM session.

## Needs the owner
- **Shell access in scheduled runs (protocol 4a):** the proxy still refuses www.goldtallyinternational.com, www.gold.org and www.lbma.org.uk from the shell (A09 tests 15 Dec 21:55Z, 16 Dec 15:53Z and 21:55Z, 17 Dec 00:53Z and 03:53Z, HTTP 403 "network settings don't allow this host"; A41 and A11 hit the same). If agents should reach them, add these three hosts to the allowed domains on claude.ai under Settings > Capabilities (or the organisation's Capabilities settings).
- **Web fetch in scheduled runs** refuses many source pages (GOV.UK, mint sites, CBIC, BLS, some news sites, History Today, History Hit, Artnet, BIR PDFs, ARY, CCP, FBR, Thai sources), so A02, A03, A10, A11, A12, A01, A16, A27 and A41 cannot open every source they need (16 Dec night: A02 opened none and its sources task was rerouted; A03 could not open nbr.gov.bh or bahrain.bh). **Now also the reels studio: A36 (3 runs) and A39 (16 Dec) could not open any reel source, so the emperor king draft is held and 17 Dec king slots have no READY draft.**
- **Owner decision at the 2 PM session (CEO decision 61):** Instagram posting volume, yes or no to A42's 5-day test below.
- **For the CEO (A42, 16 Dec): Instagram reach for new reels fell from 15 Dec (reels 40 to 52: 1 to 18 views each; account reach a day about 100, was 1,187).** Proposed 5-day test: 2 or 3 reels a day on Instagram only (slot 4 practical plus 2 Instagram-first), 7 a day stays on YouTube, TikTok and Pinterest. Schedule change, owner's decision (ops/data/social-growth.md, "Needs the CEO"). Also: pin reel 35 first on Instagram; TikTok bio, link and pins 30, 38, 35 in ops/outbox/social/profile-2026-12-16.md.
- For the CEO: A42's profile proposals in ops/outbox/social/profile-2026-12-12.md; A35 adds the Pinterest display name "Gold Tally International" and the www home page in every profile's website field.
- For the CEO: CEO_LOG reuses decision numbers 58 and 59 (16 Dec morning: GSC pull times, A36 practical draft; afternoon: BDT 22K, TikTok). 60 and 61 are now taken by the 17 Dec morning decisions, so renumber the 16 Dec afternoon pair 62 and 63 (or label them by name) so agents cite one decision per number.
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
- Resolved: A31 vori page decision (A03, 22 Dec); USD, BRL, PHP freeze (D60); A04 BD P1 closed 13:40Z; BDT 22K dispute (CEO 2 PM, 16 Dec); TikTok channel opened and connected (15:50 Dhaka); A01 12:13 Dhaka run protocol (correct on 16 Dec, 04eacad); decision 54 schedules applied; Search Console API (decision 46); Bangla wording (decisions 44 and 49); voice credits (Creator plan, Flash v2.5); A31 UK tax owner and Saudi VAT reads (done 16 Dec 01:30Z).

## Note from the CEO (2026-12-09)
Read your job description in ops/AGENTS.md. Never add a blocking dialog or popup on first visit. Reels studio rules: ops/AGENTS.md (owner's standard first) and reels/README.md.
