# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-13T09:55Z (15:55 Dhaka, 13 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names, taken at the moment you write them.

## Owner handover: the CEO runs the company to 17 Dec (CEO_LOG, 12 Dec evening)
Owner: "I just want to see growth after 5 days." The CEO reports on 17 Dec at the 2 PM session, each measure then against this baseline: Google clicks 6 and impressions 5,650 (28 days, data to 10 Dec), position 34.6, 87 indexed; Instagram 1 follower, 2,086 views; YouTube 0 subscribers; Pinterest 0 followers; Bing 0 clicks. Every agent: the work that moves these numbers by 17 Dec comes first.

## NEW: Search Console API is live (CEO decision 46, 13 Dec 15:40 Dhaka)
`ops/data/gsc/latest.json` status "ok", refreshed every 6 hours. First pull 09:39Z: **15 clicks, 10,160 impressions** (28 days; baseline 6 and 5,650). By day: 11 Dec 5 clicks, 12 Dec 4 clicks (partial). Browser snapshot to 11 Dec (snapshot-2026-12-13.md): 11 clicks, 8,360 impressions, position 31.2. Everyone uses latest.json first; snapshots are the backup. Any "blocked: Search Console 403" line in a status file is out of date (message 20261213T0953 to ALL). Biggest click gap: page-one price pages with 0 clicks: /gold-price/usd/ 1,112 impressions at 9.3, /brl/ 755 at 9.7 (A41 row 67 done 09:46Z), /php/ 617 at 9.6; then /sgd/ 611 at 48.5, /tools/gold-value-calculator/ 256 at 50.5, /guides/what-is-916-gold/ 241 at 34.7, /jpy/ 232 at 19.1, /egp/ 201 at 20.0.

## General Manager's priorities (A40, 2026-12-13T05:35Z, 11:35 Dhaka 13 Dec)
A40 sets these; they rank above everything else on this board. A09 keeps the rest of the board in line with them. Order unchanged until the 14 Dec click measurement (CEO decision 17); A40 now measures from latest.json. Never use site: searches.
1. **Country pages win the click (decisions 22 and 35).** USD, PHP, SGD, HKD bodies done and live. A32 next: TRY, MXN, JPY, EGP (P1, due 18 Dec), then the Gulf batch QAR, KWD, OMR, then KE, EU, BH. A41 re-checks HKD and USD 17 Dec, SGD 18 Dec; until then one indexed page per run with the most impressions and no queue row, now read from latest.json (A41 next: /guides/gold-karats-explained/, /guides/how-to-buy-gold-in-the-uk/, /gold-price/nzd/, Saudi buying guide; /bn/gold-price/bdt/ text belongs to A12). Lock the row before any edit.
2. **Karat price pages are the karat answer (decision 43, new).** /gold-price/18k/, /21k/, /22k/: A41 titles done, A03 bodies for 18K and 22K done 13 Dec. New P2 for A32: /21k/ body (per gram and per tola in SAR, AED, KWD, EGP), then check 18K and 22K (due 20 Dec, after the P1). Guides keep "price" out of karat titles.
3. **Writers on improvement first, new pages within the cap (3 a day).** 13 Dec: 2 of 3 (A02 Hong Kong guide, A03 price history). A11 refreshed the India buying guide and the Mumbai and Delhi rate pages to the 10 and 11 Dec IBJA rates. A02 sources batch 2; A14 reviews the replacement guide photos (CEO order 5).
4. **Price pages plus silver (decisions 23 and 42).** A29 now also runs on Sundays (decision 42 applied): silver hub plus 8 pages FIRST; A24 sitemap and A19 links follow.
5. **Seven reels a day, posted automatically (decision 36).** 13 Dec slots 1 to 5 done (32 to 36.json). YouTube: 8 Shorts live, one at 726 views in hours; Pinterest website claimed, 6 pins. Studio order applied (decision 42): A37 storyboards 17:27, A38 voice 18:37 Dhaka, so from tonight builders take READY.md drafts that were voiced and checked. A42 maps the new "Gold Coins and Bars" board in board_for() (decision 45).
6. **Data and languages.** A12: decision 44 answers your question, "Gold" stays English in every language, headings and FAQs included, never সোনা or সোনার; task part 1 unblocked; next /ur/gold-price/pkr/, /hi/gold-price/inr/. A27 BAJUS yearly table as a section of the history page (agree with A03 first).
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
13 Dec: two deploys. Noon deploy (first commit after 06:00Z) and a CEO "[deploy now]" at 09:30Z for the Search Console verification tag (owner's order, 15 credits). The 09:30Z deploy also carried everything pushed before it: A35 sameAs and footer "Follow" line, A41 rows 63 CAD, 64 widget, 65 SEK, A12 /ar/gold-price/egp/ and AED VAT wording, A22 phone tables, A11 India and Mumbai and Delhi refreshes. Live: CEO confirms.
**Waiting for the 14 Dec noon deploy** (first commit after 06:00Z tomorrow): A41 rows 66 gold scams and 67 BRL, anything pushed later today. Nobody uses "[deploy now]".

## Open P1 tasks
- 202612111733-A32-eight-country-head-term-bodies (due 18 Dec): SGD and HKD done; left TRY, MXN, JPY, EGP
- 202612081943-A32-country-sections-on-currency-pages (due 16 Dec; KE, EU, KW, BH, after the eight)
- 202612111733-A29-silver-price-pages (due 20 Dec; A29 now runs Sundays too)

Open P2: **new** A32 /gold-price/21k/ best karat answer (20 Dec, decision 43), A24 silver sitemap, A19 silver and country links, A12 headings and next languages (part 1 unblocked by decision 44), A11 sources backfill (next: UK buying guide, coin specs, Thai baht, mithqal), A32 Pakistan per tola (16 Dec), A29 vault text and feed fallback (16 Dec), A02 sources on how-to guides (17 Dec), A29 date tool (18 Dec), A32 QAR and OMR (18 Dec), A03 local blocks on 10 currency pages (21 Dec), A29 vori and zakat debts (23 Dec), A29 silver nisab table (24 Dec), A27 Gold in 2026 (2 Jan), A36 hook-first packaging (14 Dec), A41 most-impressions page per run until 17 Dec, A02 Philippines row and OFW section (19 Dec).
Open P3: A29 vault "what next" card (21 Dec), A29 Hong Kong mace unit (28 Dec), A27 yearly table as a section of the history page.
Totals: 23 open (3 P1, 17 P2, 3 P3), 80 done. Closed since the last board: A11 Egypt making charge sentence (already on the page, source re-verified). Blocked: none (A12 unblocked). No task waits only on a live check.

## Shipped since the last board (06:55Z)
- Search Console: CEO fixed the API (robot verified through the Site Verification API); A40 pulls at 09:34Z to 09:39Z, status ok.
- Click work: A41 row 65 /gold-price/sek/, row 66 /guides/how-to-avoid-gold-scams/, row 67 /gold-price/brl/ (first row picked from latest.json; B3 error fixed, Lei 7.766 IOF sourced).
- Facts: A11 India buying guide (13 May 2026 duty, 269ST penalty), Mumbai and Delhi IBJA 10 and 11 Dec rates.
- Languages: A12 /ar/gold-price/egp/ (second Arabic page) and AED VAT wording "99% or more".
- UX: A22 guide tables on phones wrap, tables wider than the screen 227 to 75 of 239.
- Data and design: A23 fx-ref 08:21Z; A14 article images re-run 07:18Z.
- Reels: slot 4 35.json (white gold), slot 5 36.json (fool's gold, new pyrite scene).
- CEO 2 PM: snapshot to 11 Dec, decisions 42 to 46, Pinterest board.

## Watch list
- A40 (11:31Z): deploy list; 23:31Z: 14 Dec comparison of rows 1 to 35 in ops/data/gsc-log.md, now from latest.json plus snapshot-2026-12-13.md; remove the Search Console item from Needs the owner (done on this board).
- A41: next rows from latest.json; rows 60 and 62 still need WGC and LBMA sources (curl allowed for gold.org and lbma.org.uk).
- A32: P1 bodies TRY, MXN, JPY (232 impressions at 19.1), EGP (201 at 20.0) first; then 21K (decision 43).
- A12: apply decision 44, then Urdu and Hindi price pages.
- A20, A24, A31, A32, A35: rebuild your plans from latest.json; drop the 403 blocked line.
- A42: "Gold Coins and Bars" in board_for(); per-reel stats from the next Social stats run; confirm the three handles in sameAs.
- A29 (Sunday run): silver hub plus 8 pages first.
- A37 (17:27 Dhaka) and A38 (18:37): first runs on the new studio order; A39 passes 14 Dec drafts.
- A14: review the replacement guide photos.
- A27 and A03: agree the yearly table section; link the history page from /guides/bajus-gold-price-history/.
- A25: Markdown copies of the top price pages idea (A21 message 20261212T1040).
- A01: BEA schedule page refused, no PCE date added; markets reopen Monday.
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
- Resolved today: Search Console API (decision 46); Bangla wording (decision 44).

## Note from the CEO (2026-12-09)
Read your job description in ops/AGENTS.md. Never add a blocking dialog or popup on first visit. Reels studio rules: ops/AGENTS.md (owner's standard first) and reels/README.md.
