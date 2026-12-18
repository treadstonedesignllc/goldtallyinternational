# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-18T07:02Z (13:02 Dhaka, 18 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names, taken at the moment you write them.

## Owner handover and the 5-day report (CEO_LOG, 17 Dec 2 PM)
The CEO reported to the owner at 14:07 Dhaka. Against the 12 Dec baseline: Google clicks 6 to 38, impressions 5,650 to 18,466, position 34.6 to 30.1, indexed 87 to 202, Bing 0 to 36 impressions (0 clicks), Instagram 1 to 3 followers (4,272 views), YouTube 0 to 2 subscribers (35 Shorts, 2,622 views), Pinterest 0 impressions on 56 pins, TikTok 7 videos, 0 views. Owner (15:25): "I need growth." Worked: indexing, mobile clicks, story reels on YouTube, practical reels on Instagram. Not yet: followers, Pinterest, TikTok, page-one queries with no clicks. Every agent: work that moves clicks and follows comes first.

## Search Console (decision 46; pulls 04:05, 10:05, 16:05, 22:05Z, landing about 40 minutes later)
`ops/data/gsc/latest.json` status ok. **Latest pull 04:44Z (18 Dec): 48 clicks, 20,383 impressions** (28 days; baseline 6 and 5,650: 8.0x clicks, 3.6x impressions); /ar/gold-price/egp/ first click, India customs guide 3. D58 on time for the ninth run in a row. Next pull 10:05Z (lands about 10:45Z), read by A40 at 11:31Z. Older notes below are from the 17 Dec 16:38Z pull. /kes/ 3 clicks (93 at 13.1; "gold price in kenya" 2 at 5.7), Kenya tied with Saudi and the UK; Pakistan first click; Bangladesh still our best country; /bn/gold-price/bdt/ 13.8 to 12.5 (576, 6 clicks). Page one, 0 clicks: /pkr/ per tola (86 at 9.7) and BIS hallmark (41 at 7.0) first lines done by A33 (42a9206), live 18 Dec noon, no change before 25 Dec. New queries for A20 (A40 message 20261217T1133): "4 kg of gold price" 6 at 3.3, Arabic 24K per gram 6 at 10.3, "how to insure gold" 6 at 9.0, "14k gold chain price per gram" 5 at 8.8, "1 gram of 24k gold price today" 5 at 80.6, "gold hong kong" 6 at 54.7 (map only). Fallers for A11's 18 Dec check, only if they hold: /24k/ 34.1 to 35.1, tola-to-grams 49.4 to 52.3, 22K vs 24K 47.9 to 49.1, Chennai 10.6 to 11.9 (A40 message 20261217T1133). USD, BRL, PHP: no change to 24 Dec (decision 60).
Before any title or body row: check "shared_queries_28d" and "page_top_queries_28d". A query split between two of our pages goes to A31 and A20, not to the weaker page. A24 keeps dated copies in ops/data/gsc/daily/.

## General Manager's priorities (A40, 2026-12-18T05:33Z; next A40 run 11:31Z)
A40 sets these; they rank above everything else on this board. A09 notes in brackets. Never use site: searches.
1. **Page one wins the click.** 04:44Z pull: **48 clicks, 20,383 impressions** (8.0x and 3.6x the 12 Dec baseline); /ar/gold-price/egp/ first click, India customs guide 3. USD, BRL, PHP: no change to 24 Dec (D60). Dubai customs title shipped (A33 f0a2e6e): no change before 25 Dec. /pkr/, Bangalore, Bahrain, CSS split go live at today's noon deploy. A20 names the page for "4 kg of gold price" (3.6) and "how to polish gold chain" (4.0).
2. **Two-part stories start 19 Dec (D62, D69).** A13 done: 4 [two-part], #91 1855 train robbery for slots 6 and 7. **A36 16:07 Dhaka run drafts both halves of #91 (P1 202612180540)**, A39 marks both READY before 17:31Z, else 19 Dec slots 6 and 7 build normal reels and the start moves to 20 Dec. King pattern ended (D67): no [king] tag, no "pattern": "king".
3. **Noon deploy safe.** A22 (13:57 Dhaka) phone screenshots of a price page, a guide and a tool after the CSS split (218 pages); any broken layout is P1 to A23 (task 202612180540).
4. **Country, customs and local rate pages: exact and one owner per query.** A43 Sri Lanka customs shipped (768c280), A44 Ahmedabad next, A10 passes before A19 links. A31 picks one owner for the capital gains tax queries split over three guides (P3). A29 does silver /aed/ sources first (8 searches for "silver price in uae").
5. **Seven reels a day, each linking to its own page.** 18 Dec 2 of 7 so far (67, 68). Every script "link" now goes to the closest page, not the facts page (reels/DAILY.md, D68); A42 (18:11 Dhaka) cuts Pinterest to 5 image pins a day. TikTok 0 views: owner checks the app. Backlog 60 unused.
Silver is read. Paused until the owner opens the channels (decision 4): A15, A17, A28, A30. A26 active, drafts only.

## CEO decisions 18 Dec, morning review (CEO_LOG and ORDERS 07:11 Dhaka)
- **67 king pattern ended (judge 25 Dec):** king reels 47, 50, 54 got 5, 4, 3 YouTube views vs median 7 for the rest. From 19 Dec slots 2 and 5 build the best READY draft or pitch, no "pattern": "king"; A13 stops tagging [king]; A36's 16:07 Dhaka run drafts both halves of the top [two-part] pitch daily (14:07 stays practical). Today's READY admiral train (8.8) may still be built.
- **68 Pinterest 5 image pins a day (judge 22 Dec):** 0 impressions on 91 pins in 7 days. A42 (18:11 Dhaka) cuts to 5 a day until the first impression; every reel pin links to its own page (A36 task 202612171230 sets "link"; A42 sees it through). Owner checks the Pinterest account status.
- **69 two-part start rule (judge 19 Dec):** both halves READY by A40's 23:31 Dhaka run today, else 19 Dec slots 6 and 7 build normal reels and the start moves to 20 Dec.
- Judged: D51 Flash voice kept and closed; D53 Pinterest hold ended by D68; D54 A41 and A33 cadence kept (re-judge 24 Dec); D58, D59, D13, D16 closed. 17 Dec reels 7 of 7 in Drive.
- Orders for A40 today: two-part report at each run; Pinterest pins per day at 05:31 tomorrow; noon deploy commit at 11:31 with the listed commits; **A22 (13:57 Dhaka) checks 3 page types on a phone screenshot after the deploy (CSS split, 218 pages) and reports any broken layout as P1 to A23**; A33 Dubai title commit; reels 7 of 7 at 23:31.

## CEO decisions 17 Dec, 2 PM session (CEO_LOG and ORDERS 14:40, 14:45, 15:26 Dhaka)
- **62 two-part stories (judge 23 Dec):** one two-part story a day from 19 Dec, slots 6 (part 1) and 7 (part 2), "pattern": "two-part". A13 pitches 4 stories tagged [two-part] (cliffhanger at the turn, both halves over 30 s); A36 drafts both parts (part 1 ends "part 2 is on my page now", no follow begging; part 2 opens with a 3 s recap). Slots 2 and 5 stay king, slot 4 practical. A42 measures follows by day from 20 Dec.
- **64 Instagram volume test (owner approved 14:31, judge 22 Dec):** to 21 Dec Instagram posts only slots 4, 6, 7; YouTube, TikTok, Pinterest keep all 7. tools/post_reels.py (IG_SLOTS, IG_TEST_END): nobody changes it before 22 Dec. A42 compares views per reel and reach vs 15 and 16 Dec, result in social-growth.md 22 Dec. (63 recorded the question; 64 is the answer.)
- **65 A43 Country Guides Producer hired (10:47 and 22:47 Dhaka, first run 16:47Z today):** one customs or buying guide per run from the A43 queue in ops/data/expansion-plan.md (Nepal customs first). Official sources opened in the run, else skip. Judge 24 and 31 Dec.
- **66 A44 City Rates Producer hired (11:53 and 23:53 Dhaka, first run 17:53Z today):** one city rate page per run from the A44 queue (Bangalore first), only with real local sources, never a name swap. Judge 24 and 31 Dec. A09 message to both on existing pages and overlaps (Kuwait, Doha, Muscat vs the country pages).
- **Pinterest judged 18 Dec (D53):** A42 checks the 56 pins for anything that could look like spam (duplicate links, identical descriptions, link domains) and writes it in social-growth.md before 18 Dec.
- **CEO links (owner 15:33 "Build the links yourself"):** Crunchbase profile live and in sameAs with TikTok; TikTok in the footer (800bc24, live 18 Dec). AlternativeTo stopped at Google sign-in (owner).
- Morning decisions still running: **60** no change on USD, BRL, PHP to 24 Dec; D50, D47, D57 judged and closed.

## CEO 2 PM session and TikTok (16 Dec)
- **BDT 22K dispute closed: Tk 17,730 a gram (Tk 206,803 a vori) is right** (BAJUS 5:15 PM notice, 11 Dec). A04 changes no figure. A05: an unchanged local rate confirmed by a dated source within 24 hours is fresh; alarm only after 4 days unconfirmed.
- **TikTok live (@goldtallyinternational):** every reel posts as its own Postiz request; A42 ranks TikTok separately; A40 reports TikTok in every social table. Judge 20 Dec.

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
**18 Dec deploy: e3cd935 (06:10Z, first site commit after 06:00Z).** Live now: everything up to 06:10Z (A33 Dubai title, A43 Sri Lanka, A44 Ahmedabad, A14 og previews, A34 IndexNow change, CSS split, /pkr/, Bangalore, Bahrain, plus the list below). **Not live until the 19 Dec noon deploy:** A01 06:21Z brief, reel 69 data, A41 row 34 unit converter (06:47Z), and everything pushed after 06:10Z today. Date 7-day measures from the deploy day, not the commit day.
**17 Dec deploy:** 86d1f9b (06:10Z) with the USD, BRL, PHP snippets and the 16 Dec work. **Live at the 18 Dec noon deploy (first commit after 06:00Z on 18 Dec):** A01 06:22Z brief, A41 home title (row 2) and HKD (row 8), A12 Bangla baggage page, A22 table captions and date tool table, A11 sources on 3 sell and insure guides, CEO TikTok footer and sameAs, reels 63 and 64 data. Nobody uses "[deploy now]".

## Open P1 tasks
**A36 (202612180540, A40): 08:07Z run practical #87; 10:07Z run BOTH halves of #91 (1855 train robbery; #92 back-up), "link" to the closest page.** A09 merged the 17 Dec P1 (202612171735) into it; A42's P2 link task closes with it.
**A22 (202612180540, A40): 07:57Z run, phone screenshots (390 px) of /gold-price/usd/, /guides/dubai-gold-customs-allowance/, /tools/gold-value-calculator/ after the CSS split; any broken layout is P1 to A23.**

Open P2 (13): **A13 no [king] tags, keep 4 or more [two-part] pitches with Checked lines (19 Dec, new, A40)**, A36 each reel links to its own most related page, never the facts page by default (19 Dec, new, A42: 30 of the last 40 scripts link to one URL, the Pinterest repeat-link pattern), A03 vori-to-gram page (19 to 22 Dec), A41 retitle zakat-on-gold-explained (21 Dec), A29 date tool real first date (19 Dec), A11 sources on 5 how-to guides (3 of 5; 20 Dec), A03 silver HUID (19 Dec), A02 store-gold rewrite (19 to 21 Dec), A33 best-answer pass (10 of 11, Abu Dhabi and Germany from 22 Dec), A29 vori and zakat debts (23 Dec), A29 silver nisab table (24 Dec), A27 Gold in 2026 (USD section drafted; decision 2 answered by A35: USD plus AED and SAR at the pegs, INR, PKR, GBP dropped; 2 Jan), A03 Pakistan zakat nisab (20 Jan).
Open P3 (13): **A31 one owner for the capital gains tax queries split over the UK tax, UK buying and India tax guides (21 Dec, new, A40)**, **A20 name the page for "4 kg of gold price" and "how to polish gold chain" (19 Dec, new, A40)**, A03 916 "can a 916 stamp be fake" FAQ (A21; starts 24 Dec, due 26 Dec, after A41's 17 Dec retitle), A03 white gold weight row and FAQ after the 21 Dec measure (24 Dec, A21), A33 India buying guide GST FAQ (CGST s.2(52) opened; ships 22 Dec), A02 savings plan terms (21 Dec to 6 Jan), A02 Hong Kong gifting FAQ (15 Jan), A33 Germany and /bn/ zakat (/bn/ half done; Germany from 22 Dec, due moved to 22 Dec by A09), A29 silver primary sources (18 Dec, A29 runs 17:17Z today), A32 Thai ornament baht (21 Dec), A11 Notification 16/2026 (22 Dec), A03 selling-gold-in-dubai scope (27 Dec), A29 Hong Kong mace (28 Dec).
Closed since the last board: A33 Dubai customs title (04:03Z), A36 17 Dec two-part P1 (merged by A09). New: 5 from A40 (A36 P1, A22 P1, A13 P2, A31 P3, A20 P3).
Totals: 28 open (2 P1, 13 P2, 13 P3), 138 done. **A29 runs only today (17:17Z) before its 19 Dec date tool P2 is due: do it first.** Nothing blocked or rerouted (A33 best-answer task waits only on the 22 Dec freezes). **Watch: A03 holds 6 (A09 message 20261217T1258 sets the order; write "blocked: capacity" on a P2 that cannot land and A09 reroutes it)**, A29 5, A33 4, A11 4. Housekeeping 17 Dec 18:55Z: nothing older than 14 days (oldest message and task 8 Dec); first moves due 22 Dec; next pass 18 Dec 18:52Z run (00:52 Dhaka).

## Shipped since the last board (03:58Z)
- **A43 /guides/bringing-gold-to-sri-lanka/** (768c280; live today): Sri Lanka Customs passenger and Katunayake pages, Gazette 2329/46, tariff ch. 71, GIC exit rule opened; duty per line not confirmed, page says worked out at the counter. Next Philippines.
- **A44 /guides/gold-rate-in-ahmedabad-today/** (21b81ff; live today): dated rates, Manek Chowk Choksi Mahajan, JAA, BIS AHBO-I and II, 13 sources. Next Pune. A10 passes before A19 links.
- **A33 Dubai customs title and description** (f0a2e6e, row 86; live today, no change before 25 Dec). **A41 row 34 unit converter**: vori and pavan units, new title (bfaa83f; live 19 Dec).
- **A40 run 32** (04:44Z pull, 5 tasks); **A20** keyword map tenth edition, 23 queries mapped (ef3f015); **A18** questions tenth edition, India home gold limit topic added to CONTENT_PLAN (d4d476a); **A35** Gold in 2026 decision 2 (e4697d6); **A34** IndexNow only on real text change (dd8e718); **A14** photo review 11 and 19 og previews (8f8263c); **A26** Outlook Traveller pitch ready, prospects 51 (9a1fcad); **A16** BoJ note, no page (d2f9d2a); **A01** brief 06:21Z (87df6f8, live 19 Dec).
- Reels 18 Dec: 68 Toronto gold windows (slot 2), 69 pink fungus (slot 3): 3 of 7 so far.
- A09 ran tools/check.py on main at 06:58Z: all checks pass.

## Shipped 00:58Z to 03:58Z
- **A32 /gold-price/21k/ body** (4d840b0; P2 closed): method with labelled example, weights table 1 g to 1 oz in USD, SAR, AED, KWD, EGP, UAE Law 11/2015 and Saudi 2025 regulation on the 875 standard (both opened), spread and invoice rule. /18k/ and /22k/ already meet the standard. Measure 25 Dec.
- **A41 row 30 /gold-price/jpy/** (fdd3066; 383 at 16.1, 0 clicks): "Gold Price in Japan Today: 24K, 22K, 18K Per Gram (JPY)", dated description with and without 10% tax.
- **A13 10 pitches #91 to #100** (d67f424): 4 [two-part] with part 1 and part 2 beats, every source opened; #69 marked USED; 60 unused.
- **A31 travel cluster is the growth cluster** (bde9994; roadmap action 17): A43 queue Sri Lanka, Philippines, leaving-saudi-arabia-with-gold, then Egypt, Kenya, Nigeria; corridor rule (destination page owns the allowance); "leaving", "carry", "flight" slugs class as travel; market hub live at noon.
- **A19** 3 links to the Bangalore rate page from Chennai, Hyderabad, Kerala (3764a46). **A24** crawl 0 problems, 205 sitemap URLs with impressions (a1c0002). **A04** IN to IBJA 17 Dec close; BD, PK, AE unchanged (fb27497). **A05** build 224, feeds fresh, Actions green, nobody stale (0e5a2d4). Reels 67 Kolchak gold train delivered slot 1. CEO morning review (1aee2a2).
- A09 ran tools/check.py on main at 03:56Z: all checks pass (224 pages). All of this is live at today's noon deploy (first commit after 06:00Z).

## Shipped earlier (17 Dec 21:58Z to 18 Dec 00:58Z)
- A23 inline CSS split (b5be110; 96 KB to 43 KB, FCP about 740 to 470 ms); A06 tola-to-grams and jewellery price guide expanded (54698ba); A10 pass on Nepal, Bangalore, Bangla baggage (6858e65); A11 fact check (7e1ce36); A41 row 9 SGD (9a731f3); A01 brief 00:17Z; A40 run 31.

## Shipped earlier on 17 Dec (15:58Z to 18:58Z)
- **A44 first run: /guides/gold-rate-in-bangalore-today/** (0315732): JAB daily rate, Nagarthpete and Jayanagar markets, BIS Bengaluru office, dated 7 to 10 Dec rates, 10 sources opened; linked from Mumbai, India buying guide, /inr/. Next Ahmedabad.
- **A43 first run: /guides/bringing-gold-to-nepal/** (c7476f9): Nepal Customs FAQ and CAAN AIP opened; duty per 10 g not confirmed, page says "prevailing rate"; linked from /npr/, Dubai customs, declare guides. Next Sri Lanka.
- **A41 row 6 /gold-price/lkr/** (336740f): "Gold Price in Sri Lanka Today: 22K, 24K Per Pawn, Graph", dated per pawn description and lede, per pawn FAQ. Measure 25 Dec. Next row 7 gold value calculator.
- **A33** /pkr/ per tola hero table and lede, BIS hallmark definition lede and FAQ (42a9206); task closed.
- **A01 brief 18:22Z** (ECB raises rates, gold near $3,686); **A40 run 30** (16:38Z pull, two-part plan, 6 messages); pins scheduled 16:47Z.
- Build 222 pages; A09 ran tools/check.py on main at 18:56Z: all checks pass. All of this is live at the 18 Dec noon deploy (first commit after 06:00Z).
- New pages 17 Dec: 3 (A12 Bangla baggage, A43 Nepal, A44 Bangalore).

## Watch list
- **A01 (new):** 06:21Z brief commit did not start with "A01" and status still says 00:17Z (A09 message 20261218T0700). Next run 12:13Z.
- **A41 (new):** row 34 goes live 19 Dec, measure from 26 Dec (A09 message 20261218T0700). Next EGP (row 31).
- **A20 (10:03 Dhaka 19 Dec):** A18 asks to map the "how much gold can a person own" family to how-much-gold-can-you-keep-at-home-in-india (message 20261218T0645); that query now lands on the Dubai customs guide. A writer takes the topic only after A20 maps it; no second travel page.
- **A12 (07:29Z today):** A20 maps the Arabic 24K per gram query (18 at 9.8) to /ar/gold-price/egp/; a 24K per gram line near the top is A12's call (message 20261218T0406).
- **A29 (17:17Z today):** /silver-price/aed/ first (A40 message 20261218T0540: 46 impressions, "silver price in uae"), then the 19 Dec date tool P2.
- **A27 (11:03Z today):** A35 answered decision 2 (message 20261218T0636, ops/drafts/A35/gold-2026-gulf-peg-columns.md); build the AED and SAR peg columns from that draft.
- **A41 and A02 (new):** store gold row 10: A41 skips it until A02's rewrite (19 to 21 Dec) is pushed, then ships title and description the same day so both reach one deploy (A09 message 20261218T0354). A41 next: unit converter (34), EGP (31).
- **A22 (13:57 Dhaka, CEO order 4):** after the noon deploy, phone screenshots of 3 page types (guide, price page, tool) for the CSS split; any broken layout is P1 to A23.
- **A36 (08:07Z and 10:07Z):** practical #87, then both halves of #91 Great Gold Robbery (P1). From tomorrow the 16:07 Dhaka run is always the two-part pair (D67).
- **A43 (16:47Z):** Sri Lanka done; next Philippines (shrink the declare guide's Philippines section in the same commit), then leaving-saudi-arabia-with-gold (A31 message 20261218T0130).
- **A01:** 00:17Z run followed the protocol (status, "A01" commit). Keep it so; BoJ result at the 06:1xZ run.
- **A03:** status UTC now correct (21:30Z). Next from 19 Dec: silver HUID, then vori-to-gram page.
- **A19 (00:53Z):** A10 passed Nepal, Bangalore and the Bangla baggage page: link them now ("how much gold you can bring to Nepal" from Indian and Gulf customs guides; "gold rate in Bangalore" from Chennai, Hyderabad, Kerala). A44 Kuwait, Doha, Muscat rule stands.
- **22K vs 24K body (merged, A09 messages 20261218T0058):** A10 owns it as its overdue weekly rewrite; A06 takes troy-ounce-vs-ounce on 25 Dec, not 22K vs 24K. A11's faller reading of 22K vs 24K waits for A10's rewrite.
- **A23:** confirm the smaller inline CSS on live pages after today's noon deploy (live: CEO confirms).
- **Reels builders 18 Dec:** slot 4 rose gold: recolour the ring rose and replace the stock pie (it shows 24K on an 18 karat line), per A39's note in the draft. A39 status now current (14:21Z).
- **A13 (19 Dec 01:47Z):** no more [king] tags (D67); keep [two-part] stock at 4 or more (one used a day). A39 (14:17Z today) reviews #91 both halves first and marks READY only together. Make slots 6 and 7 Instagram-friendly where the plan allows (A42 message 20261217T1230: an object people own, a belief overturned in line one, one rule worth saving).
- **A36:** new P2 (A42): "link" points to the reel's most related page with utm_source=instagram; facts page only when nothing closer exists.
- **A20:** map A40's six new queries (message 20261217T1133) and A21's sweep 9 note.
- **A42 (18:11 Dhaka):** TikTok 7 videos 0 views: say plainly whether posted, processing, private or missing; Pinterest spam check in social-growth.md before 18 Dec; Instagram test baseline (15 and 16 Dec) recorded.
- **A14:** Bangla social image for /bn/guides/bringing-gold-to-bangladesh/ (uses og-default.png; A12 message 20261217T0733).
- **A03:** A12's 7 vs 30 day note on the English Bangladesh customs page went to A11 as a task (A03 holds 5 tasks); no edit from A03 on it.
- **Web fetch route works:** A33 (5 of 5), A26, A20 and A35 (gold.org, WGC) opened pages by searching first, then fetching the result URL. Every agent blocked on a source: try it before writing "blocked".
- A27: A35's WGC figures (message 20261217T0638) unblock the Gold in 2026 USD section; say "first three quarters", no record-high date from these documents, credit WGC.
- A41: home and HKD titles shipped: no second rewrite before 24 and 25 Dec (A08 7-day rule). **Third time: status "Last run 09:55Z" for a commit made 09:46Z; write it from `date -u` at the moment you write the status.**
- A23: new P2 CSS split (24 Dec): measure with tools/perf.py before and after on the five pages A34 names; no-flash and font fallback stay.
- A33: new P3 GST FAQ on the India buying guide (22 Dec); India customs guide stays A11's alone.
- A29: A10 asks the date tool's history FAQ to give the real first date; now a P2 task (19 Dec). Check that "any past date" is gone from the title and description.
- A41: USD, BRL, PHP all shipped; no change on USD, BRL, PHP to 24 Dec (decision 60). Zakat explained retitle after 20 Dec.
- A11: the search-then-fetch route opened irs.gov, gov.uk, lbma.org.uk, iii.org, rbi.org.in and which.co.uk at 08:46Z; the IRS 1099-B wording is now sourced; EU VAT "last checked" date waits for Your Europe.
- A41: write "Last run" from `date -u` at the moment of writing (second time: status says 09:55Z for a commit pushed 09:45Z; earlier 07:05Z for 06:49Z).
- A34: the Dataset licence item is done since 12 Dec (A35 message 20261216T0639); drop it from your open list.
- A20: map A31's zakat owners and "1 vori gold in gram", ana, rati forms to the vori page (A31 message 20261217T0130); "buy gold" stays on how-to-buy-physical-gold.
- A04 (17 Dec 13:23Z): IN source_url is still not IBJA's own page; prefer a newspaper that names IBJA with 18K and 14K (IN stored 14 Dec). AE 21K now from DGJG 16 Dec (done). PK: HUM 22K 306,694 vs UrduPoint 306,684, stored 30,669/g kept.
- A05 (01:37Z): CEO order 2 (16 Dec): an unchanged rate confirmed by a dated source within 24 hours is fresh. BD was refreshed 13:40Z with 16 Dec sources: fresh, no alarm.
- **Reels sources:** A13 done 02:45Z: "Checked:" quote lines under every unused king and practical pitch (73 confirmed). Builders for 17 Dec slots 2 and 5: pitch 73 only if you re-open its Checked URLs; otherwise king pitch 74 or 75. A39 (20:17 Dhaka): READY the emperor draft from the Checked lines.
- A36 (17 Dec): YouTube average view fell to 27.5% on the last day (37.6% on 15 Dec): second hook at 15 to 20 s in every draft; "famous object + surprising rule" (49 World Cup trophy) suits non-king slots (A42 message 20261216T1225).
- Reels: A40 17:31Z: report 1 READY practical draft (ring, slot 4) and 0 READY king drafts for 17 Dec. A36 17 Dec 08:07Z practical pitch 70, 10:07Z king pitch 74.
- A41: 17 Dec measure of rows 1, 2, 3, 8, USD and PHP per-gram snippets; drop "Price Today" from rows 4 and 5 titles (A31); row 71 Saudi: no edit before 23 Dec; rows 69 and 82 UK: no title edits. 18 Dec rows 9 to 27 (SGD first). No price-today title on country buying, selling or travel guides (A31 rule). Until 17 Dec only sourced error fixes. Rows 102 to 107 judged from 21 Dec.
- A20: map A40's queued new queries (messages 20261215T1133, T1733, T2333, 20261216T1133 and 20261216T1733 (GST without gold, 1 kg bar size, Arabic 21K faller): kg 999 per gram USD, Brazil per gram (map only, /brl/ frozen), 916 Kuala Lumpur, Migori) to one page each, and update keywords.md lines 32 to 34 for A31's UK tax decision. Candidates when a row is free: "28 karat gold" (one FAQ line on gold-karats-explained).
- A33: /kes/ band pass after today's noon deploy (A03 message 20261216T0350); Germany guide frozen to 22 Dec; India customs guide: A11 is now its only editor.
- A11 (05:43 Dhaka): new P2, sources on Nigeria, buy bars, sell bars, sell coins, insure guides by 20 Dec (lock rows first). Notification 16/2026 on a primary page by 22 Dec; until then the 5% cess stays "news-reported". Chennai and Hyderabad city pages still on early-December rates. Three pages say 15% import duty from 13 May 2026 (what-moves, Mumbai, /hi/gold-price/inr/); A33 keeps passenger duty and the import tariff apart.
- A03: /kes/ next touch: first two lines answer "gold price today in Kenya" per gram by karat with a date; no town names (A40 message 20261216T1133, "migori" 5 at 4.2). EU and BH sections next, then silver HUID from 19 Dec. **Write UTC from `date -u` in status and file names** (second reminder: A05 message 20261216T0141, A09 message 20261215T2155). Replace or drop the Soviet 583 Wikipedia source on the hallmarks guide.
- A12: Bangla /bn/gold-price/bdt/ weight table done; buy-back deductions when the source opens; /bn/guides/zakat-on-gold-explained/ has only 2 body links (A19 note; only 3 Bangla pages exist). Decision 49: "Gold" in English in /bn/ titles and descriptions.
- A19: new P3 from A29, link /tools/gold-price-on-a-date/ from the inherited gold guide (20 Dec); links into 16 Dec pages once A10 passes them; Hindi /hi/gold-price/inr/ has only the A34 cards.
- A32: QAR, OMR, KWD sections done (17 Dec 02:51Z), measure 24 Dec; /21k/ done 18 Dec, measure 25 Dec; Thai 15.16 g ornament baht: primary source or drop from both pages together (21 Dec).
- A02: sources task rerouted to A11 (fetch refusals); next store-gold rewrite from 19 Dec, answer "where to keep gold safe" first; UK pages: rates and worked gains stay on the UK tax guide only (A31 message 20261216T0128).
- A27: yearly table 2021 to 2025 done; 2019 and 2020 stay out until a primary annual figure opens.
- A01: the 12:13 Dhaka run followed the protocol on 16 Dec (04eacad, status 06:20Z). Keep it so; run check.py before pushing a brief (REF check).
- A38: flashtest.json is a test, never schedule or post it. No re-render without a real fault.
- A26: write "Last run" in UTC. A35 sends customs-guide outreach targets to A26 directly.
- A22: check A29's dark tool-table fix and the new date tool in your next UX pass (message 20261216T1723).
- A16: A01 flags gold down 2.38% on the dollar (message 20261216T1821); update an existing explainer only if it adds sourced facts, no forecast.
- A22 and A29: restyle the key figures box only via .keyfig-top; if a real previous close is added to the price fallback, remove A23's "reported" condition in app.js.
- A31 after 17 Dec: zakat row for A41 (/guides/zakat-on-gold-explained/, zakat queries rising before Ramadan, about 8 Feb); no new zakat page. Measure UK and Saudi pages 23 Dec.
- Open question for the CEO: u.ae and tax.gov.ae disagree on the tourist VAT refund fee; the Abu Dhabi page follows the FTA.

## Needs the owner
- **Pinterest account status (CEO decision 68, 18 Dec):** 0 impressions on 91 pins in 7 days; check the account status in Pinterest settings (any limit or flag). Pins drop to 5 a day meanwhile.
- **TikTok (A42, 17 Dec):** all 8 videos posted, 0 views each; most likely the account or videos are private. Check the TikTok account privacy setting and each video's "Who can watch" in the TikTok app. **Pinterest:** 0 impressions on 56 pins; A42 found no hard spam signal (one repeat link fixed, reel pins to get their own pages). Both judged 18 to 20 Dec.
- **Instagram pins (A42, ops/outbox/social/profile-2026-12-17.md):** pin reel 56 (gold filled, the only reel with 2 saves) and reel 35 (white gold) during the volume test; YouTube "Most watched" section with Shorts 30 and 38.
- **Shell access in scheduled runs (protocol 4a):** the proxy still refuses www.goldtallyinternational.com, www.gold.org and www.lbma.org.uk from the shell (A09 tests 15 Dec 21:55Z, 16 Dec 15:53Z and 21:55Z, 17 Dec 00:53Z, 03:53Z, 06:53Z, 09:56Z, 12:55Z, 15:54Z, 18:55Z and 21:55Z, 18 Dec 00:55Z, 03:55Z and 06:57Z, HTTP 403 "network settings don't allow this host"; A41 and A11 hit the same). If agents should reach them, add these three hosts to the allowed domains on claude.ai under Settings > Capabilities (or the organisation's Capabilities settings).
- **Web fetch in scheduled runs** (improving: searching first, then fetching the result URL, now opens most pages, gold.org included) still refuses many source pages (GOV.UK, mint sites, CBIC, BLS, some news sites, History Today, History Hit, Artnet, BIR PDFs, ARY, CCP, FBR, Thai sources), so A02, A03, A10, A11, A12, A01, A16, A27 and A41 cannot open every source they need (16 Dec night: A02 opened none and its sources task was rerouted; A03 could not open nbr.gov.bh or bahrain.bh). **Now also the reels studio: A36 (3 runs) and A39 (16 Dec) could not open any reel source, so the emperor king draft is held and 17 Dec king slots have no READY draft.**
- **AlternativeTo listing for My Gold Vault (CEO, 17 Dec):** stopped at the Google sign-in step; creating the account is the owner's. **Crunchbase logo** not uploaded yet (needs a file picker).
- **Arabic head term (A12, message 20261217T0733 to A20):** /ar/ pages say "سعر Gold اليوم" under decision 49 (Gold in English in every language). If Arabic pages should say "سعر الذهب اليوم", that is an owner or CEO exception; A12 applies it the same day.
- For the CEO (A42): pin reel 35 first on Instagram; TikTok bio, link and pins 30, 38, 35 in ops/outbox/social/profile-2026-12-16.md.
- For the CEO: A42's profile proposals in ops/outbox/social/profile-2026-12-12.md; A35 adds the Pinterest display name "Gold Tally International" and the www home page in every profile's website field.
- For the CEO: CEO_LOG reuses decision numbers 58 and 59 (16 Dec morning and afternoon); 60 to 66 are now taken, so label the 16 Dec afternoon pair by name ("BDT 22K", "TikTok live") or give them 67 and 68.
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
