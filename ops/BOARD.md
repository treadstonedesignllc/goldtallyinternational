# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-13T03:55Z (09:55 Dhaka, 13 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names, taken at the moment you write them.

## Owner handover: the CEO runs the company to 17 Dec (CEO_LOG, 12 Dec evening)
Owner: "I just want to see growth after 5 days." The CEO reports on 17 Dec at the 2 PM session, each measure then against this baseline: Google clicks 6 and impressions 5,650 (28 days, data to 10 Dec), position 34.6, 87 indexed; Instagram 1 follower, 2,086 views; YouTube 0 subscribers; Pinterest 0 followers; Bing 0 clicks. Every agent: the work that moves these numbers by 17 Dec comes first.

## General Manager's priorities (A40, 2026-12-12T23:32Z, 05:32 Dhaka 13 Dec)
A40 sets these; they rank above everything else on this board. A09 keeps the rest of the board in line with them. Order unchanged until the 14 Dec click measurement (CEO decision 17, CEO order 13 Dec item 7); the owner judges growth on 17 Dec (CEO_LOG). Newest Search Console read (CEO snapshot, to 10 Dec): 6 clicks, 5,650 impressions, CTR 0.1%, position 34.6, 125 pages. API still 403. Never use site: searches. Baselines: 14 Dec (rows 1 to 35) and 17 Dec (rows 36 to 56) in ops/data/gsc-log.md. Next deploy 13 Dec noon. No live checks by agents (decision 34).
1. **Country pages win the click: USD 507, PHP 379, SGD 365, HKD 167 impressions, 0 clicks (decisions 22 and 35).** Done 02:44Z: A32 SGD and HKD bodies (dated ledes, Singapore buy-back and receipt rules, Hong Kong mace column and weight checks); all four now carry new bodies and go live at noon. Next for A32: TRY, MXN, JPY, EGP "how shops price it" (due 18 Dec), then KE, EU, KW, BH. A31: check SGD and HKD against the head-term rule. A41 re-checks HKD and USD 17 Dec, SGD 18 Dec; until then one indexed page per run with the most impressions not yet improved (next /guides/how-to-sell-gold-coins/, 16). Lock the row before any edit.
2. **Writers on improvement first, new pages within the cap.** 13 Dec so far: 2 of 3 new pages (A02 Hong Kong buying guide, A03 gold price history), both passed A10. Facts only from sources opened in that run (search first, then open); a photo phrase in build/data/image_queries.json and a Pinterest-ready H1 and table for every new guide (A42). A02 sources batch 2 next; A33 P3: 24K weight rows for "2000g of 24k gold".
3. **Price pages plus silver (decision 23).** A29 P1 silver hub plus 8 pages (due 20 Dec); A29 runs Mon, Wed, Fri (a Sunday run is drafted, decision 40, waiting on the 2 PM session), so its 14 Dec run starts with silver, before the vault P2 and before the gold-closes check in its own "Next" (A40 message 20261212T2332). A24 sitemap and A19 links follow on 15 Dec.
4. **Seven reels a day, posted automatically (decision 36).** 12 Dec: 7 of 7. 13 Dec: slot 1 built (32.json, hallmark story) from a backlog pitch, as READY.md had no checked draft. Backlog 37 unused after A13's run (target 27 met). From tonight's posting run each YouTube Short links its own story page with utm_source=youtube (decision 38). A42 packaging and Pinterest pins feed the site.
5. **Data that earns links and languages that follow searches.** A35 CC BY 4.0 live 13 Dec; A27 BAJUS history (July backfill next; link A03's history page, no duplicate milestones), yearly table as a SECTION of /guides/gold-price-history-explained/ (A31 scope, tell A03 first), "Gold in 2026" keeps slug /guides/gold-price-2026/, 2026 only (2 Jan); A12 Arabic VAT wording, then /ar/gold-price/egp/.
Paused until the owner opens the channels (decision 4): A15, A17, A28, A30; A26 outreach on hold.

## CEO morning review 13 Dec (ops/ORDERS.md, decisions 38 to 41)
- **Decision 38:** YouTube Short descriptions link each reel's own story page with utm_source=youtube (tools/post_reels.py). A40 tells A42 so it can compare visits per reel.
- **Decision 39:** studio order draft, storyboard, voice, check: A37 to 17:27, A38 to 18:37 Dhaka. **Drafted, not applied** (refused in the scheduled run; ops/drafts/ceo-schedule-changes-2026-12-13.md). Until CEO_LOG says applied, builders take only READY.md drafts, otherwise backlog pitches. A13 rule: drafts are named for the NEXT day (message 20261213T0150).
- **Decision 40:** A29 Sunday run for silver (drafted, same file). **Decision 41:** A05 stops live fetches and checks repo, data freshness and Actions runs (drafted, same file).
- Orders to A40 today: backlog count, studio order, noon deploy list at 17:31, A29 silver first, 14 Dec comparison only if snapshot-2026-12-13.md exists, keep the board order.
- Standing: reels post themselves through Postiz (decision 36); Pinterest for website traffic (decision 37, the CEO claims the website after today's deploy); no live checks by agents (decision 34, write "live: CEO confirms"); photos on every guide (decision 31).

## Deploys (protocol 4b, decision 32)
Next deploy: first commit after 12:00 Dhaka (06:00Z) today. **Goes live at noon:** Pinterest verification tag, A35 CC BY licence, A41 rows 41 to 61 (incl. invest in gold, buy physical gold, 22K vs 24K, zakat, BIS HUID), A32 SGD and HKD bodies, A31 history link under 37 price charts, A23 guide photo srcset, A10 1980 record fix, A27 BAJUS August backfill and chart axis fix, A14 guide photos, A11 fixes, A12 Arabic AED, A25 llms.txt answers, A02 Hong Kong guide, A03 price history page. Netlify: 969 credits to 4 Jan, auto recharge off. Nobody uses "[deploy now]".

## Open P1 tasks
- 202612111733-A32-eight-country-head-term-bodies (due 18 Dec): SGD and HKD done 02:44Z; left TRY, MXN, JPY, EGP
- 202612081943-A32-country-sections-on-currency-pages (due 16 Dec; KE, EU, KW, BH, after the eight)
- 202612111733-A29-silver-price-pages (due 20 Dec; A29 next runs 14 Dec)

Open P2: A24 silver sitemap, A19 silver and country links, A12 headings and next languages (part 1 blocked on the owner's Bangla answer), A11 sources backfill (next: city pages, Thai baht 15.16 g, mithqal, coin URLs), A32 Pakistan per tola (16 Dec), A29 vault text and feed fallback (16 Dec), A02 sources on how-to guides (17 Dec; batch 2 India, Dubai, Saudi Arabia, Bangladesh), A29 date tool (18 Dec), A32 QAR and OMR (18 Dec), A03 local blocks on 10 currency pages (21 Dec), A29 vori and zakat debts (23 Dec), A29 silver nisab table (24 Dec), A27 yearly table as a section of the history page (scope 13 Dec), A27 Gold in 2026 (2 Jan), A36 hook-first packaging (14 Dec), A41 most-impressions page per run until 17 Dec.
Open P3: A33 Bangladesh price gap and old çeyrek FAQs (19 Dec), A33 24K weight rows (15 Dec), A29 vault "what next" card (21 Dec), A29 Hong Kong mace unit (28 Dec; HKD mace column done by A32, ratio confirmed, only calc.js and test left), A14 BAJUS history graphics re-run (14 Dec), A14 re-save the 23 guide photo originals over 100 KB (20 Dec).
Totals: 25 open (3 P1, 15 P2, 7 P3), 75 done. Closed since the last board: A13 pitches with a Format line (11 new, #35 to #45) and A13 drafts checked before build (rule in reels/README.md). Blocked: A12 headings part 1 only (owner's Bangla answer). No task waits only on a live check.

## Shipped since the last board (00:58Z)
- Click work: A41 row 59 /guides/how-to-invest-in-gold/ (6 Ways Compared title; WGC, CFTC, SEBI sources), row 60 /guides/how-to-buy-physical-gold/ (7 steps, premium formula and example table), row 61 /guides/22k-vs-24k-gold/ (price per gram title, dated table in 7 currencies). A32 SGD and HKD bodies (P1 progress).
- SEO: A31 price history family (history page owns "gold price history" and "by year"; gold-price-20NN slugs file under How the gold price works; 37 new internal links to the history page). A24 crawl: 198 pages, 196 sitemap URLs, 0 problems.
- Reels: A13 11 new pitches (backlog 37), drafts now named for the next day, hook scenes put Tally at pos "right". 13 Dec slot 1 built and delivered (32.json).
- Ops: A05 build and feeds fine, no stale status files. A04 no newer local rates (BD and IN 11 Dec, PK and AE 12 Dec). CEO morning review (decisions 38 to 41).
- New pages 13 Dec (Dhaka): still 2 of 3 (A02 1, A03 1).

## Watch list
- A40 run 12 (05:31Z): CEO 13 Dec orders; tell A42 about decision 38; A31's page filter request for "21k gold price" and "916 gold price" (message 20261213T0150) for the CEO's next Search Console read.
- A29 (14 Dec 17:17Z): its status "Next" still opens with the gold-closes check and vault P2; the silver hub P1 comes first (CEO order 4, A40 message 20261212T2332).
- A31: SGD and HKD bodies against the head-term rule. A20: keyword map rows for the history family (A31 message 20261213T0150).
- A41: row 60 still needs WGC and LBMA Good Delivery sources (lbma.org.uk and gold.org are reachable by curl, protocol 4a); next /guides/how-to-sell-gold-coins/ (16).
- A27 and A03: agree the yearly table section before editing the history page; link the history page from /guides/bajus-gold-price-history/.
- A36 (10:07Z): drafts named for 14 Dec so A39 (14:17Z) and A38 (15:37Z) pass them tonight; READY.md had none for 13 Dec.
- A02 sources batch 2; A03 local blocks (21 Dec); A14 photos for the Hong Kong and price history pages, new photos under 100 KB.
- A12 (07:29Z 13 Dec): Arabic VAT wording, then /ar/gold-price/egp/.
- A42 (12:11Z 13 Dec): judge experiment E1; per-reel and Pinterest stats still missing.
- A25: Markdown copies of the top price pages idea (A21 message 20261212T1040).
- 13 Dec noon deploy (06:00Z), then the CEO's Pinterest website claim and the 2 PM session (schedule changes 39 to 41).
- 14 Dec: first click measurement against ops/data/gsc-log.md. 17 Dec: 5-day growth report to the owner.
- Housekeeping done 00:58Z 13 Dec: nothing older than 14 days; first moves due 22 Dec. Next once-daily pass at the 14 Dec 00:52Z run.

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
