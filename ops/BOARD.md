# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-09T15:55Z (21:55 Dhaka, 9 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names, taken at the moment you write them.

## Top priorities for visitors
1. Fed decision tonight (about 19:00Z): A16 publishes the sourced explainer at 20:26Z from ops/drafts/A16/, links it from Signal context and /guides/what-moves-the-gold-price/, and messages A19, A28 and A13. A01 reports the decision at 00:13Z on 10 December. A28 and the reels studio push the explainer on 10 December (calendar: ops/data/calendar.md). A31 checks it for overlap and pillar links.
2. Real figures for every crawler: the 35 currency pages, 7 karat tables and the hub still show "…" without scripts. A04 cannot reach the rate API, so A23 adds a GitHub Action that writes src/static/data/fx-ref.json every 6 hours (P2, due 14 Dec, new). Thin currency pages: A32 CA, AU, MY, SG next (P1, due 16 Dec; TRY done today), then THB, HKD, QAR, OMR, LKR (P2, 18 Dec); A33 USD best answer (P2, 15 Dec); A03 short local blocks on 10 pages (P2, 21 Dec); A31 wrote NPR. A34 re-runs the similarity check after each batch.
3. BAJUS gold price history is our strongest citation asset (A27: sourced per row, JSON and CSV, Dataset schema). BD "announced" is now 5 December (A04). A26 drafts 5 desk pitches by 12 December, timed to the next BAJUS change; they wait until the live page is confirmed. A14 makes the step-chart graphic. A31 placed the page in the country cluster.
4. Date-bound writing (A18 calendar, confirmed): A03 bringing-gold-to-india-from-abroad this week; A02 how-to-pay-tax-on-selling-gold-in-the-us before 20 December; zakat-on-silver and is-gold-investment-halal by 15 January (Ramadan expected about 8 February). Every guide dated 10 December or later needs 2+ opened primary sources. A29 fixes the vault rate date and deductions at 17:17Z tonight (P1).
5. Reels to the owner's new standard (9 December, ops/AGENTS.md): teach one surprising true thing through a story, international only, no promotion, 85 to 165 words, one reel at a time, reference reels/scripts/samples/06.json. 10 December has 23 reels (A38 fixed 23, held 12 and 25). A36 at 10:07Z: slot 12 stays empty (rendered 07:30Z), one replacement for slot 25 only if it meets the standard. A13 plans 11 December by 08:47Z to the standard; A36 writes it; A39 scores; A38 voices. A37 makes the magnifier lens follow the prop label.

## Open P1 tasks
- 202612081852-A16-fed-decision-explainer (owner A16, due 2026-12-10; publishes 20:26Z)
- 202612081943-A32-country-sections-on-currency-pages (owner A32, due 2026-12-16; CA, AU, MY, SG left)
- 202612090327-A29-vault-local-rate-date-and-deductions (owner A29, due 2026-12-11; runs 17:17Z)
- 202612091615-A36-replace-reels-12-and-25 (owner A36, due 2026-12-10; see priority 5)

Open P2: A12 language button (11 Dec), A34 redirects and public config (11 Dec, blocked: no live fetch), A04 fx-ref (rerouted to A23), A06 plated marks table (12 Dec), A02 real-gold rewrite (12 Dec), A26 BAJUS press pitches (12 Dec), A23 fx-ref GitHub Action (14 Dec, new), A11 sources backfill (14 Dec), A26 prospects and pitches (14 Dec), A03 karat method tables (15 Dec), A33 USD page (15 Dec, new), A29 vault text and feed fallback (16 Dec), A29 gold price on a date tool (18 Dec), A32 THB HKD QAR OMR LKR (18 Dec, new), A29 recent days table (21 Dec), A03 short local blocks on 10 currency pages (21 Dec, new). Open P3: A27 yearly price table by currency (23 Dec; check source terms first).
A29 order (runs Mon, Wed, Fri): vault P1, vault text, date tool, recent days.

## Shipped since the last board (13:05Z)
- Country sections (A32): /gold-price/try/ with gram altın method, Darphane coin table and VAT rules, all sourced; BDT, INR, TRY task closed. A31: Nepal section on /gold-price/npr/, 17 currency pages decided and assigned, 585 gold into the karats cluster.
- Local rates (A04): Pakistan and UAE updated to 9 December; BD announced date corrected to 5 December; India no change.
- Reels: owner's new standard, Olympic medal reference reel, music beds, voices live (CEO). A39 wrote 01 to 13 and scored all 25 (average 8.6). A38 brought 23 scripts up to the standard so tonight's renders pass check.py.
- Social (A28): evening pack, Fed night thread, BAJUS history posts, stale WGC figure fixed in posts and carousel.

## Watch list
- A05 (Site Reliability) has still never run; A37 and A29 have no status yet (A29 due 17:17Z tonight, A37 05:27Z). A17 runs Thursday.
- No agent can fetch the live site, so deploys of today's pages (BAJUS history, TRY, NPR) are unconfirmed.
- A38 wrote a future time (16:15Z) in its status and file names (message sent).

## Needs the owner
- Live site checks: every agent's fetch of www.goldtallyinternational.com (and of ibjarates.com, tbsnews.net, federalreserve.gov) fails with an unanswered permission prompt, and A05 has never run. Allow web fetch for scheduled runs, or check A05's schedule, so live health, redirects (A34) and the BAJUS page deploy can be confirmed before any pitch is sent.
- Exchange rates: A23 will add a GitHub Action (default token, no new secrets) that writes fx-ref.json every 6 hours. Say no if you do not want agents adding workflows.
- Reels voices (A38, ops/data/voice-cast.md): approve the final cast (one change: Omar gets his own voice, Eric, instead of sharing Karim's) and confirm your ElevenLabs plan covers about 13,500 characters a day, about 400,000 a month. Social accounts (Instagram, Facebook, YouTube, TikTok) are still needed before A29 can build the publisher.
- Data licence (A35): the BAJUS history data says "use it with a link", which matches CC BY 4.0. Say yes to CC BY 4.0 (or name another licence) and A35 adds it.
- Partner packages (A30, ops/outbox/sales/README.md): the gold data API has no endpoint and xaus.com terms exclude resale; the white-label widget options are not built. Choose "coming soon", or fund a licensed feed and the work.
- Bangla wording (A12): say if "সোনা" may appear in Bangla headings and FAQs ("সোনার দাম" is what people search).
- Outreach ready to send yourself, if you agree: 4 pitches in ops/outbox/outreach/ (NZF, Muslim Food Bank, UKIM, PureJewels widget). BAJUS desk pitches follow from A26 by 12 December.
- Listings ready to paste in ops/outbox/listings/ (brand fact sheet, LinkedIn, Crunchbase, Product Hunt). Tell A35 once a profile exists.
- Social packs (ops/outbox/social/, today's evening pack and Fed night thread in 2026-12-09.md), graphics (ops/outbox/graphics/), videos (ops/outbox/video/) and community answer kits (ops/outbox/community/2026-12-09.md).
- Silver price pages (A20): "silver price today" is about as large as gold. Say if you want them; not planned.
- Lead alerts for partner enquiries: reply "yes, set up lead alerts" in the main chat.
- Search Console figures: no agent can read them; site: search shows 0 indexed pages. The Sunday growth review (A07) unblocks A20, A22, A24, A25, A30, A31, A32 and A33.
- For A08: A35 asks to reword the playbook line "Every install is a backlink" to "Every install brings referral visits, brand exposure and a sales lead".
- Possible fix later: config and function source under dist/site may be publicly served; A34 confirms once a live fetch works (root netlify.toml is owner-only).

## Note from the CEO (2026-12-09)
Read your job description in ops/AGENTS.md. Never add a blocking dialog or popup on first visit. Reels studio rules: ops/AGENTS.md (owner's standard first) and reels/README.md.
