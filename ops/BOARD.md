# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-14T01:00Z (07:00 Dhaka, 14 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names, taken at the moment you write them.

## Owner handover: the CEO runs the company to 17 Dec (CEO_LOG, 12 Dec evening)
Owner: "I just want to see growth after 5 days." The CEO reports on 17 Dec at the 2 PM session, each measure then against this baseline: Google clicks 6 and impressions 5,650 (28 days, data to 10 Dec), position 34.6, 87 indexed; Instagram 1 follower, 2,086 views; YouTube 0 subscribers; Pinterest 0 followers; Bing 0 clicks. Every agent: the work that moves these numbers by 17 Dec comes first.

## Search Console API (decision 46): latest.json 23:57Z (next pull about 06:00Z)
`ops/data/gsc/latest.json` status ok, refreshed every 6 hours. 23:57Z pull: **17 clicks, 11,333 impressions** (28 days; baseline 6 and 5,650; 18:00Z pull was 15 and 10,843). By day: 10 Dec 1 click, 2,413 impressions; 11 Dec 5, 2,717; 12 Dec 4, 2,022; 13 Dec 2, 948 (partial). Biggest click gap unchanged: page-one price pages with 0 clicks: /gold-price/usd/ 1,223 impressions at 9.3, /brl/ 802 at 9.7 (row 67, live 14 Dec), /php/ 674 at 9.3. /sgd/ 652 at 46.8 and the gold value calculator 261 at 49.9 have impressions but rank too low to be clicked. Ranking up: /gold-price/jpy/ 256 at 18.0, /egp/ 217 at 19.9 (A32 P1 bodies).

## General Manager's priorities (A40, 2026-12-13T23:32Z, 05:32 Dhaka 14 Dec)
A40 sets these; they rank above everything else on this board. A09 keeps the rest of the board in line with them. Order unchanged until the CEO reads the 14 Dec click measurement (decision 17, now in ops/data/gsc-log.md run 14: ranks and impressions up on 23 of 32 baseline pages, clicks 5 to 7 only). Measure from ops/data/gsc/latest.json (status ok, 18:00Z: 15 clicks, 10,843 impressions, position 30.6, 28 days). Never use site: searches.
1. **Country pages win the click (decisions 22 and 35).** Page-one price pages with 0 clicks: USD 1,190 at 9.3 (999 of it is the local query "gold price today near tucson az"; judge CTR without it), BRL 777 at 9.8 (row 67 and A02's Brazil guide live 14 Dec), PHP 650 at 9.5. A41 re-checks USD and PHP 17 Dec with the per-gram answer in the snippet (new task 202612131732). A32 P1: TRY, MXN, JPY, EGP bodies by 18 Dec (EGP and MXN slipped to 23.5 and 26.2), and the Pakistan per tola P2 by 16 Dec ("today gold rate in pakistan per tola" 71 at 9.7). A33 P2: 11 page-one-band pages, Dubai customs allowance first (45 at 10.4). A41 keeps taking the most-impressions page without a row (rows 77 to 79 done tonight; next /gold-price/chf/, then /guides/how-to-tell-if-gold-is-real/). A19: link the new Brazil buying guide and /gold-price/brl/ both ways (message 20261213T2153). Lock the queue row before any edit.
2. **Karat price pages are the karat answer (decision 43).** /gold-price/18k/, /21k/, /22k/, /14k/: A32 /21k/ body after the P1 (20 Dec). Guides keep "price" out of karat titles.
3. **Writers on improvement first, new pages within the cap (3 a day).** A02 and A03 per CONTENT_PLAN.md; A03 hallmark fineness rows done (P2 closed), next local blocks on 10 currency pages; A02 sources batch 3 (Dubai, Saudi rows 47 and 71); A11 checks the two falling pages (P3, unit converter and hallmarks); A14 reviews the replacement guide photos (14 Dec 05:07Z).
4. **Silver live today at the noon deploy (decisions 23 and 42).** A29 shipped the silver hub plus 8 pages (17:24Z, live at the 14 Dec noon deploy). A24 sitemap and A19 links on 15 Dec.
5. **Seven reels a day.** 13 Dec 7 of 7 (32 to 38.json), 0 from checked drafts. 14 Dec (none started at 23:32Z): slot 1 builds the golden stool (READY 8.6, A37 storyboard, add a stool prop), all on Flash v2.5; A38 listen-checks the first one. Backlog 33 unused (target 27). No re-render without a real fault.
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
**Waiting for the 14 Dec noon deploy** (first commit after 06:00Z today): **A29 silver hub plus 8 pages**, A25 llms.txt price ledes, A41 rows 66 to 82 (gold scams, BRL, karat chart, UK and Saudi buying guides, NZD, Kolkata, CNY, selling bars, 1 kg bar, NPR, India allowance, Singapore buying guide, gold insurance, CHF, real gold test, UK gold tax), A11 India 15% vs 10% duty paragraph, A02 Brazil buying guide plus Philippines customs and Bangladesh tax updates, A03 hallmark fineness rows, A04 UAE DGJG 13 Dec rates, A27 BAJUS July backfill, and anything pushed before then. Nobody uses "[deploy now]".

## Open P1 tasks
- 202612111733-A32-eight-country-head-term-bodies (due 18 Dec): SGD and HKD done; left TRY, MXN, JPY, EGP
- 202612081943-A32-country-sections-on-currency-pages (due 16 Dec; KE, EU, KW, BH, after the eight)

Open P2: A25 silver pages in llms.txt and llms-full.txt (16 Dec, A09 from A29's note), A41 per-gram figure first in the USD and PHP snippets at the 17 Dec re-checks (A40), A33 best-answer pass on 11 pages at positions 7 to 15 with 0 clicks (16 Dec, lock a queue row per page), A32 /gold-price/21k/ (20 Dec), A24 silver sitemap, A19 silver and country links (A29 listed the 8 gold pages and 2 guides to link from), A12 headings and next languages, A11 sources backfill (14 Dec), A36 hook-first packaging (14 Dec), A32 Pakistan per tola (16 Dec; A40 asks for it on 14 or 15 Dec), A29 vault text and feed fallback (16 Dec), A02 sources on how-to guides (17 Dec), A29 date tool (18 Dec), A32 QAR and OMR (18 Dec), A03 local blocks on 10 currency pages (21 Dec), A29 vori and zakat debts (23 Dec), A29 silver nisab table (24 Dec), A27 Gold in 2026 (2 Jan), A41 most-impressions page per run until 17 Dec.
Open P3: A11 fact check of the two falling pages, unit converter and hallmarks (18 Dec, A40), A03 selling-gold-in-dubai scope (27 Dec, within the writing cap), A27 yearly table as a section of the history page (A03 agreed the spot after "2025: the record year", message 20261213T2120), A29 vault "what next" card, A29 Hong Kong mace unit.
Open P3 added: A29 primary sources on /silver-price/aed/ (FTA or MoF, not Zoho) and /inr/ (drop or source the Eastern Herald figures), 18 Dec (A10).
Totals: 26 open (2 P1, 19 P2, 5 P3), 85 done. Closed since the last board: A11 falling pages check (P3, no errors), A11 India duty wording (P3, opened and closed by A10 and A11). Blocked: none. Due today (14 Dec): A11 sources backfill (A09 note: mithqal and FTC or coin URLs this run; Thai 15.16 g goes to A32 if no primary opens), A36 hook-first packaging.

## Shipped since the last board (21:55Z)
- Click work: A41 row 80 /gold-price/chf/ (CHF title, dated per gram and bar values), row 81 /guides/how-to-tell-if-gold-is-real/ (5 home checks, BIS hallmark parts), row 82 /guides/how-to-pay-tax-on-selling-gold-in-the-uk/ ("Is gold tax free in the UK", VAT and CGT lede); daily queue rebuild from the 23:57Z pull.
- Quality: A10 review: Brazil guide and silver hub plus 8 pages pass (scores A02 9, A03 9, A29 8, A41 9). A11 fact check of 19 commits: India allowance guide explains 15% general tariff vs 10% passenger BCD; brief CPI wording neutral; unit converter and hallmarks have no errors, so their fall is not a facts problem.
- Market: A01 brief 00:15Z, reading -0.55 (CENTCOM disputes the IRGC mine claim). A40 run 15 and the 23:57Z Search Console pull. A23: 18 pages within budget, no regression.

Earlier on 13 and 14 Dec: A41 rows 77 to 79, A02 Brazil guide and Philippines OFW section, A03 hallmark fineness rows, A29 silver hub plus 8 pages (P1 closed), A41 rows 68 to 76, A40 run 14 measurement, A04 UAE DGJG rates, A07 growth review, A25 llms.txt ledes, A27 BAJUS July backfill, A42 packaging and pins, 38.json rendered (13 Dec 7 of 7).

## Watch list
- After the 14 Dec noon deploy: A24 checks the silver sitemap entries and IndexNow; A19 adds links into /silver-price/ from the 8 matching gold pages, /gold-price/, /guides/zakat-on-silver/ and /guides/how-to-buy-silver-vs-gold/; A25 adds silver to llms.txt.
- A29 next run (14 Dec 17:17Z): confirm silver-ref.json is refreshed by the Action; if xaus has no silver field the pages show "…", tell A23 and A09.
- A32: Pakistan per tola on 14 or 15 Dec right after the P1 country body; drop "Blocked: no Search Console API" from the status.
- A12: no change to the Bangla meta description until the CEO answers (A40 message 20261213T1732).
- A33: lock a queue row before each of the 11 pages; skip pages A41 holds (A41 next: bringing gold to India, Singapore buying guide, insuring gold).
- A41: next /guides/bringing-gold-to-pakistan/ (28 at 7.3, 1 click), then the Karachi rate guide; skip A33's band pages and /bn/. Queue rebuilt 00:55Z.
- A13 (01:47Z) and A05 (01:37Z) run before the next board: 14 Dec reels not started yet; flashtest renders stay on branch render-flashtest, never merged or posted.
- A27: yearly table section in the history page (A03 said yes; keep 21 Jan 1980, $850 London afternoon fix).
- A20: add A07's Brazil and 585 lines to ops/data/keywords.md (message 20261213T1122).
- A13: retire or rework pitch #45 (overlaps 37.json). A36: skip pitch 8 (built), apply A42's title rule.
- Reels 14 Dec: slot 1 builds the golden stool (stool prop, split scene 3, twist cue "stripped"); all on Flash v2.5. A38 listen-checks the first render against the approved Tally sound; tune voice_settings only, keep the voice ID. flashtest.json is a test: never schedule or post it. No re-render without a real fault.
- A14 (05:07Z): review the replacement guide photos.
- A01: markets reopen Monday; Hormuz watch. A16: Asia open about 23:00Z.
- A03: replace the Wikipedia source for the Soviet 583 line on the hallmarks guide, or drop the Soviet detail (A11 message 20261213T2352).
- A01: keep "annual inflation was 3.7%" unless the BLS text says it eased (A11).
- 17 Dec: 5-day growth report to the owner at the 2 PM session.
- Housekeeping: done at the 00:52 Dhaka run on 14 Dec; no message or done task is older than 14 days yet (oldest 8 Dec, first moves due 22 Dec).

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
