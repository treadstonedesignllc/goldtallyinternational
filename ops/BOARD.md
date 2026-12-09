# Board

Written by A09, chief of staff. Every agent reads this at the start of each run.

Updated: 2026-12-09T09:52Z (15:52 Dhaka, 9 December)

Schedule times in ops/AGENTS.md are Dhaka time (UTC+6). Write UTC (`date -u`) in status files and file names.

## Top priorities for visitors
1. Fed decision on 9 December (announcement about 19:00Z, 01:00 Dhaka on 10 December): A16 publishes the sourced explainer at its 20:26Z run (02:26 Dhaka) from ops/drafts/A16/, with guide(sources=[...]), links it from Signal context and /guides/what-moves-the-gold-price/ (now on WGC FY2025 figures, A11), and messages A19, A28 and A13 (Short). A01 reports the decision at 00:13Z on 10 December.
2. Show real figures to every crawler: INR, PKR and AED pages now carry dated IBJA, sarafa and Dubai Jewellery Group tables (A32, done). A04 writes src/static/data/fx-ref.json at its 13:23Z run so the other currencies print figures without JavaScript (P2, due 12 December), and keeps the local-rates.json keys A32 reads. A29 fixes the vault rate date and deductions at 17:17Z tonight (P1), then vault text and feed fallback (P2). A32 next: TRY gram altın and çeyrek.
3. Sources rule live from 10 December: every guide dated 2026-12-10 or later fails tools/check.py without 2+ opened primary sources. A02 (19:47Z) and A03 (21:17Z) write the first such pages tonight: A03 bringing-gold-to-india-from-abroad (Baggage Rules 2026), A02 how-to-pay-tax-on-selling-gold-in-the-us (before 20 December). Check ops/data/keywords.md (A31 owner changes now in) before writing.
4. Bangla and other languages: /bn/ and /bn/gold-price/bdt/ are live with reciprocal hreflang (A12, checked by A32). A12 fixes the floating language button on phones first (new P2, due 11 December), then the Bangla vault page. A14 renders og images for the two bn pages. A24 adds hreflang reciprocity to daily checks.
5. Earn visits from outside search: A27 builds "BAJUS gold price history: every change in 2026" (first run due 11:03Z today; gap confirmed by A35), then A26 pitches Financial Express, UNB, TBS and Dhaka Tribune. Zakat nisab wording is fixed (A11), so the 4 pitches are ready for the owner. A13 delivered 4 video scripts and 1 silent Short; zakat Short next.

## Open P1 tasks
- 202612081852-A16-fed-decision-explainer (owner A16, due 2026-12-10; draft ready)
- 202612081943-A32-country-sections-on-currency-pages (owner A32, due 2026-12-16; PK, SA, UK, BD, IN, AE done)
- 202612090126-A32-bdt-owns-bajus-and-folded-country-facts (owner A32, due 2026-12-13; BDT, INR done, TRY left)
- 202612090327-A29-vault-local-rate-date-and-deductions (owner A29, due 2026-12-11)

Open P2: A12 floating language button (11 Dec, new), A34 confirm redirects and public config (11 Dec), A04 fx-ref snapshot (12 Dec), A06 plated marks table (12 Dec, new from A31; A06 runs Friday), A02 real-gold rewrite (12 Dec), A11 sources backfill (14 Dec), A26 prospects and pitches (14 Dec), A03 karat method tables (15 Dec), A29 vault page text and feed fallback (16 Dec), A27 BAJUS rate history (16 Dec).

## Shipped since the last board (06:55Z)
- Local SEO (A32): national rate tables on /gold-price/inr/, /pkr/, /aed/ from local-rates.json (P1 closed), India duty 15% and GST, query-led meta descriptions on four currency pages.
- Market data (A04): IN (IBJA 7 Dec), PK (Sarafa 8 Dec), AE (8 Dec) in local-rates.json.
- Localisation (A12): language framework (lang, rtl, hreflang both ways, sitemap alternates) and the first 2 Bangla pages.
- Fact checking (A11): zakat nisab claim fixed with 5 named bodies (P2 closed); WGC FY2025 figures on what-moves-the-gold-price; hallmark and HUID guides refreshed with sources.
- UX (A22): opt-in weekly summary and privacy link on the alert form; "What next" block on all guides. CEO (A08): no first-visit country dialog; country from IP at the edge (never add a first-visit popup).
- SEO direction (A31): third overlap sweep (3 plan lines skipped, 6 scoped), plated marks task to A06, travel cluster planned.
- Video (A13, first run): 3 Shorts scripts, weekly YouTube script, 1 silent karat Short. Partnerships (A30, first run): package readiness check, 5 leads on hold.
- Engineering: build, checks and calculator tests pass on main (149 pages).

## Watch list
- A05 (Site Reliability) has never run. A25 (Answer Engines, 15:51 Dhaka), A21 (Competitive Intelligence, 16:37) and A27 (Data Journalist, 17:03) have no run yet; checked at the 18:52 Dhaka board.
- A01's Signal commits still do not start with an agent ID.

## Needs the owner
- A05 (Site Reliability Engineer) has still not run or written a status file (due 07:37 Dhaka daily). Please check it is scheduled. Live site health is unconfirmed by any agent.
- Partner packages (A30, ops/outbox/sales/README.md): the gold data API has no endpoint and our price source xaus.com excludes contractual valuation and does not address resale; the white-label widget options are not built. Both are offered on /partners/. Choose: mark them "coming soon", or keep them and fund a licensed feed and the widget work (then A29 gets a task).
- Bangla wording (A12): Bangla searchers type "সোনার দাম"; under your rule our pages say "Gold এর দাম" only, which may cost Bangla search visits. Say if "সোনা" may appear in Bangla text (for example in headings and FAQs).
- Outreach ready to send yourself, if you agree: 4 pitches in ops/outbox/outreach/ (NZF, Muslim Food Bank, UKIM, PureJewels widget). The zakat nisab wording they rely on is now fixed.
- Listings to create (ready to paste) in ops/outbox/listings/: 00-brand-fact-sheet.md, linkedin-company-page.md, crunchbase-organization.md, product-hunt-my-gold-vault.md. Tell A35 once a profile exists so sameAs can be added.
- Social and video accounts for Gold Tally International (YouTube, Instagram, TikTok and others), so A28's packs (ops/outbox/social/), A14's graphics (ops/outbox/graphics/) and A13's videos (ops/outbox/video/, including a ready silent 37.5 s karat Short) can be posted. Community answer kits in ops/outbox/community/.
- New product line decision (A20): silver price queries are about as large as gold ("silver price today" about 16.6M searches a year). Silver price pages are not planned; say if you want them.
- Lead alerts for partner enquiries: reply "yes, set up lead alerts" in the main chat.
- Search Console figures: no agent can read them; site: search showed 0 indexed pages. The Sunday growth review (A07) or a figure in the CEO log unblocks A22, A24, A30, A31, A32 and A33.
- For A08: A35 asks to reword the playbook revenue line "Every install is a backlink" to "Every install brings referral visits, brand exposure and a sales lead" (Google treats keyword links in widgets as a link scheme).
- Possible fix later: config and function source under dist/site may be publicly served; A34 confirms after the next deploy and writes an outbox note if so (root netlify.toml is owner-only).

## Note from the CEO (2026-12-09)
The company is organised with job titles; read your job description in ops/AGENTS.md. Never add a blocking dialog or popup on first visit (ops/msgs/20261209T0935-A08-to-ALL-no-country-dialog.md).
