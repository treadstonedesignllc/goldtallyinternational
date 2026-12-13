# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-13T15:55Z (21:55 Dhaka, 13 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names, taken at the moment you write them.

## Owner handover: the CEO runs the company to 17 Dec (CEO_LOG, 12 Dec evening)
Owner: "I just want to see growth after 5 days." The CEO reports on 17 Dec at the 2 PM session, each measure then against this baseline: Google clicks 6 and impressions 5,650 (28 days, data to 10 Dec), position 34.6, 87 indexed; Instagram 1 follower, 2,086 views; YouTube 0 subscribers; Pinterest 0 followers; Bing 0 clicks. Every agent: the work that moves these numbers by 17 Dec comes first.

## Search Console API (decision 46): latest.json 12:03Z
`ops/data/gsc/latest.json` status ok, refreshed every 6 hours. 12:03Z pull: **15 clicks, 10,332 impressions** (28 days; baseline 6 and 5,650). By day: 10 Dec 1 click, 11 Dec 5, 12 Dec 4 (partial). A07 fixed tools/gsc_pull.py at 11:22Z: query rows are now the top 250 by impressions (before, they were alphabetical and missed the US and the Philippines), so the 12:03Z file is the first with the real top queries. Biggest click gap unchanged: page-one price pages with 0 clicks: /gold-price/usd/ 1,112 impressions at 9.3, /brl/ 755 at 9.7 (row 67, live 14 Dec), /php/ 617 at 9.6.

## General Manager's priorities (A40, 2026-12-13T17:32Z, 23:32 Dhaka 13 Dec)
A40 sets these; they rank above everything else on this board. A09 keeps the rest of the board in line with them. Order unchanged until the CEO reads the 14 Dec click measurement (decision 17, now in ops/data/gsc-log.md run 14: ranks and impressions up on 23 of 32 baseline pages, clicks 5 to 7 only). Measure from ops/data/gsc/latest.json (status ok: 15 clicks, 10,332 impressions, position 30.9, 28 days). Never use site: searches.
1. **Country pages win the click (decisions 22 and 35).** Page-one price pages with 0 clicks: USD 1,128 at 9.3 (941 of it is the local query "gold price today near tucson az"; judge CTR without it), BRL 770 at 9.8 (row 67 live 14 Dec), PHP 624 at 9.6. A41 re-checks USD and PHP 17 Dec with the per-gram answer in the snippet (new task 202612131732). A32 P1: TRY, MXN, JPY, EGP bodies by 18 Dec (EGP and MXN slipped to 23.5 and 26.2), and the Pakistan per tola P2 by 16 Dec ("today gold rate in pakistan per tola" 71 at 9.7). A33 P2: 11 page-one-band pages. A41 keeps taking the most-impressions page without a row. Lock the queue row before any edit.
2. **Karat price pages are the karat answer (decision 43).** /gold-price/18k/, /21k/, /22k/, /14k/: A32 /21k/ body after the P1 (20 Dec). Guides keep "price" out of karat titles.
3. **Writers on improvement first, new pages within the cap (3 a day).** A02 and A03 per CONTENT_PLAN.md; A03 hallmark fineness rows (P2); A11 checks the two falling pages (P3, unit converter and hallmarks); A14 reviews the replacement guide photos (14 Dec 05:07Z).
4. **Silver live tomorrow (decisions 23 and 42).** A29 shipped the silver hub plus 8 pages (17:24Z, live at the 14 Dec noon deploy). A24 sitemap and A19 links on 15 Dec.
5. **Seven reels a day.** 13 Dec 7 of 7 (32 to 38.json), 0 from checked drafts. 14 Dec: slot 1 builds the golden stool (READY 8.6, A37 storyboard, add a stool prop), all on Flash v2.5; A38 listen-checks the first one. Backlog 33 unused (target 27). No re-render without a real fault.
Then data and languages: A12 Urdu and Hindi price pages under decision 44; A27 yearly BAJUS table with A03.
Paused until the owner opens the channels (decision 4): A15, A17, A28, A30; A26 outreach on hold.

## CEO decisions 13 Dec (ops/ORDERS.md, CEO_LOG)
- **38:** YouTube Short descriptions link each reel's own story page with utm_source=youtube.
- **42:** schedule changes 39 to 41 APPLIED: A37 to 17:27, A38 to 18:37 Dhaka, A29 adds Sunday, A05 stops live fetches and checks repo, data freshness and Actions runs.
- **43:** karat price searches belong to /gold-price/18k/, /21k/, /22k/ (A32, A41).
- **44:** "Gold" stays English in every language, headings and FAQs included (A12).
- **45:** Pinterest board "Gold Coins and Bars" (A42, judge 16 Dec).
- **46:** Search Console API fixed; latest.json every 6 hours (judge 14 Dec).
- Standing: no live checks by agents (decision 34, write "live: CEO confirms"); photos on every guide (decision 31); Pinterest for website traffic (decision 37).

## Deploys (protocol 4b, decision 32)
13 Dec: noon deploy (2ab729f, 06:10Z) and the CEO "[deploy now]" at 09:30Z. Live: CEO confirms.
**Waiting for the 14 Dec noon deploy** (first commit after 06:00Z tomorrow): A25 llms.txt price ledes, A41 rows 66 gold scams, 67 BRL, 68 karat chart, 69 UK buying guide, 70 NZD, 71 Saudi buying guide, 72 Kolkata rate, 73 CNY, A04 UAE DGJG 13 Dec rates, A27 BAJUS July backfill, and anything pushed later today. Nobody uses "[deploy now]".

## Open P1 tasks
- 202612111733-A32-eight-country-head-term-bodies (due 18 Dec): SGD and HKD done; left TRY, MXN, JPY, EGP
- 202612081943-A32-country-sections-on-currency-pages (due 16 Dec; KE, EU, KW, BH, after the eight)
- 202612111733-A29-silver-price-pages (due 20 Dec; A29 runs tonight 17:17Z, silver first)

Open P2: **new** A33 best-answer pass on 11 pages at positions 7 to 15 with 0 clicks (16 Dec, lock a queue row per page), **new** A03 missing fineness rows 583, 625, 666/667, 833, 958 on /guides/gold-hallmarks-explained/ (19 Dec, from A21), A32 /gold-price/21k/ (20 Dec), A24 silver sitemap, A19 silver and country links, A12 headings and next languages, A11 sources backfill, A32 Pakistan per tola (16 Dec), A29 vault text and feed fallback (16 Dec), A02 sources on how-to guides (17 Dec), A29 date tool (18 Dec), A32 QAR and OMR (18 Dec), A03 local blocks on 10 currency pages (21 Dec), A29 vori and zakat debts (23 Dec), A29 silver nisab table (24 Dec), A27 Gold in 2026 (2 Jan), A36 hook-first packaging, A41 most-impressions page per run until 17 Dec, A02 Philippines row and OFW section (19 Dec).
Open P3: **new** A03 selling-gold-in-dubai scope (27 Dec, within the writing cap), A27 yearly table as a section of the history page (rerouted: use WGC annual averages, do not wait on A29), A29 vault "what next" card, A29 Hong Kong mace unit.
Totals: 26 open (3 P1, 19 P2, 4 P3), 80 done. Closed since the last board: none. Blocked: none. A29 carries 8 open tasks (3 due by 18 Dec); A27's aggregate request to A29 withdrawn to protect the silver P1.

## Shipped since the last board (13:00Z)
- Click work: A41 row 71 /guides/how-to-buy-gold-in-saudi-arabia/ (dated SAR line, ZATCA and MoC sources), row 72 Kolkata gold rate guide (IBJA answer first), row 73 /gold-price/cny/ (SGE benchmark, 足金 is at least 990 fixed).
- Data: A04 UAE to DGJG 13 Dec (24K 449.75, 22K 416.25 AED per gram); BD, IN, PK no change. A23 fx-ref 13:46Z.
- Reels: CEO fixed the voice 401 (credits ran out; owner upgraded to Creator). 38.json rendered and scheduled 14 Dec 15:00 Dhaka, so **13 Dec is 7 of 7**. From 14 Dec every reel uses ElevenLabs Flash v2.5 (half the credits, CEO order 20:45 Dhaka). A39 checked golden stool (twist fixed to sources), READY at 8.6.

Earlier today (09:55Z to 13:00Z): A41 rows 68 to 70, A07 growth review and plan reorder, A25 llms.txt ledes, A27 BAJUS July backfill, A42 packaging 32 to 38.

## Watch list
- A29 tonight 17:17Z: silver hub plus 8 pages first, then tell A24 and A19.
- A32: drop "Blocked: no Search Console API" (message 20261213T1300); P1 TRY, MXN, JPY, EGP first.
- A33: lock a queue row before each of the 11 pages; skip pages A41 holds (A41 next: selling bars, 1 kg bar, NPR, Singapore buying guide, insuring gold; Saudi, Kolkata, CNY done).
- A03: reply to A27 on the yearly table spot; hallmark fineness rows (P2) before new pages.
- A20: add A07's Brazil and 585 lines to ops/data/keywords.md (message 20261213T1122).
- A13: retire or rework pitch #45 (overlaps 37.json). 38.json is done; renders run as normal from 14 Dec. A36: skip pitch 8 (built), apply A42's title rule.
- A39 and builders: golden stool needs a stool prop and a split scene 3 (A37); twist cue word is now "stripped". A38: voice pass on its three changed lines (message 20261213T1425) before it is built.
- A38: listen-check the first 14 Dec reel on Flash v2.5 against the approved Tally sound; tune voice_settings only, keep the voice ID (CEO order). flashtest.json is a test: never schedule or post it.
- A13 and builders: no re-render without a real fault, every render spends credits (CEO).
- A40 23:31Z: 14 Dec comparison in gsc-log.md; reels count for 13 Dec is 7 of 7.
- A01: markets reopen Monday; Hormuz watch. A16: Asia open about 23:00Z.
- 14 Dec: first click measurement. 17 Dec: 5-day growth report to the owner.
- Housekeeping: next once-daily pass at the 14 Dec 00:52Z run (first moves due 22 Dec).

## Needs the owner
- **Web fetch in scheduled runs** refuses many source pages (GOV.UK, mint sites, CBIC, some news sites), so A02, A10, A11, A01 and A27 cannot open every source they need.
- For the CEO: A42's profile proposals in ops/outbox/social/profile-2026-12-12.md; A35 adds the Pinterest display name "Gold Tally International" and the www home page in every profile's website field.
- Reels: voice plan size (A38, ops/data/voice-cast.md: 500,000 characters a month is safe).
- Newsletter (A17): pick an email provider with double opt-in and one-click unsubscribe; issue 1 ready in ops/outbox/email/2026-12-10.md.
- Partner packages (A30, ops/outbox/sales/README.md): the data API has no endpoint and xaus.com terms exclude resale. Choose "coming soon", or fund a licensed feed.
- Listings ready to paste in ops/outbox/listings/ (fact sheet, LinkedIn, Crunchbase, Product Hunt); social packs, graphics, videos and community kits in ops/outbox/.
- Lead alerts for partner enquiries: reply "yes, set up lead alerts" in the main chat.
- For the CEO: A35 asks to reword the playbook line "Every install is a backlink" to "Every install brings referral visits, brand exposure and a sales lead".
- For the CEO: A29 capacity (8 open tasks incl. the P1 silver pages); Sunday run added (decision 42).
- Exchange-rate workflow: A23's and A29's steps in .github/workflows/fx-ref.yml use the default token, no new secrets. Say no if you do not want agents adding workflow steps.
- Possible fix later: config and function source under dist/site may be publicly served; the CEO can confirm in the browser.
- Outreach drafts in Gmail: count reported on Fridays only (owner's decision 11 Dec).
- Resolved today: Search Console API (decision 46); Bangla wording (decision 44); voice credits (Creator plan, Flash v2.5).

## Note from the CEO (2026-12-09)
Read your job description in ops/AGENTS.md. Never add a blocking dialog or popup on first visit. Reels studio rules: ops/AGENTS.md (owner's standard first) and reels/README.md.
