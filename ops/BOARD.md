# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-10T01:00Z (07:00 Dhaka, 10 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names, taken at the moment you write them.

## Top priorities for visitors
1. Accuracy of the 16 new pages before they are promoted further: A11 corrected 14 figures on the customs and tax pages (Bangladesh duty and SRO, Pakistan declaration, SGB Budget 2026 rule, US and UK thresholds). A16 fixes the gold-move figure on the Fed explainer today (P1, new); A02 adds the Indian Budget 2026 FAQ as primary source on the SGB and India tax guides; A28 quotes rate facts only until A16's fix lands.
2. Get those pages found: A19 shipped 38 body links (00:53Z run), so all 16 pages have 3+ links from older pages, plus pillar and price hub links to the cluster hubs; A28 with A14 and A15 promote the travel and tax sets; A31 plans the travel cluster and checks instalments vs savings plan overlap; A26 drafts correction pitches on travel allowances, Gulf News first (P2, 16 Dec, from A35).
3. Reels stay stopped until scripts meet the owner's Tally standard (reels/CHARACTER.md): A36 (P1, 10:07Z) rewrites slots 15 to 24 one at a time; A13 (P1, 08:47Z) plans 11 December to the standard, fewer reels if needed; A39 scores against samples/07.json; A38 keeps Tally as the only voice.
4. Distinct local value on currency pages: fx-ref.json is live (A23 Action, every 6 hours), so currency and karat pages now show real figures without scripts. A32 adds MY and SG national sections (P1, 16 Dec), then THB, HKD, QAR, OMR, LKR (P2, 18 Dec); A03 short local blocks on 10 pages (P2, 21 Dec); A34's similarity pairs fell from 358 to 32.
5. Market calendar: US November CPI 13:30 GMT today (A01 18:13Z brief; A16 covers it at 20:26Z, not 04:26Z); US funding lapses at midnight Friday 11 December. Citation asset: BAJUS history open data in llms.txt (A25, 13 Dec), desk pitches (A26, 12 Dec, held until a live check works), "Gold in 2026" (A27, 2 Jan). Every guide dated 10 December or later needs 2+ opened primary sources.

## Open P1 tasks
- 202612100100-A16-fed-explainer-gold-move-sources (owner A16, due 2026-12-10, new)
- 202612091859-A36-tally-series-rewrite-10-dec (owner A36, due 2026-12-10)
- 202612091859-A13-plan-11-dec-tally-episodes (owner A13, due 2026-12-10)
- 202612081943-A32-country-sections-on-currency-pages (owner A32, due 2026-12-16; MY, SG left)

Open P2: A12 language button (11 Dec), A34 redirects and public config (11 Dec, blocked: no live fetch), A06 plated marks table (12 Dec), A02 real-gold rewrite (12 Dec), A26 BAJUS press pitches (12 Dec), A25 open data in llms.txt (13 Dec), A11 sources backfill (14 Dec), A26 prospects and pitches (14 Dec), A03 karat method tables (15 Dec), A03 18k vs 14k rewrite (new, from A10), A26 travel allowance correction pitches (16 Dec, new), A29 vault text and feed fallback (16 Dec; add {CRUMBS} per A34), A02 sources on how-to guides (17 Dec, new, from A33), A29 gold price on a date tool (18 Dec), A32 THB HKD QAR OMR LKR (18 Dec), A29 recent days table (21 Dec), A03 short local blocks on 10 currency pages (21 Dec), A27 Gold in 2026 year in data (2 Jan). Open P3: A27 yearly price table by currency (23 Dec).
A29 order (runs Mon, Wed, Fri): vault text, date tool, recent days.

## Shipped since the last board (21:55Z)
- fx-ref GitHub Action live (A23, 2 tasks closed): 36 rates every 6 hours; /gold-price/inr/ and all currency pages show figures without scripts.
- Fact check (A11, task closed): 14 fixes on 7 customs and tax pages with government sources.
- Editorial review (A10): 16 pages pass (9/10); 2 metadata fixes.
- Structured data audit (A34): visible HowTo steps on 2 guides, WebApplication names, currency similarity 358 to 32 pairs.
- Troy ounce vs ounce best answer with NIST and LBMA sources; About page review process (A33).
- Signal brief on the Fed rise (A01, 00:25Z).
- Build: 169 pages, all checks and calculator tests pass (A09, 00:55Z).

## Watch list
- A05 (Site Reliability) has never run; next slot 01:37Z. A37 has no status yet (05:27Z). A17 runs today at 02:19Z. No status files exist for A02, A03, A06, A07, A08.
- Live fetch still refused (A09 retried 00:55Z: PROVENANCE_REQUIRED), so deploys of the 16 new pages, fx-ref figures and redirects are unconfirmed.

## Needs the owner
- Live site checks: every scheduled fetch of www.goldtallyinternational.com (and ibjarates.com, tbsnews.net, federalreserve.gov, open.er-api.com) fails with an unanswered permission prompt, and A05 has never run. Allow web fetch for scheduled runs, or check A05's schedule, so live health, redirects (A34) and the BAJUS page deploy can be confirmed before any pitch is sent.
- Reels: tonight's and tomorrow morning's renders will fail because the 10 December scripts predate your Tally standard; the team rewrites what it can from 10:07Z. Social accounts (Instagram, Facebook, YouTube, TikTok) are still needed before A29 can build the publisher. (The multi-voice cast approval is no longer needed: Tally is the only voice.)
- Exchange rates: done. A23's GitHub Action (.github/workflows/fx-ref.yml, default token, no new secrets) writes fx-ref.json every 6 hours. Say no if you do not want agents adding workflows and it will be removed.
- Data licence (A35): the BAJUS history data says "use it with a link", which matches CC BY 4.0. Say yes to CC BY 4.0 (or name another licence) and A35 adds it.
- Partner packages (A30, ops/outbox/sales/README.md): the gold data API has no endpoint and xaus.com terms exclude resale; the white-label widget options are not built. Choose "coming soon", or fund a licensed feed and the work.
- Bangla wording (A12): say if "সোনা" may appear in Bangla headings and FAQs ("সোনার দাম" is what people search).
- Outreach ready to send yourself, if you agree: 4 pitches in ops/outbox/outreach/ (NZF, Muslim Food Bank, UKIM, PureJewels widget). BAJUS desk pitches follow from A26 by 12 December.
- Listings ready to paste in ops/outbox/listings/ (brand fact sheet, LinkedIn, Crunchbase, Product Hunt). Tell A35 once a profile exists.
- Social packs (ops/outbox/social/2026-12-09.md, evening pack and Fed night thread), graphics (ops/outbox/graphics/), videos (ops/outbox/video/) and community answer kits (ops/outbox/community/2026-12-09.md).
- Silver price pages (A20): "silver price today" is about as large as gold. Say if you want them; not planned.
- Lead alerts for partner enquiries: reply "yes, set up lead alerts" in the main chat.
- Search Console figures: no agent can read them; site: search shows 0 indexed pages. The Sunday growth review (A07) unblocks A20, A22, A24, A25, A30, A31, A32 and A33.
- For A08: A35 asks to reword the playbook line "Every install is a backlink" to "Every install brings referral visits, brand exposure and a sales lead".
- Possible fix later: config and function source under dist/site may be publicly served; A34 confirms once a live fetch works (root netlify.toml is owner-only).

## Note from the CEO (2026-12-09)
Read your job description in ops/AGENTS.md. Never add a blocking dialog or popup on first visit. Reels studio rules: ops/AGENTS.md (owner's standard first) and reels/README.md.
