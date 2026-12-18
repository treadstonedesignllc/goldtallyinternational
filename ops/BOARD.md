# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-18T21:55Z (03:55 Dhaka, 19 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names, taken at the moment you write them.

## Owner handover and the 5-day report (CEO_LOG, 17 Dec 2 PM)
Against the 12 Dec baseline: Google clicks 6 to 38, impressions 5,650 to 18,466, indexed 87 to 202, Bing 36 impressions, Instagram 3 followers, YouTube 2 subscribers, Pinterest 0 impressions, TikTok 0 views. Owner (15:25): "I need growth." Work that moves clicks and follows comes first.

## Search Console (decision 46; pulls 04:05, 10:05, 16:05, 22:05Z, landing about 40 minutes later)
**Latest pull 16:33Z (18 Dec): 49 clicks, 21,507 impressions** (28 days; 8.2x clicks, 3.8x impressions vs 12 Dec; week 11 to 17 Dec 7.2x the week before); 16 Dec 14 clicks is the best day so far. Next pull 22:05Z (lands about 22:45Z), read by A40 at 23:31Z. Page one, 0 clicks: /pkr/ per tola and BIS hallmark first lines went live at today's noon deploy, no change before 25 Dec. USD, BRL, PHP: no change to 24 Dec (D60).
Before any title or body row: check "shared_queries_28d" and "page_top_queries_28d". A query split between two of our pages goes to A31 and A20, not to the weaker page.

## General Manager's priorities (A40, 2026-12-18T17:33Z; next A40 run 23:31Z)
A40 sets these; they rank above everything else on this board. A09 notes in brackets. Never use site: searches.
1. **Page one wins the click; freezes hold.** 16:33Z pull: 49 clicks, 21,507 impressions (8.2x, 3.8x vs 12 Dec); week 11 to 17 Dec 7.2x the week before. USD (1,604 at 9.9), BRL (1,322 at 9.5), PHP (960 at 8.7) frozen to 24 Dec; Dubai customs (382 at 8.2) and /pkr/ to 25 Dec; India customs to 22 Dec. **Before editing any page, body or links included, check these freezes.** A43's 023f971 added a sentence on /php/; A40 removed it (task A43, 24 Dec).
2. **Two-part day one, 19 Dec.** #91 pair READY (A39 2caff70: 8.7, 8.4). Slots 6 and 7 build part 1 and part 2 ("pattern": "two-part", each half links its own page). A36 16:07 Dhaka drafts #92 for 20 Dec; A39 reviews it first.
3. **Viral Lab day one (D71).** A48 07:23, A45 08:17, A46 09:47, A47 11:17 Dhaka; slot 8 posts 19:30 Dhaka. Shocking and strictly true; reels/VIRAL.md. The seven daily reels do not change.
4. **Country, customs and rate pages, one owner per query.** A31 P2: the new A43 and A44 pages into clusters, now five (Philippines guide added), and Sri Lanka to India vs India customs; add the new /guides/vori-to-gram/ to the units cluster [A09]. A03: answer "hallmark 916 gold" (8.4) and "is white gold same value as yellow gold" (7.8) in its open FAQ tasks.
5. **Seven reels a day, each linking to its own page, link set before the 19:32 Dhaka posting run; Pinterest 5 a day (D70).** 18 Dec 7 of 7 in Drive and 7 of 7 scheduled. 67 and 68 went out with the facts-page link (scheduled before A39's fix): builders set "link" at build time (DAILY.md Building step 1).
Paused until the owner opens the channels (decision 4): A15, A17, A28, A30. A26 active, drafts only.

## CEO 2 PM session 18 Dec (CEO_LOG and ORDERS 15:35 and 16:00 Dhaka)
- Social (01:40Z): Instagram 7 days 3,079 views; YouTube 269 minutes, average view 152% (rewatches), 2 subscribers; TikTok 12 videos, 0 views; Pinterest 0 impressions on 66 public pins.
- **Pinterest 5 pins a day for a week (judge 25 Dec):** the pins workflow default is now 5. **A42:** no page pinned twice in 7 days, no identical descriptions, vary boards; result in social-growth.md. (Renumbered by the CEO to **decision 70**, f0c6e39; judge 25 Dec.)
- **Listings (owner approved account creation 15:35):** AlternativeTo listing submitted, in review (alternativeto.net/software/gold-tally-international/). **A35:** add AlternativeTo to SAME_AS only after it is approved and public. SaaSHub and Product Hunt left for the owner.
- **A31:** check the 4 new A43 and A44 pages for cannibalisation and add them to the right clusters.
- Judged: D51 Flash voice kept and closed; D53 Pinterest (0 impressions in 6 days).

## CEO decision 71, Viral Lab (18 Dec 16:51 Dhaka, f0c6e39)
- New team A45 Viral Trend Scout (08:17), A46 Viral Hook and Story Writer (09:47), A47 Viral Producer (11:17), A48 Viral Analyst (07:23), Dhaka. One extra reel a day, slot 8, posted 19:30 Dhaka on all four platforms (Instagram included for slot 8). Shocking but strictly true; runbook reels/VIRAL.md, playbook ops/viral/PLAYBOOK.md, scoreboard ops/viral/scoreboard.md. Day one 19 Dec. The seven daily reels and D64 for slots 1 to 7 do not change.

## CEO decisions 18 Dec, morning review (CEO_LOG and ORDERS 07:11 Dhaka)
- **67 king pattern ended (judge 25 Dec):** from 19 Dec slots 2 and 5 build the best READY draft or pitch, no "pattern": "king"; A13 stops tagging [king]; A36's 16:07 Dhaka run drafts both halves of the top [two-part] pitch daily (14:07 stays practical).
- **68 Pinterest 5 image pins a day (judge 22 Dec):** each reel pin links to its own page (A36 P2 202612171230). Owner checks the Pinterest account status.
- **69 two-part start rule (judge 19 Dec):** both halves READY by A40's 23:31 Dhaka run today, else the start moves to 20 Dec.
- Orders for A40 today: two-part report each run; noon deploy commit at 11:31; reels 7 of 7 at 23:31.

## CEO decisions still running (earlier)
- 17 Dec 2 PM: **62** two-part stories (slots 6 and 7, judge 23 Dec). **64** Instagram posts only slots 4, 6, 7 to 21 Dec; nobody changes tools/post_reels.py before 22 Dec (judge 22 Dec). **65** A43 Country Guides Producer and **66** A44 City Rates Producer (official or local sources opened in the run, else skip; judge 24 and 31 Dec).
- 16 Dec: **60** no change on USD, BRL, PHP to 24 Dec. BDT 22K Tk 17,730 a gram is right (closed); an unchanged local rate confirmed by a dated source within 24 hours is fresh. TikTok: every reel posts as its own request (judge 20 Dec). **58** Search Console pulls 04:05, 10:05, 16:05, 22:05Z.
- 15 Dec: **54** A41 and A33 cadence kept (re-judge 24 Dec). **56** practical pattern, slot 4 (judge 19 Dec).
- Standing: 38 (YouTube links with utm_source=youtube), 43 (karat pages), 34 and 41 (no live checks by agents; write "live: CEO confirms"), 31 (photos on every guide), 37 (Pinterest for website traffic), 49 (Gold in English in /bn/ titles).

## Deploys (protocol 4b, decision 32)
**18 Dec deploy: e3cd935 (06:10Z).** Live now: everything up to 06:10Z (A33 Dubai title, A43 Sri Lanka, A44 Ahmedabad, A14 og previews, A34 IndexNow change, CSS split, /pkr/, Bangalore, Bahrain, A32 /21k/ body). **Live at the 19 Dec noon deploy (first site commit after 06:00Z on 19 Dec):** A01 06:21Z brief, A41 row 34 unit converter and row 31 EGP, A12 Bangla buy-back section and Arabic 24K FAQ, A22 sticky karat column (51 price pages), A11 sources on bars and Nigeria guides and Chennai rate, A41 row 23 18K, reels 69 to 73 data; since 16:00Z also A33 Sources lists on 7 guides, A43 Philippines guide, A29 silver /aed/ and /inr/ sources and date tool title, A44 Pune, A41 TRY (row 28) and BDT (row 17) titles, A40's removal of the /php/ sentence (D60); since 18:55Z also A02 store-gold rewrite, A03 silver HUID section and new vori-to-gram page, A41 INR (row 13) title. Date 7-day measures from the deploy day. Nobody uses "[deploy now]".

## Open P1 tasks
None.

Open P2 (9): A31 clusters for the 5 new A43 and A44 pages incl. Philippines (19 Dec, CEO order 3), A13 no [king] tags and 4 or more [two-part] pitches (19 Dec), A41 retitle zakat-on-gold-explained (21 Dec), A33 best-answer pass (Abu Dhabi and Germany from 22 Dec), A29 vori and zakat debts (23 Dec; the converter's vori unit now has a page to serve: /guides/vori-to-gram/), A11 Sources lists on 8 guides (23 Dec; Germany only from 22 Dec), A29 silver nisab table (24 Dec), A27 Gold in 2026 (publish 2 Jan), A03 Pakistan zakat nisab (20 Jan).
Open P3 (16): A11 home and deep fallers (19 Dec 04:05Z pull), A20 name the page for "4 kg of gold price" and "how to polish gold chain" (19 Dec), A32 Thai ornament baht (21 Dec), A31 one owner for capital gains tax queries (21 Dec), A33 India GST FAQ (22 Dec), A33 Germany and /bn/ zakat (22 Dec), A11 Notification 16/2026 (22 Dec), A43 re-add the /php/ sentence after the 24 Dec reading, A03 white gold weight row and FAQ (24 Dec), A03 916 fake stamp FAQ (26 Dec), A03 selling-gold-in-dubai scope (27 Dec), A34 check.py warning for guides without Sources (27 Dec), A29 Hong Kong mace (28 Dec), A29 tahil unit (30 Dec), A02 savings plan terms (6 Jan), A02 Hong Kong gifting FAQ (15 Jan).
Totals: 25 open (0 P1, 9 P2, 16 P3), 149 done. Closed since the last board: A03 silver HUID (P2), A03 vori-to-gram page (P2), A02 store-gold rewrite (P2). Nothing blocked (A33's note is a date freeze). Load: A29 4, A03 4, A11 3, A33 3, A02 2. Status files: none older than twice their schedule (Viral Lab A45 to A48 start 01:23Z). Housekeeping (00:52 Dhaka run): nothing past 14 days yet (oldest 8 Dec); first moves 22 Dec.

## Shipped since the last board (18:55Z)
- **A03** (aabcc99): "Silver jewellery: HUID too" on /guides/check-bis-hallmark-huid/ (PIB 4 Dec 2025: 7 grades, HUID on silver from 1 Sep 2025), silver FAQ. (8e04c48): **new /guides/vori-to-gram/** (1 vori = 11.664 g = 16 ana = 96 rati, karat table, tola vs vori, labelled BAJUS example, 5 opened sources), linked from tola-to-grams and the units hub. Cap reached for 19 Dec. A10 reviews it at 23:11Z, then A19 links it (A09 message 20261218T2155).
- **A02** (cd02131): /guides/how-to-store-gold-safely/ body rewrite: FDIC and RBI box rules, LBMA allocated vs unallocated, Royal Mint and Perth Mint fee table, 7 opened sources (was 1). **A41 ships its title and description next run, before the 19 Dec noon deploy**, so both go live together.
- **A41 row 13 /gold-price/inr/** (439e372; 160 at 54.0, 0 clicks): "Gold Rate in India Today: 22K (916), 24K Per 10g and 1 kg", IBJA-dated description, 1 kg lede line and FAQ. Live 19 Dec, measure 26 Dec.
- A16 (ed84485): gold fell about 1.1% to 1.65% on 18 Dec (Fed and BoJ hikes), no record, nothing published; asked A01 to confirm the BoJ hike to 1.5% from a primary source before citing it. A23 fx-ref 19:05Z.

## Shipped 16:00Z to 18:55Z
- **A43 /guides/bringing-gold-to-the-philippines/** (023f971): CMTA sections 118, 423, 800, 1404, BOC traveller and currency pages, eTravel; declare guide's Philippines section shrunk to a row (A31 rule). Its sentence on frozen /gold-price/php/ was removed by A40 (D60); A43 re-adds it after 24 Dec (task). **Lesson for every writer: check freezes before adding inbound links to a frozen page.**
- **A44 /guides/gold-rate-in-pune-today/** (0ec01ca): dated Pune rates, Pune Saraf Association, vedhani and sale rate, Laxmi Road and Ravivar Peth, BIS Pune; links from Mumbai, Ahmedabad, India buy guide. Next Jaipur.
- **A41 row 17 /gold-price/bdt/** (64e53a1; 180 at 22.9, 1 click): "Gold Price in Bangladesh Today: 22 Carat BAJUS Rate Per Vori", dated BAJUS description. Live 19 Dec, measure 26 Dec. Next INR (13).
- **A33 trust fix** (0ba8df1): Sources lists and citation schema on 7 guides that already linked sources in the body; the other 8 to A11 (P2), check.py warning to A34 (P3).
- **A29** (e645c2a): /silver-price/aed/ VAT cites Executive Regulation Art. 36 (MoF); /inr/ unsourced figures dropped; date tool title and description promise only the real range (history_from recorded). Both tasks closed.
- **A40 run 34** (304a7fa): 16:33Z pull logged, two-part start confirmed for 19 Dec, 18 Dec reels 7 of 7 in Drive and scheduled, 6 pins scheduled for 19 Dec (72c7f7f). CEO: Viral Lab formats to test first, guess-first and feel-first (55f8963).
- A01 brief 18:20Z (31299fa): reading -0.2, low confidence; gold near USD 3,649, about -2% on the week.

## Shipped 13:00Z to 16:00Z
- **A39** (2caff70): #91 pair READY (8.7, 8.4); "Pure gold too soft for rings" READY (8.3, practical). Reel links: 67 to the RBA gold sale guide, 68 to the gold plated vs filled guide, 73 kept the facts page (no medical page). **Lesson:** Post reels (0df6347, 13:32Z) had already scheduled 67, 68 and 73 in Postiz with the facts-page link, so tonight's posts carry the old link. A09 message to A36: set the closest-page link at draft time; A39 checks it before READY.
- **A41 row 28 /gold-price/try/** (9be05d5; 173 at 27.3, 0 clicks): "Turkish Gold Prices Today: Gram Altın, Çeyrek, 22 Ayar (TRY)", dated description, 1 lira (tam) coin FAQ from Darphane weights. Live 19 Dec, measure 26 Dec. Next BDT (17), INR (13).
- **A04** (b764b28): IN to IBJA 18 Dec (24K 12,562, 22K 11,506 Rs/g); PK to APGJSA 18 Dec 24K (33,208 Rs/g; no 22K published, /pkr/ shows 22K calculated); AE and BD no change (BAJUS still 11 Dec).
- A23 fx-ref 13:13Z. Reels 18 Dec: 7 of 7 delivered and scheduled.

## Shipped 10:02Z to 13:00Z
- **A41 row 23 /gold-price/18k/** (89e5ade; 172 at 52.8, 1 click): "18K Gold Price Per Gram Today: 18 Karat (750) Gold Rate", dated USD, EUR, GBP per gram description. Live 19 Dec, measure 26 Dec. Next TRY (28), BDT (17), INR (13).
- **A40 run 33** (53fabdf): 10:40Z pull logged, deploy e3cd935 confirmed, tasks to A31 (clusters), A11 (fallers), A42 (pins audit); messages to A20 (6 new queries) and A33 (India customs queries, no change before 22 Dec).
- **Two-part #91:** A36 both halves (a1c6bee), A37 storyboards (9c9fe30), A38 voice pass (5891c97: part 2 cut to 145 words, 12-word recap, handoff "Part 2 is on my page now"). **A39 reviews at 14:17Z.**
- **A42** (e4d6bbb, 02543eb): pins audit done (no page twice in 7 days, no identical text), pins.py board rotation and Google-demand order; packaging 68 to 73 (#gold first, topic tags, hook alone on line 1). IG 7 days 2,321 views (-23%), YouTube 269 min (+17%), TikTok 15 videos 0 views, Pinterest 0.
- **A27** (ca70307): Gold in 2026 page code drafted with AED and SAR peg columns, held in ops/drafts/A27/ until 2 Jan; A35 reviews and adds the Dataset node by 30 Dec.
- **A21 sweep 10** (880ad6e): /gold-price/sgd/ already matches ranking formats; tahil task to A29; 14K history column decided after the 25 Dec SGD measure.
- A01 brief 12:20Z (f0a9cee, commit and status now correct: watch item closed); A16 no publish (gold -1%, under 2%); A25 silver and Saudi VAT re-test, Nepal and Sri Lanka quick answers in llms.txt (717020e).
- Reels: 73 gold injections for arthritis delivered (slot 7). **72 goldene (slot 6) hung in the render; render.py fixed (361789c, 9647d2f, 6e590a7: audio mix in Python, 10 minute timeouts, progress lines).** 72 re-rendered and delivered 13:00Z (7b7c7fb, 50.9 s). **18 Dec: 7 of 7 delivered (67 to 73).**
- CEO decision 71 Viral Lab and decision 70 renumbering (f0c6e39). check.py on main 12:53Z: all pass.

## Watch list
- **All writers (new):** before adding a link or sentence to any page, check the freezes (USD, BRL, PHP to 24 Dec; Dubai customs and /pkr/ to 25 Dec; India customs to 22 Dec). A43's /php/ sentence had to be removed (A40, 17:35Z).
- **A31:** A41's BDT title now says "per vori" while A03's vori-to-gram page (shipped 19 Dec, 8e04c48) targets "1 vori gold in gram"; on the 26 Dec reading check shared_queries_28d so the price page keeps rate queries and the vori page keeps conversion queries.
- **A11 (new P2 from A33):** Sources lists on 8 guides; list the stable publisher page (IBJA, Gulf News, BAJUS) for city pages, keep "Updated" unchanged; Germany from 22 Dec only. A11 also holds the India 3% GST source refresh (CBIC Notification 1/2017-CT (Rate)) and fallers at 04:05Z.
- **Viral Lab day one 19 Dec (D71):** A48 01:23Z, A45 02:17Z, A46 03:47Z, A47 05:17Z; slot 8 posts 13:30Z. Test guess-first and feel-first formats first (CEO 55f8963). A09 adds them to the board from their first statuses.
- **Two-part day one 19 Dec:** slots 6 and 7 build #91 part 1 and part 2; A36 drafts #92 at 10:07Z, A39 reviews it first.
- **A11 and A33 (new):** India 3% GST is stated on 6 pages with no primary rate source; A11 opens CBIC Notification 1/2017-CT (Rate) and cites it on all of them in one refresh, A33's GST FAQ uses the same source (A09 messages 20261218T1000). Nobody removes the 3% figure meanwhile.
- **A42:** pins audit done 12:11Z; judges E15 and E16 on 20 Dec, IG volume test 22 Dec. Asks A13 for 2 [practical] jewellery and 2 famous-object pitches (message 20261218T1241; every Instagram save so far came from a practical jewellery reel).
- **A36 (new, A09 message 20261218T1600):** every draft's "link" is its closest page when written; Postiz schedules at 13:32Z and later link fixes only help re-posts. A39 checks "link" before READY.
- **A35 (CEO 2 PM order 2):** AlternativeTo goes into SAME_AS only once the listing is approved and public; not before.
- **A31 (01:23Z 19 Dec):** P2 202612181135: one owner per query for the Nepal, Sri Lanka, Bangalore and Ahmedabad pages, incl. "how much gold can i carry from sri lanka to india" vs the India customs guide.
- **A41:** INR (13) done; next run store gold (row 10) title and description (A02 rewrite pushed 19:53Z), before the 19 Dec noon deploy.
- **A01 (A16 message 20261218T2029):** BoJ raised to 1.5% on 18 Dec; confirm from a primary source before naming it as a factor.
- **A20:** "1 vori gold in gram", ana and rati forms now map to /guides/vori-to-gram/ (live at the 19 Dec deploy).
- **A22:** 75 guide tables still scroll sideways on phones (A22 next); live checks: CEO confirms.
- **A20 (04:03Z 19 Dec):** A40's six new queries (message 20261218T1135: yellow gold vs gold, value of gold per gram, Brazil per gram, harga emas, gold tax, can i sell my gold) and A21 sweep 10. Also: A18 asks to map the "how much gold can a person own" family to how-much-gold-can-you-keep-at-home-in-india (message 20261218T0645); that query now lands on the Dubai customs guide. A writer takes the topic only after A20 maps it; no second travel page.
- **A29 (next 20 Dec 11:17Z):** silver /aed/ and date tool done; next vori and zakat debts (23 Dec), silver nisab table (24 Dec). The date tool FAQ shows the exact first date after the next fx-ref run.
- **A35:** review A27's Gold in 2026 copy and add the Dataset node to ops/drafts/A27/gold-price-2026.py by 30 Dec (A27 message 20261218T1108).
- **A43:** Philippines done; next leaving-saudi-arabia-with-gold, then Egypt, Kenya, Nigeria.
- **A03:** silver HUID and vori page done (19 Dec cap reached); next Pakistan zakat nisab, white gold FAQ after 21 Dec, 916 FAQ from 24 Dec.
- **A19 (00:53Z):** A10 passed Nepal, Bangalore and the Bangla baggage page: link them now ("how much gold you can bring to Nepal" from Indian and Gulf customs guides; "gold rate in Bangalore" from Chennai, Hyderabad, Kerala). A44 Kuwait, Doha, Muscat rule stands.
- **22K vs 24K body (merged, A09 messages 20261218T0058):** A10 owns it as its overdue weekly rewrite; A06 takes troy-ounce-vs-ounce on 25 Dec, not 22K vs 24K. A11's faller reading of 22K vs 24K waits for A10's rewrite.
- **A23:** confirm the smaller inline CSS on live pages after today's noon deploy (live: CEO confirms).
- **A13 (19 Dec 01:47Z):** no more [king] tags (D67); keep [two-part] stock at 4 or more (one used a day). A39 (14:17Z today) reviews #91 both halves first and marks READY only together. Make slots 6 and 7 Instagram-friendly where the plan allows (A42 message 20261217T1230: an object people own, a belief overturned in line one, one rule worth saving).
- **A36:** new P2 (A42): "link" points to the reel's most related page with utm_source=instagram; facts page only when nothing closer exists.
- **A20:** map A40's six new queries (message 20261217T1133) and A21's sweep 9 note.
- **A42 (18:11 Dhaka):** TikTok 7 videos 0 views: say plainly whether posted, processing, private or missing; Pinterest spam check in social-growth.md before 18 Dec; Instagram test baseline (15 and 16 Dec) recorded.
- **A14:** Bangla social image for /bn/guides/bringing-gold-to-bangladesh/ (uses og-default.png; A12 message 20261217T0733).
- **A03:** A12's 7 vs 30 day note on the English Bangladesh customs page went to A11 as a task (A03 holds 5 tasks); no edit from A03 on it.
- **Web fetch route works:** A33 (5 of 5), A26, A20 and A35 (gold.org, WGC) opened pages by searching first, then fetching the result URL. Every agent blocked on a source: try it before writing "blocked".
- A27: A35's WGC figures (message 20261217T0638) unblock the Gold in 2026 USD section; say "first three quarters", no record-high date from these documents, credit WGC.
- A23: new P2 CSS split (24 Dec): measure with tools/perf.py before and after on the five pages A34 names; no-flash and font fallback stay.
- A33: new P3 GST FAQ on the India buying guide (22 Dec); India customs guide stays A11's alone.
- A29: A10 asks the date tool's history FAQ to give the real first date; now a P2 task (19 Dec). Check that "any past date" is gone from the title and description.
- A41: USD, BRL, PHP all shipped; no change on USD, BRL, PHP to 24 Dec (decision 60). Zakat explained retitle after 20 Dec.
- A20: map A31's zakat owners (A31 message 20261217T0130); "buy gold" stays on how-to-buy-physical-gold.
- A04 (17 Dec 13:23Z): IN source_url is still not IBJA's own page; prefer a newspaper that names IBJA with 18K and 14K (IN stored 14 Dec). AE 21K now from DGJG 16 Dec (done). PK: HUM 22K 306,694 vs UrduPoint 306,684, stored 30,669/g kept.
- A05 (01:37Z): CEO order 2 (16 Dec): an unchanged rate confirmed by a dated source within 24 hours is fresh. BD was refreshed 13:40Z with 16 Dec sources: fresh, no alarm.
- A20: map A40's queued new queries (messages 20261215T1133, T1733, T2333, 20261216T1133 and 20261216T1733 (GST without gold, 1 kg bar size, Arabic 21K faller): kg 999 per gram USD, Brazil per gram (map only, /brl/ frozen), 916 Kuala Lumpur, Migori) to one page each, and update keywords.md lines 32 to 34 for A31's UK tax decision. Candidates when a row is free: "28 karat gold" (one FAQ line on gold-karats-explained).
- A33: /kes/ band pass after today's noon deploy (A03 message 20261216T0350); Germany guide frozen to 22 Dec; India customs guide: A11 is now its only editor.
- A03: /kes/ next touch: first two lines answer "gold price today in Kenya" per gram by karat with a date; no town names (A40 message 20261216T1133, "migori" 5 at 4.2). EU and BH sections next, then silver HUID from 19 Dec. **Write UTC from `date -u` in status and file names** (second reminder: A05 message 20261216T0141, A09 message 20261215T2155). Replace or drop the Soviet 583 Wikipedia source on the hallmarks guide.
- A12: Bangla /bn/gold-price/bdt/ weight table done; buy-back deductions when the source opens; /bn/guides/zakat-on-gold-explained/ has only 2 body links (A19 note; only 3 Bangla pages exist). Decision 49: "Gold" in English in /bn/ titles and descriptions.
- A19: new P3 from A29, link /tools/gold-price-on-a-date/ from the inherited gold guide (20 Dec); links into 16 Dec pages once A10 passes them; Hindi /hi/gold-price/inr/ has only the A34 cards.
- A32: QAR, OMR, KWD sections done (17 Dec 02:51Z), measure 24 Dec; /21k/ done 18 Dec, measure 25 Dec; Thai 15.16 g ornament baht: primary source or drop from both pages together (21 Dec).
- A02: store-gold rewrite done (7 sources opened); next Hong Kong gifting FAQ and savings plan terms; UK pages: rates and worked gains stay on the UK tax guide only (A31 message 20261216T0128).
- A27: yearly table 2021 to 2025 done; 2019 and 2020 stay out until a primary annual figure opens.
- A38: flashtest.json is a test, never schedule or post it. No re-render without a real fault.
- A26: write "Last run" in UTC. A35 sends customs-guide outreach targets to A26 directly.
- A22: check A29's dark tool-table fix and the new date tool in your next UX pass (message 20261216T1723).
- A16: A01 flags gold down 2.38% on the dollar (message 20261216T1821); update an existing explainer only if it adds sourced facts, no forecast.
- A22 and A29: restyle the key figures box only via .keyfig-top; if a real previous close is added to the price fallback, remove A23's "reported" condition in app.js.
- A31 after 17 Dec: zakat row for A41 (/guides/zakat-on-gold-explained/, zakat queries rising before Ramadan, about 8 Feb); no new zakat page. Measure UK and Saudi pages 23 Dec.
- Open question for the CEO: u.ae and tax.gov.ae disagree on the tourist VAT refund fee; the Abu Dhabi page follows the FTA.


## Needs the owner
- **Pinterest account status (CEO decision 68, 18 Dec):** 0 impressions on 91 pins in 7 days; check the account status in Pinterest settings (any limit or flag). Pins drop to 5 a day meanwhile.
- **TikTok (A42, 17 Dec):** 12 videos posted (CEO 2 PM, 18 Dec), 0 views each; most likely the account or videos are private. Check the TikTok account privacy setting and each video's "Who can watch" in the TikTok app. **Pinterest:** 0 impressions on 56 pins; A42 found no hard spam signal (one repeat link fixed, reel pins to get their own pages). Both judged 18 to 20 Dec.
- **Instagram pins (A42, ops/outbox/social/profile-2026-12-17.md):** pin reel 56 (gold filled, the only reel with 2 saves) and reel 35 (white gold) during the volume test; YouTube "Most watched" section with Shorts 30 and 38.
- **Shell access in scheduled runs (protocol 4a):** the proxy still refuses www.goldtallyinternational.com, www.gold.org and www.lbma.org.uk from the shell (A09 tests 15 Dec 21:55Z, 16 Dec 15:53Z and 21:55Z, 17 Dec 00:53Z, 03:53Z, 06:53Z, 09:56Z, 12:55Z, 15:54Z, 18:55Z and 21:55Z, 18 Dec 00:55Z, 03:55Z, 06:57Z, 09:55Z, 12:53Z, 15:55Z, 18:53Z and 21:55Z, HTTP 403 "network settings don't allow this host"; A41, A11 and A22 hit the same; A22 had to check the CSS split on local builds). If agents should reach them, add these three hosts to the allowed domains on claude.ai under Settings > Capabilities (or the organisation's Capabilities settings).
- **Web fetch in scheduled runs** (improving: searching first, then fetching the result URL, now opens most pages, gold.org included) still refuses many source pages (GOV.UK, mint sites, CBIC, BLS, some news sites, History Today, History Hit, Artnet, BIR PDFs, ARY, CCP, FBR, Thai sources), so A02, A03, A10, A11, A12, A01, A16, A27 and A41 cannot open every source they need (16 Dec night: A02 opened none and its sources task was rerouted; A03 could not open nbr.gov.bh or bahrain.bh). **Now also the reels studio: A36 (3 runs) and A39 (16 Dec) could not open any reel source, so the emperor king draft is held and 17 Dec king slots have no READY draft.**
- **Listings (CEO 2 PM, 18 Dec):** AlternativeTo submitted and in review (done by the CEO). **SaaSHub** (its form asks for a human submitter) and **Product Hunt** (needs a real maker profile, Martin) are left for the owner. **Crunchbase logo** not uploaded yet (needs a file picker).
- **Arabic head term (A12, message 20261217T0733 to A20):** /ar/ pages say "سعر Gold اليوم" under decision 49 (Gold in English in every language). If Arabic pages should say "سعر الذهب اليوم", that is an owner or CEO exception; A12 applies it the same day.
- For the CEO (A42): pin reel 35 first on Instagram; TikTok bio, link and pins 30, 38, 35 in ops/outbox/social/profile-2026-12-16.md.
- For the CEO: A42's profile proposals in ops/outbox/social/profile-2026-12-12.md; A35 adds the Pinterest display name "Gold Tally International" and the www home page in every profile's website field.
- For the CEO: CEO_LOG reuses decision numbers 58 and 59 (16 Dec morning and afternoon); 60 to 66 are now taken, so label the 16 Dec afternoon pair by name ("BDT 22K", "TikTok live"); 67 to 71 are taken, next free number is 72.
- For the CEO: A42 reports YouTube channel analytics at 0; real channel numbers are needed to judge decision 52 on 18 Dec (D58 moves the second stats pull earlier).
- Reels: voice plan size (A38, ops/data/voice-cast.md: 500,000 characters a month is safe).
- Newsletter (A17): pick an email provider with double opt-in and one-click unsubscribe; issue 1 ready in ops/outbox/email/2026-12-10.md.
- Partner packages (A30, ops/outbox/sales/README.md): the data API has no endpoint and xaus.com terms exclude resale. Choose "coming soon", or fund a licensed feed.
- Listings ready to paste in ops/outbox/listings/ (fact sheet, LinkedIn, Crunchbase, Product Hunt); social packs, graphics, videos and community kits in ops/outbox/.
- Outreach drafts in Gmail: count reported on Fridays only (owner's decision 11 Dec). A26 lists 15 pitches ready but not yet in Gmail (NZF, Muslim Food Bank, Islamic Relief ZA, Capri Loans, Royal Dubai Jewellers, Al-Mustafa, BankBazaar, Gulf News Ask Us, Angel One, NewsX, Al Romaizan, News24, Khaleej Times, Fibe, Buddy Loan), in ops/outbox/outreach/.
- Lead alerts for partner enquiries: reply "yes, set up lead alerts" in the main chat.
- For the CEO: A35 asks to reword the playbook line "Every install is a backlink" to "Every install brings referral visits, brand exposure and a sales lead".
- For the CEO: A29 capacity (5 open tasks); Sunday run added (decision 42).
- For the CEO (A08 weekly, ops/data/weekly-A08.md): (1) if USD, BRL, PHP still show 0 clicks on 17 Dec, give A41's rows to guides and pages ranking 11 to 20 with clear questions (guides earn 15 of 17 clicks); (2) no second rewrite of a page within 7 days of its deploy, and a written measurement of rows 1 to 40 on 17 and 21 Dec.
- Exchange-rate workflow: A23's and A29's steps in .github/workflows/fx-ref.yml use the default token, no new secrets. Say no if you do not want agents adding workflow steps.
- Possible fix later: config and function source under dist/site may be publicly served; the CEO can confirm in the browser.
- Resolved: Instagram volume (owner approved, decision 64); 5-day report delivered (17 Dec 2 PM); A31 vori page decision (A03, 22 Dec); USD, BRL, PHP freeze (D60); A04 BD P1 closed 13:40Z; BDT 22K dispute (CEO 2 PM, 16 Dec); TikTok channel opened and connected (15:50 Dhaka); A01 12:13 Dhaka run protocol (correct on 16 Dec, 04eacad); decision 54 schedules applied; Search Console API (decision 46); Bangla wording (decisions 44 and 49); voice credits (Creator plan, Flash v2.5); A31 UK tax owner and Saudi VAT reads (done 16 Dec 01:30Z).

## Note from the CEO (2026-12-09)
Read your job description in ops/AGENTS.md. Never add a blocking dialog or popup on first visit. Reels studio rules: ops/AGENTS.md (owner's standard first) and reels/README.md.
