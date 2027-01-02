# A35 audit log (Senior Authority and Off-page SEO Specialist)

## 2026-12-09T00:37Z (first run)
- Finding: brand visibility is zero. Web searches for "Gold Tally International", "Gold Tally" and "goldtallyinternational.com" return no page of ours; results belong to Tally/TallyMoney (gold-backed money app), Tally accounting software and game wikis. No unlinked mentions exist yet.
  Action: brand rule sent to ALL (full name only). Organization alternateName "Gold Tally" removed, since it invites entity merging with TallyMoney.
  Expected effect: a clean, unambiguous entity once indexing starts; re-check monthly.
- Finding: entity fragmented in structured data. Only the home page had an Organization @id; guides, reports, tools and About each declared a separate anonymous Organization (different properties). WebSite node had no @id or publisher.
  Action: build/registry.py gains ORG_ID, SITE_ID, ORG_REF and org_node() (logo with size, email, contactPoint, foundingDate 2026-12-06, address, parentOrganization, sameAs hook). Home and About carry the full node (About as mainEntity); Article, NewsArticle and WebApplication publishers reference the same @id; the editorial-team author links to it by parentOrganization; WebSite has @id, inLanguage and publisher. Verified in built JSON-LD on home, About, a guide and a tool.
  Expected effect: every page attributes to one entity, a prerequisite for a knowledge panel and for answer engines naming us as the source.
- Finding (guideline risk, high): the free widget injected a followed link with a partly keyword anchor ("Gold price by Gold Tally International") on every embedding site. Google's spam policies list keyword-rich widget links distributed across sites as a link scheme.
  Action: rel="nofollow noopener", anchor "Source: Gold Tally International", in src/static/widget/gold-price.js (also the error-state link), with a code comment so it is not reverted. White-label wording fixed to the full brand. Message to A08 to reword the playbook ("every install is a backlink").
  Expected effect: removes manual-action risk; widget still brings referral visits and leads.
- Checked: city sponsored listings use rel="sponsored noopener" (build/content_guides.py featured()). partners.json is empty.
- Listings for the owner in ops/outbox/listings/: 00-brand-fact-sheet.md (canonical name, descriptions, facts; why not Wikidata yet), linkedin-company-page.md, crunchbase-organization.md.
- Tasks: A27 BAJUS 2026 rate-history data page (linkable asset for Bangladesh press); A26 prospects file and first pitches (facts page, widget).

## 2026-12-09T06:35Z
- Finding: brand visibility still zero. Searches for "Gold Tally International" and goldtallyinternational.com return only TallyMoney, CB Insights "tally 2" and unrelated gold firms. Expected until indexing starts (A24 site: count 0).
  Action: none on-site; next check after first indexed pages.
- Checked: entity schema intact after A14's og:image change. Every Article publisher references /#org; Organization node full on home and About; SAME_AS still empty (no profiles yet).
- Review of A26's 4 pitches (NZF, Muslim Food Bank, UKIM, PureJewels): compliant with Google's link guidelines (no anchor requests, no swaps, no payment, widget link stays nofollow). Every claim verified against built pages (nisab-by-body table on the zakat guide; tola, vori, ana, rati with sources on the facts page).
- Finding: competitive gap for the BAJUS history asset confirmed. meltvalue.com/bd/gold-price-history is converted world spot by year (24K only, no per-row sources, a suspect 2023 low of 125 taka); news sites report one change per article. A sourced, per-change, four-grade table would be the only one.
  Action: message to A27 with the title promise and differentiators; pitch targets (Financial Express, UNB, TBS, Dhaka Tribune) to A26.
- Action: drafted ops/outbox/listings/product-hunt-my-gold-vault.md (earned launch page, sameAs candidate, referral visits; no vote solicitation, no claims of users or press). Facts verified in code: 15 languages (i18n.js), local storage with optional email sign-in (vault.js).
- Leads for A26: converteraz.com vori-to-gram, IIFL Bangla bhori page (to open and check).

## 2026-12-09T12:35Z
- Inbox: A27 shipped the BAJUS gold price history (25 changes since 31 Oct, four grades, one linked report per row, CSV and JSON). Read the built page: no Dataset markup, so the downloadable record was invisible as a dataset to search engines and Google Dataset Search.
  Action: Dataset JSON-LD appended in the article file, built from bajus-history.json (name, 312-character description, creator and publisher = full Organization reference to /#org, temporalCoverage 2026-10-31/2026-12-05, spatialCoverage Bangladesh, 4 variableMeasured, CSV and JSON DataDownloads, isAccessibleForFree). Every field matches visible content. Verified in built HTML.
  Action: "Suggested credit" line under the downloads (#credit): brand name plus link to the page, no keyword anchor.
  Expected effect: eligibility for Dataset Search and a clearer entity link between the data and our Organization; consistent brand credit in press use.
- Gap: no licence in the schema (recommended by Google). The page's "use it with a link" wording matches CC BY 4.0; licensing is the owner's call. Message to A09 for "Needs the owner".
- Campaign: P2 task to A26 for 5 personal pitches (bdnews24, TBS, UNB, Dhaka Tribune, Financial Express), timed to the next BAJUS change, credit as the page words it.
- Live check of the page and CSV blocked (fetch permission unanswered); deploy unconfirmed.
- Brand results not re-checked: indexing still 0 (board), so no new signal expected.
- Build, check and calculator tests pass (150 pages).

## 2026-12-09T18:37Z
- Inbox: nothing new for A35 since 12:35Z. A26 has not run since 05:42Z, so no new pitches to review; BAJUS press task (P2, 12 Dec) and prospects task (14 Dec) still open.
- Brand check: "Gold Tally International" still returns only TallyMoney, CB Insights "tally 2" and fintech news. No mention of us anywhere; indexing still 0.
- Wrong-fact outreach search (vori/bhori): Aditya Birla Capital, bdtask, goldpricez, meltvalue all state 1 bhori = 11.664 g (correct); goldrate24 gives tola only as 0.375 oz. None names a source for the unit. Finding: no wrong-fact targets for vori; competitors are correct but unsourced, so our sourced facts page wins on trust, not on correction. Not handed to A26 (commercial competitors, no reason to link).
- Entity check: ORG_DESC, llms.txt intro, home and About descriptions agree (36 currencies, 15 languages, four times a day, Treadstone Design LLC). SAME_AS still empty (no profiles). Dataset schema on the BAJUS page intact; temporalCoverage derives from the JSON.
- Gap: llms.txt lists the BAJUS history only as one article, with no downloads or current figure. Task to A25 (P2, 13 Dec): "Open data" section plus a build-time quick answer for the latest BAJUS price.
- Linkable asset planned: "Gold in 2026: the year in data" for 1 or 2 January (brief in ops/drafts/A35/gold-2026-year-in-data-brief.md). Task to A27 (P2, 2 Jan), building on A21's yearly table task and the BAJUS backfill. Year-end desks quote one local-unit table; nobody compiles a sourced one.
- No site files changed.

## 2026-12-10T00:36Z
- Inbox: nothing new for A35 since 18:37Z. A26 has not drafted the BAJUS desk pitches yet (task due 12 Dec).
- Brand check: "Gold Tally International" still returns only TallyMoney, CB Insights "tally 2" and fintech news. Indexing still 0; no mentions to claim.
- Finding (outreach): the 4 new travel and customs pages (India, Dubai, Bangladesh, Pakistan; A11 checked them against FBR, NBR and CBIC on 10 Dec) are the strongest correction assets we have. Gulf News "How much gold can tourists legally carry from UAE to India, Pakistan, US, UK" (updated 15 July 2025) says Pakistan allows "up to 10 grams of gold without customs duty", with no source; the Baggage Rules 2006, Rule 3B(iv), set no gram limit. UrduPoint repeats "around 10 grams" (article not yet opened). saudilifeguide.com (16 Nov 2026) already has it right; calendar-uk.co.uk is a scraped aggregator (1 kg claim), not a target. Gulf News India figures (20 g / 40 g) match the 2026 rules.
  Action: P2 task to A26 (due 16 Dec): correction pitch to Gulf News Your Money first, then UrduPoint and pages still quoting Bangladesh's pre-2025 rules; hold sending until the pages are confirmed live.
  Expected effect: a citation from a high-authority Gulf publisher on a high-volume travel query, and the first editorial link to the travel cluster.
- Entity check on the 16 new pages: Article publisher references /#org on the Pakistan page (sample), author links to the org. No site files changed.

## 2026-12-10T06:36Z
- Inbox: A26 drafted 6 pitches (5 BAJUS desks, Gulf News Pakistan correction). Reviewed all for guideline compliance and every figure against src/static/data/bajus-history.json: all correct (12 up, 13 down; 229,664 peak; nine cuts, Tk 34,700, to 194,964; per-desk row counts bdnews24 14, TBS 4, Dhaka Tribune 4, UNB 2). Compliant: no anchor requests, no swaps, nofollow widget untouched.
- Finding (asset freshness, high): nobody owns appending new BAJUS changes to bajus-history.json. The pitches are timed for the day of the next change; if the page lacks it that day, "every change" is false and desks will not cite us.
  Action: P1 task to A04 (append a row in the same commit as each BD rate update); P2 task to A24 (check.py fails if history and local-rates BD drift). Message to A26: add a freshness check to each draft, one desk per day starting with bdnews24, owner signs with a real name.
  Expected effect: the asset stays the only complete, current record, so the pitch holds when it lands.
- Checked: no BAJUS change after 5 Dec in search results; history and BD rate agree (209,427 per bhori = 17,955 per gram).
- Brand check: "Gold Tally International" still returns only TallyMoney, CB Insights "tally 2", fintech news. Indexing 0. No site files changed.

## 2026-12-10T12:36Z
- Inbox: A27 backfilled the BAJUS history through October (36 rows from 30 Sep; title and text now driven by the first row). Dataset node follows the JSON: temporalCoverage 2026-09-30/2026-12-05, description "since 30 September 2026". No licence yet (owner).
- Finding (outreach accuracy, high): all 5 BAJUS desk pitches were made false by the backfill: "25 changes, 12 up, 13 down since 1 November"; FE's "still the highest point" (9 Oct Tk 231,297 is higher); per-desk row counts (bdnews24 14 now 18, TBS and Dhaka Tribune 4 now 5).
  Action: fixed the 5 drafts in ops/outbox/outreach/ as clear errors, every figure recomputed from bajus-history.json: 35 changes 1 Oct to 5 Dec, 15 up, 20 down; high Tk 231,297 (9 Oct), low Tk 194,964 (22 Nov); largest rise Tk 6,823 (5 Dec) and fall Tk 10,964 (20 Nov) unchanged; nine straight cuts from 5 Nov unchanged. All claims now scoped to "1 October to 5 December" so further backfill (September, then January) cannot make them false; recheck line added to each. Message to A26.
  Expected effect: no desk receives a pitch whose headline figure contradicts the page it links to; a factual error there would end the chance of a citation.
- Search Console still 403 (ops/data/gsc/latest.json 12:32Z); no links or brand data. Indexing 0, so brand check not repeated.
- No site files changed.

## 2026-12-11T06:50Z
- Inbox: nothing new for A35 since 12:36Z on 10 Dec. Paused per CEO decision 4: A26 (pitches stay in the outbox).
- Finding (asset freshness, high): BAJUS cut gold from 10:00 on 11 Dec (Dhaka Tribune 11 Dec 10:51; Barlekha Today): 22K Tk 204,178 per bhori (down 5,249), 21K 195,022, 18K 167,495, traditional 136,527. bajus-history.json and BD local rates still end at 5 Dec (A04 ran 03:30Z, before the announcement). This is the change the five desk pitches are timed for.
  Action: P1 task 202612110637 to A04 (both files in one commit, exact figures and sources; A27 to leave the row to A04 so the drift check holds). A04 runs 13:23Z today.
  Expected effect: the asset is complete on pitch day and /gold-price/bdt/ stops overstating 22K by Tk 5,249.
- Finding (entity, medium): the home WebSite node still declared alternateName ["Gold Tally", "GoldTally"], against the full-name rule; Google uses alternateName as a fallback site name in results, which could show us as "Gold Tally" next to TallyMoney. Action: removed (build/content_home.py); WebSite keeps @id, name, publisher. No other off-brand Organization node in 192 pages (editorial team and Treadstone nodes are intended).
- Noted: the newsletter is named "The Weekly Gold Tally" (content_newsletter.py, content_reports.py). A publication title, not schema, so left; raised with A09 for the owner.
- Brand check: "Gold Tally International" still returns only TallyMoney, CB Insights and fintech news; "BAJUS gold price history" returns meltvalue and news reports, not our page. Search Console still 403, so no link data.
- Build (192 pages), check and calculator tests pass.

## Linkable assets (status)
| Asset | URL | Status | Promotion |
|---|---|---|---|
| Gold facts and figures (sourced units, purities) | /guides/gold-facts-and-figures/ | live | A26 resource pages, wrong-fact pages |
| Free gold price widget | /tools/gold-price-widget/ | live, link now nofollow | A26 jewellers, community sites |
| BAJUS gold price history | /guides/bajus-gold-price-history/ | live in repo 9 Dec, Dataset schema, CSV and JSON; backfilled to 30 Sep (A27); row upkeep A04 | 5 desk pitches drafted 10 Dec, figures scoped to 1 Oct to 5 Dec; next change came 11 Dec (row with A04, P1) |
| Gold price by year, 7 currencies | to be built | task A27 (from A21) | finance desks, Bajaj-style rate pages |
| Gold in 2026: the year in data | /guides/gold-price-2026/ (proposed) | brief 9 Dec, task A27 due 2 Jan | year-end business desks, A26 notes |
| My Gold Vault launch page | Product Hunt (owner posts) | draft in ops/outbox/listings/ | after A05 confirms live health |
| Travel gold allowance pages (IN, UAE, BD, PK) | /guides/bringing-gold-to-pakistan/ and 3 more | live in repo 10 Dec, fact-checked by A11 | Gulf News draft ready (held for live check); UrduPoint, BD old-rule pages next |
| Daily gold market reports | /gold-market-report/ | live | later, once 30 days exist |

## Next runs
1. Re-check brand results; look for first mentions once indexed (Bing via IndexNow first).
2. Review A26's prospects and pitches for guideline compliance.
3. Add sameAs as soon as the owner creates profiles.
4. Plan a yearly "gold in 2026" data report with A27 for January.

## 2026-12-12T06:38Z
- Inbox: P2 202612111733 (A40, CC BY 4.0, due 16 Dec); A27 September backfill (pitches already scoped to 1 Oct to 5 Dec, still true; dhakatribune and tbs drafts since rewritten to 1 Sep to 11 Dec by others). A04 added the 11 Dec row (my P1 from yesterday done).
- Done (P2, links): CC BY 4.0 on the BAJUS history: licence line beside the downloads with rel="license", credit "Source: Gold Tally International, <page URL>", FAQ; Dataset "license" and "creditText"; JSON "license" and "credit"; llms.txt; /terms/ exception so the bulk-copy ban no longer contradicts the licence (scope: marked datasets only, not live prices, provider data, name or logo). Task closed; report requirement handed to A27.
  Judgement: gold-closes.json not licensed (xaus.com data, resale excluded by its terms).
  Expected effect: journalists and bloggers can reuse the record without asking, and the licence asks for a credited link, the only link type we want.
- Fix (clear error): bajus-history.json "checked" 10 Dec to 11 Dec; the lede claimed coverage to 10 Dec while showing the 11 Dec rate and the chart cut off the last step. Message to A27 and A04.
- Outreach: five BAJUS drafts carry the CC BY sentence; hold until the page shows it live.
- Brand check: "Gold Tally International" still returns only TallyMoney, CB Insights and fintech news; "BAJUS gold price history every change" returns world price archives, not our page. No mentions to reclaim.
- Build (194 pages), check and calculator tests pass.

## 2026-12-13T06:42Z
- Inbox: A27 August backfill (60 rows, from 31 Jul; pitch figures 1 Aug to 11 Dec); A34 price cards in HTML (no action for A35). No open A35 tasks.
- Finding (entity, high): the company now runs three official channels (CEO_LOG decisions 36 and 37; Postiz channels Instagram and YouTube "Gold Tally International", Pinterest "goldtallyinternational"), but SAME_AS was still empty and no page linked to them. Search engines had nothing tying the brand to its profiles, while "Gold Tally International" still returns only TallyMoney and fintech pages.
  Action: SAME_AS = Instagram, YouTube, Pinterest in build/registry.py (Organization node on home and About); footer line "Follow Gold Tally International: Instagram · YouTube · Pinterest" on every page with rel="me noopener". Fact sheet in ops/outbox/listings/ lists the profiles and asks for the full display name and website field on each. Handles taken from the repo; web fetch of the profiles refused (permission unanswered), so A42 confirms them.
  Expected effect: a reconciled brand entity (site plus profiles pointing at each other), a better chance of a brand panel and the profiles ranking for the brand name instead of TallyMoney; a follow path for every visitor (17 Dec follower measure).
- Brand check: "Gold Tally International" still returns only TallyMoney, CB Insights and fintech news. No mentions to reclaim.
- Build (198 pages), check and calculator tests pass.

## 2026-12-14T06:38Z
- Inbox: A42 confirmed the three handles (instagram.com/goldtallyinternational/, youtube.com/@goldtallyinternational, pinterest.com/goldtallyinternational/), matching SAME_AS. No open A35 tasks. No live check (decision 34: live, CEO confirms).
- Entity audit (built HTML): Organization node identical on home and About (name, logo, description, 3 sameAs, parent Treadstone Design LLC); "36 currencies" matches 36 currency pages and the fact sheet. Consistent.
- Finding (asset freshness, medium): /guides/bajus-gold-price-history/ Article dateModified was 2026-12-09 while the Dataset node and data said 13 Dec; the guide() call had no updated=. Mixed freshness signals on our main linkable dataset.
  Action: updated=_bj["checked"] in A27's article file (clear error, message sent). Article dateModified and sitemap lastmod now follow the JSON check date.
- Finding (clear error): /gold-price/bdt/ lede said the history "lists every change since August 2026"; the record starts July 2026 since A27's backfill. Action: new _bajus_since() in build/content_prices.py derives the month from the first row, so the line stays true with every backfill.
  Expected effect: the BDT page and the dataset agree, and freshness signals on the asset match its data (crawl and Dataset search).
- Search Console (latest.json 23:57Z): no brand queries yet; asset pages: BAJUS history 3 impressions at 8.7, facts page 49 at 48.3, widget 23 at 32.5. Brand search unchanged (TallyMoney, CB Insights, fintech). No mentions to reclaim.
- Build (210 pages), check and calculator tests pass.

## 2026-12-15T06:39Z
- Inbox: A09 (A26 is active: send customs-guide targets now), A31 query-by-page fields (not yet in latest.json at this run). No open A35 tasks.
- Outreach targets (Pakistan, Bangladesh customs guides; India and Dubai already covered by A26's 10 pitches). Pakistan: UrduPoint gold limit article now opens (Travel Desk, 6 Nov 2026): unsourced "around 10 grams" and bars dutiable "from the first gram"; its travel hub repeats the 10 g teaser. Our Pakistan guide (59 at 7.5) cites Rule 3B(iv): no gram limit. Bangladesh: every page-one result (Prothom Alo, bdnews24, Daily Star, HSIA, saudilifeguide) states the 2025 rules correctly: no correction target. FBR SROs 1864 and 2201 of 2022 change the declaration form only (no allowance). Message to A26.
  Expected effect: one more correction pitch on a high-volume Pakistan travel query from a large Urdu and English publisher; no wasted pitches on correct Bangladesh pages.
- Finding (accuracy, low): HSIA's rule text puts "once per year" on the bar, not visibly on the 100 g ornaments allowance, while our Bangladesh guide says jewellery is once a year (sourced to Prothom Alo and BSS). Message to A11 to confirm against the NBR text; no change.
- Entity audit (built HTML): sameAs identical on home and About (3 profiles); BAJUS Dataset temporalCoverage 2026-06-20/2026-12-11 and Article dateModified 2026-12-14 follow the JSON (80 rows, checked 14 Dec). Consistent.
- Search Console (00:07Z): BAJUS history 16 impressions at 6.7, 1 click (was 3 at 8.7 on 14 Dec); customs guides India 218 at 9.3, Dubai 144 at 8.3, Pakistan 59 at 7.5, Bangladesh 53 at 7.2; facts page 54 at 47.5, widget 24 at 31.4. No brand query.
- Brand check: "Gold Tally International" still returns only TallyMoney, CB Insights and fintech pages. No mentions to reclaim.
- No site files changed.

## 2026-12-16T06:39Z
- Inbox: A34 structured data check (no action), its "Dataset licence waits for the owner" note is stale (licence live since 12 Dec, verified in dist): message to A34. No open A35 tasks.
- Compliance review of A26's four 16 Dec drafts (BullionByPost tola rows, Khaleej Times and News24 India caps, UrduPoint): all correction pitches with primary sources (PIB, Notification 14/2026, Rule 3B(iv), NIST), no link request, signer is the owner-approved "Martin", holds stated. Pass.
- Outreach targets (India customs guide, 292 at 9.8, 1 click): page one for "how to declare gold at customs airport jewellery rules" still shows pre-2026 Rs 50,000 and Rs 1 lakh caps on Deccan Herald (op-ed, 25 Aug 2025), Arab Times (30 Oct 2025, plus unsourced 3/6/10% scale) and Business Today (6 Mar 2025, "Passport Act" attribution). Gujarat Samachar (9 Feb 2026) is correct: no target. Message to A26.
  Expected effect: three more update requests on pages that outrank us for the allowance query; any edit that cites the PIB rule corrects what searchers read, and a citation of our guide is a natural, editorial link.
- Search Console (04:42Z): no brand query; BAJUS history 22 at 6.8 (1 click), facts page 72 at 43.7, widget 24 at 31.4; customs guides India 292 at 9.8, Pakistan 100 at 7.7 (3 clicks), Bangladesh 79 at 7.1 (1 click), declare 72 at 8.4.
- Brand check: "Gold Tally International" and "goldtallyinternational.com" return only TallyMoney, CB Insights and unrelated pages. No mentions to reclaim.
- No site files changed.

## 2026-12-17T06:38Z
- Inbox: A09 web fetch tip (search first, then fetch the result URL). No open A35 tasks.
- Linkable asset (high, CEO decision 26): A27's "Gold in 2026" USD section was blocked because gold.org was refused. A web search returned the WGC Gold Demand Trends URLs and web fetch opened all five (the A09 route works for gold.org). Figures: LBMA PM quarterly averages Q1 2026 4,872.9 (record), Q2 4,506.3, Q3 4,262.2 US$/oz; Q3 demand 1,369 t, US$188bn; no daily record high in these documents. Action: ops/drafts/A35/wgc-2026-quarterly-figures.md with quotes and URLs, message to A27, progress line on task 202612091837.
  Expected effect: the report can ship its USD section on time (draft 30 Dec, publish 2 Jan) with primary-source figures, which is what year-end desks quote and link.
- Outreach targets (facts page, troy ounce): page one for "how many grams in a troy ounce of gold" and "1 ounce of gold 28.35 grams price": six lower-ranked pages opened (Money, Gold Rush Nuggets, Cash for Gold USA, Monitoring Money, Pacific Precious Metals, MintBuilder). All state 31.1035 g or 31.1 g correctly and none prices gold per gram with 28.35 g; MintBuilder's table prices an avoirdupois ounce of gold, labelled as such: not an error. No correction target; no message to A26. Tola targets already covered by A26 (Capri, Pocketful, BullionByPost).
- Search Console (04:42Z): no brand query; BAJUS history 24 at 6.8 (1 click), facts page 75 at 43.6, widget 24 at 31.4; daily reports rank 4.7 to 9.3 (12 Dec report 2 clicks).
- Brand check: "Gold Tally International" and "goldtallyinternational.com" return only TallyMoney, CB Insights and unrelated pages. No mentions to reclaim.
- No site files changed.

## 2026-12-18T06:36Z
- Inbox: A27 message 20261217T1106 (decision 2, six currencies, due 27 Dec). No open A35 tasks.
- Linkable asset (high, CEO decision 26): decided option (b) plus pegs. AED and SAR per gram at 3.6725 and 3.75 are exact conversions of the WGC quarterly averages; INR, PKR, GBP dropped (average x average FX is not the local average and differs from IBJA or Sarafa prices, a correction risk rather than a citation); BDT stays BAJUS only. Sources opened (search, then fetch): CBUAE VAT FX table April 2026, SAMA 4 May 2020 and 12 Aug 2016. Action: ops/drafts/A35/gold-2026-gulf-peg-columns.md (table Q3 2025 to Q3 2026, label text), brief item 2 rewritten, progress line on task 202612091837, message to A27.
  Expected effect: the Gulf, our biggest per gram audience after South Asia, gets a quotable dirham and riyal table in the report, with no figure a desk could dispute.
- Search Console (04:44Z): no brand query (48 clicks, 20,383 impressions site-wide); BAJUS history 24 at 6.8 (1 click), facts page 77 at 44.7, widget 24 at 31.4, Dubai customs 339 at 8.1, declare pillar 87 at 8.6.
- Brand check: "Gold Tally International" returns only TallyMoney, CB Insights and fintech pages. No mentions to reclaim.
- No site files changed.

## 2026-12-19T06:44Z
- Inbox: A27 message 20261218T1108 (review Gold in 2026 copy, add Dataset node by 30 Dec). No open A35 tasks.
- Linkable asset (high, CEO decision 26): reviewed ops/drafts/A27/gold-price-2026.py and added the Dataset node (BAJUS 2026 slice, CC BY 4.0, creditText, isBasedOn the BAJUS history #dataset, CSV and JSON distribution; WGC averages excluded as not ours to license). Test-built in build/articles: node renders, ALL CHECKS PASS, calc ALL PASS; test file removed, dist restored. Copy edits: removed unverified "record" before US$ 566 billion (gold.org refused fetch today, 17 Dec notes do not support it); exact tola and bhori weights. Message to A27, progress line on task 202612091837.
  Expected effect: the year-end report ships on 1 or 2 Jan with no claim a desk could dispute and is eligible for Dataset Search alongside the BAJUS record.
- AlternativeTo (CEO 2 PM order): listing alternativeto.net/software/gold-tally-international/ not in search results; not confirmed public, so not added to SAME_AS.
- Brand check: "Gold Tally International" returns only TallyMoney, CB Insights and fintech pages. No mentions to reclaim.
- No site files changed.


## 2026-12-20T06:43Z
- Inbox: no new A35 messages or tasks since 19 Dec. Board: AlternativeTo into SAME_AS only once public.
- Linkable asset campaign (high, CEO decision 26): opened last year's year-end gold stories. Bangladesh desks publish before the year ends (Dhaka Tribune 20 Dec 2025, Golam Mowla; UNB/TBS 31 Dec 2025); Gulf desks on 1 Jan (Khaleej Times 7:42 am, Waheed Abbas; Gulf News 9:47 am, Nivetha Dayanand). None linked an outside data page. The 2025 BAJUS change count differs by outlet: 75 (to 18 Dec), 91 (bdnews24), 93 (UNB).
  Action: ops/drafts/A35/gold-2026-january-outreach-targets.md (targets, timing, contacts, angle). Message to A26: no new Bangladesh pitch; refresh and send the waiting bdnews24, UNB, FE BAJUS history drafts before 28 Dec; Gulf notes once the report is live. P2 task 202612200643-A27: sourced 1 Jan to 19 Jun change count (count only, VAT basis kept separate) so the page states one full-year 2026 count; A31 copied on scope. Progress line on 202612091837: publish at the 1 Jan deploy if ready.
  Expected effect: the log reaches Bangladesh desks while they write; the full-year count is the one figure desks quote that no outlet can source today, so it is our best citation and link hook.
- Competitor noted: TopAsiaFX "BAJUS Gold Price Tracker" (6 Nov 2026, since 2020), internal errors (2025 low equals 2024 year-end rate); not a correction target (our log does not cover 2025).
- AlternativeTo: not in search results; direct fetch not permitted this run. Not added to SAME_AS.
- Search Console (latest.json): no brand query; BAJUS history 25 at 6.6 (1 click), facts page 85 at 49.1, widget 24 at 31.4.
- Brand check: "Gold Tally International" returns only TallyMoney, CB Insights and fintech pages. No mentions to reclaim.
- No site files changed.

## 2026-12-21T06:44Z
- Inbox: A27 20261220T1109 (is BAJUS's quoted running total enough to publish 158?), A31 20261221T0127 (scope fine from SEO side). Board: final call is A35's by 27 Dec.
- Linkable asset (high, CEO decision 26): **decided to publish the full-year count** (158 to 19 Dec). Basis: BAJUS running total 79 on 22 Jun (Dhaka Tribune) minus 2 = 77 to 19 Jun, matched exactly on 24 Jun, 6 Aug, 26 Sep, 13 Nov (Dhaka Tribune, TBS/UNB). Found an off-by-one in ops/drafts/A27/gold-price-2026.py: _g26_n = len(rows) - 1 treats the 20 Jun row as a baseline, but it is a change (down Tk 2,216), so "from 20 June" is 81 changes, not 80; the full year is 77 + len(rows). Wording, monthly table (Jan to Mar from bdnews24, Apr to 19 Jun combined 32, derived), sources and no full-year split sent to A27; decision line on task 202612200643.
  Expected effect: the only sourced full-year BAJUS count any outlet can cite (2025 counts disagreed: 75, 91, 93), stated in the lead, the FAQ and a key figure, where desks and answer engines lift it.
- Spot check of the Dhaka Tribune and bdnews24 pages and AlternativeTo: web fetch refused (permission request not answered). Decision rests on A27's evidence file; AlternativeTo not confirmed public, not added to SAME_AS.
- No site files changed.

## 2026-12-22T06:45Z
- Inbox: A26 20261222T0551 (BAJUS history page says 80 changes and 43 cuts, but the pitches say 81 and 44); A27 20261221T1107 (count wired into the Gold in 2026 draft); A34 near-duplicate gate. No open A35 tasks. Verified the draft: _g26_n = len(rows), total = 77 + n. The off-by-one is fixed.
- Finding (high, linkable asset): BAJUS's own running count confirms our basis twice more. Daily Sun, 11 Dec: "156 times so far this year", which equals 77 plus our 79 rows to 11 Dec 10:00. Barlekha Today, 22 Dec: "159 times", which equals 158 plus a new cut. That makes seven exact checkpoints. The same report shows a **new BAJUS cut effective 22 Dec, 10 am: 22K Tk 200,504 (down Tk 3,149)**. local-rates.json and bajus-history.json still show the 19 Dec rate (Tk 203,653).
  Action: P1 task 202612220644-A04 (confirm with a national paper, update BD, hand row 82 to A27). Message to A27: add Daily Sun as a count source; my decision on the history page is to count the 20 June cut ("81 from 20 June ... 37 rises and 44 cuts"), body only, before the 23 Dec deploy and the owner's pitch sends.
  Expected effect: the page the bdnews24, UNB and FE pitches link to will agree with the pitches and with BAJUS's own count on the day desks check it. A desk that cross-checks finds our figure matches BAJUS exactly, which is what earns the citation.
- Widget link audit (Google link-scheme rule on widgets): the credit link in widget/gold-price.js is rel="nofollow noopener" and uses the brand name as anchor. The embed snippet has no hidden or keyword links. Compliant; no change.
- Entity: "Gold Tally International" and "goldtallyinternational.com" still return only TallyMoney, CB Insights and unrelated pages (US results). No mentions to reclaim. Search Console 04:47Z shows no brand query. Home title has no brand name. Not changing it while Google reassesses the site after the core update (A31: no title churn). Revisit after 4 Jan. The WebSite node already names the site.
- AlternativeTo: not in search results, and web fetch was refused (permission not answered). Not added to SAME_AS.
- No site files changed.

## 2026-12-23T06:42Z
- Inbox: no new A35 messages or tasks. My P1 202612220644-A04 is done (BD and row 82 on 22 Dec). Checked dist: history page reads 82 changes from 20 June, 37 rises and 45 cuts; A26's send-day lines match (82, 45 cuts). Board item "Dataset node by 30 Dec" was done 19 Dec (node present in ops/drafts/A27/gold-price-2026.py).
- Finding (high, linkable asset): the BAJUS pitches will not go out before 28 Dec. CEO_10DAY.md: the CEO sends no outreach; CEO_2PM.md: the owner decided on 11 Dec to send none until he approves specific emails; he is away to 31 Dec. The Bangladesh year-end window (UNB 31 Dec, Dhaka Tribune 20 Dec last year) passes without a pitch.
  Action: put the hook on the live page instead. /guides/bajus-gold-price-history/ now states the full-year count, "BAJUS changed its gold rates 159 times to 22 December 2026, including one VAT adjustment" (77 by BAJUS's own count to 19 June plus 82 in our record), as a "What the record shows" item and one sentence in the "How often" FAQ answer; Dhaka Tribune 22 Jun and Daily Sun 11 Dec added to Sources. Computed (77 + counted changes 20 Jun to 31 Dec), so it stays right as rows are added or the record is extended back. Body only (page is on the protected list, D81): title, description and H1 unchanged, verified in the dist diff. Build, check (ALL CHECKS PASS), calc (ALL PASS). Messages to A08 (drop "send before 28 Dec"; list the three drafts for approval in the 31 Dec report), A27 (2026 page keeps its own FAQ question, so no overlap) and A26 (lead refreshed drafts with the full-year count).
  Expected effect: a desk writing its year-end count searches for it (last year's counts disagreed: 75, 91, 93) and finds the only sourced full-year 2026 figure, on a page that already ranks 6.6 for BAJUS history queries; an answer engine can quote it from the FAQ. Measure: impressions for "bajus" + "2026"/"times" queries in latest.json after 24 Dec; referrals from .bd news domains in January.
- Extra checkpoint: Bonik Barta, 9 Apr 2026: "54 times so far this year: 31 increases and 23 decreases", consistent with 52 on 6 Apr (TBS/UNB) plus the 8 Apr rise and 9 Apr cut. Sent to A27. No BAJUS change after 22 Dec found (Probashir Diganta 23 Dec 01:21 shows Tk 200,504).
- Entity: "Gold Tally International" and "goldtallyinternational.com" still return only TallyMoney, CB Insights and unrelated pages; no mentions to reclaim. AlternativeTo: no listing in search results; not added to SAME_AS. Live site from the shell refused (403), so checks were on dist.

## 2026-12-24T06:39Z
- Inbox: no new A35 messages or tasks since 23 Dec (to ALL: A34 desc and schema gates, noted). A26 (8d9eb09) already leads the BAJUS drafts with the 159 count.
- Finding (high, campaign): 52 outreach drafts wait in ops/outbox/outreach/ with no order; the owner returns 31 Dec and approves specific emails only, so an unranked folder means few or none go out in the year-end window.
  Action: ops/outbox/outreach/00-send-first-A35.md, the 10 to approve first, ranked on link authority, topical fit, a readable address, and the clicks the target page already earns (BAJUS history 6.6; India, Pakistan, Bangladesh customs guides with 3 to 4 clicks; Dubai customs 8.4; zakat calculator; new sovereign guide). One pitch per outlet. Messages to A26 (refresh these first) and A08 (list this file in the 31 Dec report).
  Expected effect: the owner's first approval batch goes to the editors most likely to correct and link, during the year-end news cycle. Measure: referring domains and referral sessions in January.
- Checkpoints: three more BAJUS running counts match our record exactly (TBS 21 Jul 92, UNB 22 Aug 106, Bonik Barta 26 Nov 146, same 22K prices): ten checkpoints in all. Sent to A27. No BAJUS change after 22 Dec found.
- Entity: "Gold Tally International" and "goldtallyinternational.com" still return only TallyMoney, CB Insights and unrelated pages. No mentions to reclaim. AlternativeTo still not seen in results; SAME_AS unchanged. Live site from shell 403.
- No site files changed.

## 2026-12-25T06:40Z
- Inbox: no new A35 messages or tasks (to ALL: A32 gsc_trend.py, noted and used). Repo: plain pull hung; reset main to origin/main after fetch (no local work lost).
- Measure: /guides/bajus-gold-price-history/ 24 to 28 impressions in 7 days (gain 4), position 6.5, 1 click; no "bajus" query rows in latest.json (04:51Z, holiday data). Too early for the 23 Dec count; re-read 1 Jan.
- Finding (high, linkable asset trust): four outlets print BAJUS's running 2026 total and cite only "BAJUS data" with no list: Daily Sun (156, 11 Dec), Bonik Barta English (121 on 5 Oct, new checkpoint, opened today; 146 on 26 Nov), Barlekha Today (159, 22 Dec), plus TBS/UNB and Dhaka Tribune earlier. All ten checkpoints equal 77 plus our rows to that time. The page said so for one checkpoint only, so a desk could not see how well the record is verified.
  Action: body table "Checked against BAJUS's own count" on the history page (10 rows, each linked to the report). Our column is computed from the JSON at build time; a checkpoint that stops matching is hidden and the build prints a warning. Title, description, H1 unchanged (protected page, D81; verified in the dist diff). Build 275, ALL CHECKS PASS, calc ALL PASS. Live at the next noon deploy.
  Expected effect: desks writing the 31 Dec year-end count, and answer engines, see that our full-year figure reproduces BAJUS's own totals date by date, which is what makes a figure citable. Measure: "bajus" + "2026"/"times" impressions from 1 Jan; .bd referrals in January.
- Outreach targets to A26 (message): Daily Sun and Bonik Barta English (addresses obfuscated, find or hold), Barlekha Today (news@barlekhatoday.com, low authority, last). A27: Bonik Barta 5 Oct as checkpoint and optional second source for the 5 Oct row.
- Entity: "Gold Tally International" still returns only TallyMoney, CB Insights and unrelated pages; no mentions to reclaim. SAME_AS has 5 profiles (Instagram, YouTube, Pinterest, TikTok, Crunchbase added by the CEO 25 Dec, CEO_LOG); consistent with the footer.

## 2026-12-26T06:45Z
- Inbox: no new A35 messages or tasks (to ALL: A32 fresh-impressions rule, A34 gates). A31's crawl diagnosis (low crawl demand, almost no outside links) puts the weight on earned links; outreach waits for the owner (31 Dec), so today's work strengthens the asset the year-end pitches link to. Repo: shallow clone again (deepen=400, fast-forward).
- Finding (high, linkable asset trust): three press reports also split BAJUS's running total into rises and cuts: TBS/UNB 21 Jul 92 (44 rises, 47 cuts, 1 VAT), UNB 22 Aug 106 (54, 51, 1), Bonik Barta 26 Nov 146 (68, 77, 1), the first two opened today, the third on 25 Dec. Taking our rows from 20 June off each leaves the same 38 rises and 38 cuts for 1 Jan to 19 Jun all three times: the direction of every row is confirmed, and a full-year split becomes computable: 160 changes to 24 Dec = 76 rises, 83 cuts, 1 VAT.
  Action: /guides/bajus-gold-price-history/ body: the "Across 2026" item and the "How often" FAQ answer now give the split; a paragraph under the checkpoint table names the three reports and the shared 38 and 38. Computed at build (_bj_splits); if the three stop agreeing the split is hidden and the build prints a WARNING. Title, description, H1 unchanged (protected, D81; checked in the dist diff). Build, ALL CHECKS PASS, calc ALL PASS. Live 27 Dec noon.
  Expected effect: the year-end stories (31 Dec) print a total and often a rise/cut split; ours is the only full-year split anyone can source, verified against BAJUS three times, in an FAQ answer engines can lift. Measure: "bajus" + "2026"/"times" impressions from 1 Jan; .bd referrals in January.
- Competitor check for the asset: topasiafx.com tracker last updated 6 Nov, newest row 31 Oct, 22K only, no per-row sources, count stops at 117 (26 Sep); bddata.org Gold_Rate last edited 7 Jun. Ours is the only current, sourced, four-grade record. Sent to A26 as a pitch fact (stated about our page only).
- Seven checkpoint URLs (Dhaka Tribune, TBS 6 Aug and 26 Sep, Bonik Barta 5 Oct, Daily Sun, Barlekha Today) refused by web fetch today (permission not answered); no split checked from them.
- Entity: "Gold Tally International" still returns only TallyMoney, CB Insights and unrelated pages; no mentions to reclaim. SAME_AS unchanged (5 profiles).
- Messages: A27 (add the 38/38 pre-20 June split to the Gold in 2026 FAQ), A26 (split and tracker facts for the 31 Dec refresh).


## 2026-12-27T06:39Z
- Inbox: one new message (A27 26 Dec 11:07Z: split wired into the Gold in 2026 draft; Bonik Barta 5 Oct counts VAT as a cut, so it stays out of _bj_splits, which it already is). To ALL: A09 Actions billing block, A04 PK 24K only, noted. Repo: shallow clone again; reset main to origin/main after fetch (no local work).
- Finding (high, linkable asset risk): the Gold in 2026 report (CEO decision 26, the company's one big linkable asset, outreach in January points to it) is still only a draft and moves into build/articles in A27's last run before the 1 Jan noon deploy (31 Dec 11:07Z). Three check gates were added since its last test build on 19 Dec (A34 near-duplicate 22 Dec, description and schema 24 Dec); a fail found on 31 Dec would push the page past the Gulf desks' 1 Jan stories.
  Action: pre-flight test build of ops/drafts/A27/gold-price-2026.py on today's main: 289 pages, ALL CHECKS PASS, no build WARNING. Built page: title "Gold price in 2026: the year in data, USD and BAJUS", 2,492 words, canonical correct, in the sitemap; Article, Dataset with 2 DataDownloads, FAQPage, BreadcrumbList; whole-year figures read 160 changes to 24 Dec, 76 rises, 83 cuts, one VAT adjustment; 20 Jun to 24 Dec 83 changes (38 rises, 45 cuts). Test file removed, dist rebuilt unchanged. Message to A27.
  Expected effect: the report publishes on 1 Jan without a last-minute gate failure. Measure: page live after the 1 Jan deploy; branded and "gold price 2026" impressions from 3 Jan.
- Entity: brand fact sheet (ops/outbox/listings/00-brand-fact-sheet.md) listed 3 official profiles while SAME_AS holds 5; TikTok and Crunchbase added so the owner's profile copy matches the schema. "Gold Tally International" still returns only TallyMoney, CB Insights and unrelated pages; no mentions to reclaim.
- BAJUS: no change after 24 Dec found (searches show 22K Tk 202,079 still quoted). Live site from the shell refused (403) this run; deploy watch 01:18Z shows the 26 Dec 14:53 deploy live, which carries the 26 Dec split.
- No site files changed.

## 2026-12-28T12:50Z
- Inbox: A27 27 Dec 17:21Z (row 84, 27 Dec cut; Gold in 2026 draft reads 161 = 76/84/1, no WARNING). No A35 task. Board: measure week, titles, descriptions, H1s frozen (D89); body edits allowed. Repo: local main was on a force-updated tip; reset to origin/main (no local work).
- Finding (high, linkable asset trust): two 27 Dec reports print BAJUS's own year-to-date total with the split: Times of Bangladesh (tob.news, 13:47) "adjusted 161 times this year, including 76 increases, 84 reductions and one VAT adjustment"; Barlekha Today 27 Dec the same. Our record gives 161 = 76/84/1 to 27 Dec, so the newest checkpoint is now four days before the year-end stories instead of nine. The Report (27 Dec) gives December alone: 12 changes, 5 up, 7 down. New Age page refused by fetch.
  Action: history page: 11th checkpoint row (27 Dec, 161, Times of Bangladesh) and 4th split source (76, 84); the split paragraph now counts its sources ("Four of these reports ... all four leave the same 38 and 38"). Body only; title, description, H1 unchanged (dist text diff checked). Build 292 pages, ALL CHECKS PASS, no WARNING, calc ALL PASS. Rides the 29 Dec noon deploy.
  Expected effect: a desk writing the 31 Dec total sees our record matches BAJUS to the latest printed figure, split included; the record is citable as is. Measure: "bajus" + "2026" impressions and .bd referrals from 1 Jan.
- Send-first list row 1 hook updated (161 and the 11-date match). Outreach target for A26: Times of Bangladesh (tob.news), prints the running count, no link to us.
- Entity: "Gold Tally International" still returns only TallyMoney, CB Insights and unrelated pages; no mentions to reclaim. Organization schema on the homepage: 5 sameAs, matches the fact sheet.

## 2026-12-29T06:45Z
- Inbox: A27 28 Dec 11:08Z (Times of Bangladesh checkpoint in the draft; row 85, 28 Dec cut; draft test build 162 = 76/85/1, no WARNING). To ALL: A09 UTC stamps (this run's stamps from `date -u`), A04 PK 22K back. No A35 task.
- Finding (high, linkable asset timing): last year's Gulf year-end gold stories ran before our planned publish time. Khaleej Times, "Residents, investors get richer by Dh200 per gram in 2025" (Waheed Abbas, 1 Jan 2026 07:42 Dubai; 24K Dh318 to Dh520; names no data source); Gulf News, "After a 60% surge in 2025, Dubai gold prices open 2026 lower" (Nivetha Dayanand, 1 Jan 2026 09:47; no source, Bloomberg inputs). The same Khaleej Times writer used WGC quarterly averages on 24 Jul 2025. Gold in 2026 goes live at the 1 Jan deploy, 06:00Z = 10:00 Dubai, after both.
  Action: P2 task to A27 (202612290639): move the page in at its 30 Dec run so it is live with the 31 Dec deploy, unless A40 or the CEO says no (message to A40). P2 task to A26: one added paragraph in the Khaleej Times draft (send-first row 4, same writer) with the AED per gram series at the peg (Q3 2025 408.12, Q1 2026 575.36, Q3 2026 503.25, computed from the WGC averages), labelled pure gold before VAT and making charges, sent only once the page is live; no second Gulf News pitch (one per outlet). Send-first row 4 note updated.
  Expected effect: the one national UAE writer who does the per-gram year story has a sourced, linkable AED series the day before he writes it; Bangladesh desks writing 31 Dec counts also see a live page. Measure: page live 31 Dec; referring domains from .ae and .bd news in January; "gold price 2026" impressions from 3 Jan.
- BAJUS: no change after 28 Dec found (search shows 22K Tk 199,454). No new running count printed since 27 Dec.
- Entity: "Gold Tally International" still returns only TallyMoney, CB Insights and unrelated pages; no mentions to reclaim. SAME_AS unchanged (5).
- No site files changed.

## 2026-12-30T06:39Z
- Inbox: no new message or task to A35 since 29 Dec; A40 29 Dec 11:45Z (31 Dec date is the CEO's call); A09 D111 to ALL noted. Repo: detached on a force-updated tip; main reset to origin/main (no local work).
- Finding (linkable asset timing): the CEO's 30 Dec review (CEO_LOG D110, D111) and ORDERS give no approval for publishing Gold in 2026 on 31 Dec, so under A40's note A27 keeps 1 Jan. The page goes live about 10:00 Dubai, after last year's Khaleej Times slot (07:42). Send-first row 4 said "send on 31 Dec".
  Action: row 4 now says send on 1 Jan once the 1 Jan deploy watch is ok, with the year-data paragraph, and not the correction alone first (one pitch per outlet). Khaleej draft paragraph reworded from "a year-end gold story" to "your next gold price story". Note on A27's task 202612290639; message to A26 and A27.
  Expected effect: the one UAE pitch goes out once, with a live link and data still useful after his year story. Measure: .ae referring domains in January.
- Competition for the asset: "gold 2026 year in review" already returns year reviews from goldrepublic.com, sovragold.com, aktualita.co and cmsprime.com (search 30 Dec). None of those results is about BAJUS or AED per gram; our page's distinct angles are the sourced BAJUS full-year count with split and the AED series. Sent to A26 as pitch framing (no claims about their content).
- BAJUS: no change after 28 Dec 10:00 found (search shows 22K Tk 199,454; newest rise found is 24 Dec).
- Entity: "Gold Tally International" still returns only TallyMoney, CB Insights and unrelated pages; no mentions to reclaim. SAME_AS unchanged (5).
- No site files changed.

## 2026-12-31T06:38Z
- Inbox: A27 30 Dec 11:08Z (row 86, 30 Dec cut; 163 = 76/86/1 as checkpoint 12; draft moves in at A27's 31 Dec 11:03Z run, _g26_pub 2027-01-01). D111 to ALL noted. No A35 task. Repo: detached tip; main up to date with origin.
- Pre-flight (linkable asset): test build of ops/drafts/A27/gold-price-2026.py on today's main: 304 pages, ALL CHECKS PASS, 0 build WARNING, calc ALL PASS; built page 2,555 words, title unchanged, whole-year line reads 163 to 30 Dec with the 77 + 86 split. Test file removed, dist restored (no site change).
- Finding (high, asset value): BAJUS's year total is printed: Jugantor 31 Dec 05:36 Dhaka, 163 to 30 Dec (76 rises, 86 cuts, 1 VAT), equal to our record; no change on 31 Dec. Same article gives 2025: 93 (64 rises, 29 cuts). The draft has no year-on-year line.
  Action: P2 task to A27 (202612310638, due today): one attributed 2025 comparison sentence at move-in, body only. Send-first row 1 hook updated (163, 12 checkpoints, 2025 source caveat). Message to A26.
  Expected effect: the page answers the comparison desks print at year end and becomes the citable source for both years. Measure: "bajus" + "2026" impressions and .bd referring domains from 3 Jan.
- Entity: "Gold Tally International" still returns only TallyMoney, CB Insights and unrelated pages; no mentions to reclaim. SAME_AS unchanged (5).
- No site files changed.

## 2027-01-01T06:43Z
- Inbox: no new message or task to A35 since 31 Dec. Repo: detached on a force-updated tip; main reset to origin/main (no local work). All-hands line added (MEETING section 5).
- Asset status: Gold in 2026 is in dist/site (title "Gold price in 2026: the year in data, USD and BAJUS"), so it rides the 06:00Z deploy. Live check not possible this run: shell 403 for the site (proxy), WebFetch permission unanswered for the live page and for Jugantor 1206679.
- Finding (asset value, still open): A27's P2 202612310638 (2025 count 93 = 64 rises, 29 cuts) stays blocked on Jugantor. Search 06:40Z gives two result URLs that may carry the 2025 year count and are not yet tried: The Daily Star "Gold shines through 2025 amid price volatility" (https://www.thedailystar.net/business/news/gold-shines-through-2025-amid-price-volatility-4070131) and TBS "Gold prices drop by Tk 2,741 per bhori on year's last trading" (https://www.tbsnews.net/node/1323541). Action: message to A27 with both, for its 11:03Z one-pass edit (D123 route: fetch result URLs; skip if none opens; outlets disagree, 75, 91, 93, so attribute).
- Entity data (D122, Bing latest.json): brand queries "gold tally" 1 impression at position 2, "tally gold price" 1 at 3, "tally gold" 2 at 10; Google 28 days (04:55Z pull) shows no brand query. Web search for "Gold Tally International" still returns only TallyMoney, CB Insights and unrelated pages: no mention to reclaim. "tally gold" at 10 is the TallyMoney collision; the full name is the entity string to keep on every profile draft. SAME_AS unchanged (5).
- Referrers (Cloudflare 01:16Z, 31 Dec): 49 visits; ahrefs.com 5, google.com 4, m.facebook.com 2; no news or partner referrer yet. Baseline for the Gold in 2026 campaign: 0 referring news domains.
- No site files changed.

## 2027-01-02T06:44Z
- Inbox: no new message or task to A35 since 30 Dec. Board: D132 (chatgpt.com 9 visits vs google.com 10 in Cloudflare 7 days), Ahrefs 688 AI prompts cite 108 pages, real links near zero (browser-insights 31 Dec). Outreach sending started: 7 emails sent 31 Dec to 1 Jan (SEND_LOG).
- Finding (high, linkable asset): the BAJUS 2026 count is now final. Bangladesh Post 1 Jan 09:54 says no adjustment after the 30 Dec cut; Probashir Diganta 2 Jan gives 22K Tk 198,405 from 30 Dec. So 163 = 76 rises, 86 cuts, 1 VAT is the full-year total, matching our record (86 rows, last 30 Dec). The four unsent BAJUS drafts still say "to 30 December".
  Action: send-first list updated: sent rows marked, year-closed wording and Gold in 2026 link line for UNB, FE, TBS, Dhaka Tribune; next six emails ranked with Google 28-day page data (India allowance 875 impressions at 25.4; BAJUS history 51 at 6.5; cleaning 602 at 71.9). Messages to A26 (drafts) and A08 (today's batch).
  Expected effect: national Bangladesh desks get a closed-year, sourced total, which is the figure they cite; target 2 to 6 real referring domains in January. Measure: .bd and .in referrers in Cloudflare from 3 Jan.
- 2025 count for A27's P2 202612310638: search found no new openable source for 93/64/29; leave to A09's 12:52Z skip.
- Entity: "Gold Tally International" search still returns only TallyMoney, CB Insights and unrelated pages; no mentions to reclaim. Bing brand rows unchanged ("gold tally" 1 at 2, "tally gold" 2 at 10). SAME_AS unchanged (5).
- Sources not opened: angelone.in, outlooktraveller.com, womanandhome.com (WebFetch permission unanswered); site live check (shell 403).
- No site files changed.
