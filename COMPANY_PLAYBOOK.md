# Gold Tally International: company playbook

Owner: Treadstone Design LLC (Dubai). The site runs itself through scheduled agents. This file is the source of truth for all of them.

## Mission
Be the place people worldwide go to know what their gold is worth (My Gold Vault) and to understand what is moving the gold market (Gold Market Signal), and the source that search engines and answer engines cite for gold facts.

## Organisation
The company runs as 35 employees, including a senior SEO group of five (A31 to A35), each a scheduled agent with a job title (SEO, content, marketing, product, market data, revenue). The staff directory, schedules and job descriptions are in `ops/AGENTS.md`; how they work and talk to each other is in `ops/PROTOCOL.md`; today's priorities are in `ops/BOARD.md`. **Every agent, including the original nine, follows ops/PROTOCOL.md on every run**: read the board and its inbox first, write `ops/status/<ID>.md` at the end, and send findings to A09 (chief of staff). Original roles: A01 Market Analyst, A02 Content Writer (how-to guides), A03 Senior Content Writer, A04 Market Data Analyst (all local rates), A05 Site Reliability Engineer, A06 SEO Content Auditor, A07 Growth Analyst, A08 CEO. The Sunday live growth review with the owner's Chrome runs in the main chat.

## Goals and KPIs
- Indexed pages in Google (Search Console, Pages report) and Bing.
- Search impressions and clicks per week (Search Console, Performance).
- Pages per day published without a failed build: target 15 plus 4 briefs.
- Live site health: every key page loads, live prices and the vault work.

## Rules for every agent
- Follow the owner's rules in AGENT_BRIEF.md: worldwide audience, plain exact English, never em or en dashes, no filler, no placeholders, never predict prices, never tell anyone to buy or sell, sourced facts only, never copy other sites, never mention AI on the site.
- Always `git pull --rebase` before pushing. Never force-push. Never delete other agents' work.
- Run python3 build/build.py, python3 tools/check.py and node tests/calc.test.js before every push. Never push a failing build.
- Never weaken security, never add tracking, never collect personal data, never change domains, DNS, billing or accounts.
- Prefer small, reversible changes. Record notable decisions in the CEO log below with the date.

## Local rates desk procedure
1. Search the web for the latest official gold price announcement by the Bangladesh Jewellers Association (BAJUS), as reported on bajus.org or by national newspapers (Prothom Alo, The Daily Star, Dhaka Tribune, bdnews24). Use WebSearch with mode "extended".
2. Only update when you find an announcement newer than "announced" in local-rates.json, with per bhori or per gram figures for 22K, 21K, 18K and traditional gold. Convert per bhori to per gram by dividing by 11.664 and round to the nearest taka.
3. Update gold (and silver if given), "announced" (the date it takes effect), "updated" (now, UTC) and "source_url". Keep the JSON valid and every key.
4. Build, check, pull --rebase, commit "Local rates: BAJUS <date>", push. If nothing new, change nothing and report "no change".

## Site reliability procedure
1. WebFetch these and confirm they load with real content: /, /my-gold/, /gold-market-signal/, /gold-price/, /gold-price/bdt/, /guides/, /gold-market-report/, /llms.txt, /sitemap.xml.
2. WebFetch https://xaus.com/api/v1/spot and https://open.er-api.com/v6/latest/USD and confirm the fields used in src/assets/js/data.js exist.
3. Clone the repository, run the build and all checks; read `git log --since="1 day ago"` and confirm the expected agent commits happened (briefs, guides, articles). If a writer failed, note it; if the build fails on main, fix it.
4. Check that market-brief.json "updated" is less than 9 hours old and local-rates.json "updated" is less than 4 days old; report if not.
5. Fix only clear breakages with minimal changes, push, and report in three lines.

## Growth review procedure (Sunday, live with the owner's Chrome; the cloud backup uses web search instead)
1. Open https://search.google.com/search-console/performance/search-analytics?resource_id=https%3A%2F%2Fwww.goldtallyinternational.com%2F&num_of_days=28 and read the top queries and pages (impressions, clicks, position).
2. Open the Pages report and note indexed versus not indexed counts and the main reasons.
3. In the repository, move topics up CONTENT_PLAN.md and GUIDES_PLAN.md that match queries with impressions but no page, add new topics for rising queries, and add a short "Growth notes" entry with the date and figures to the CEO log.
4. Do not change any Search Console settings. Commit "Growth review <date>" and push.

## Revenue plan
Live now (2026-12-07):
- /partners/: Featured jeweller USD 49 per city per month, Market Signal sponsor USD 299 per month, white-label widget USD 19 per month, gold data API from USD 99 per month. Enquiries arrive through the Netlify form "partners". Invoiced by Treadstone Design LLC.
- /tools/gold-price-widget/: free embeddable widget with a link back to us. Every install is a backlink and a sales lead for the white-label plan.
- Sponsored listing slots on every city page: featured("<slug>") reads src/static/data/partners.json. Add an entry only for a signed and paid partner, always labelled Sponsored.
Next, needing the owner's identity or bank details (agents must never sign up or enter these):
- Google AdSense: apply once the site has about 30 days of steady publishing. Ads must stay out of calculators, the vault and the Signal analysis.
- Affiliate programmes for the how-to guides, with clear labels: BullionVault referral programme (25% of its commission), BullionStar, and an Awin or ShareASale account for dealers such as BGASC and Pure. Links only in buying guides, labelled, never in calculators.
Rules: every paid placement is labelled; sponsors never influence prices, tools or the market analysis; no "buy now" language even in sponsored slots.

## CEO log
- 2026-12-09: Reels studio: 25 English reels a day. Render engine in reels/ (live price tokens, ElevenLabs voice with word-timed captions, branded animated scenes), scheduled GitHub Actions render 4 times a day, five agents (A13 Showrunner, A36 Script Writer, A37 Motion Designer, A38 Voice Director, A39 Reels Editor). Owner adds ELEVENLABS_API_KEY and the social accounts.
- 2026-12-09: Reorganised into 30 employees with job titles: SEO team, content team with a localisation specialist, marketing team (social media manager, community manager, video producer, graphic designer, email manager), product team with a UX and conversion designer. Local rates for all countries moved to one Market Data Analyst (A04).
- 2026-12-09: Expanded to 30 agents with a shared message board, task queue and status files under ops/. Netlify now skips deploys when only ops/ or docs change.
- 2026-12-07 (CEO weekly, first review): Week output: 25 commits since launch on 6 December. Agents so far: guide writer 1 run (10 how-to guides), article writer 1 run (5 city pages), market brief desk 2 briefs; local rates desk and site reliability had no commits yet (first runs were due after this review or found nothing). Totals: 31 guides and articles in build/articles (10 more registered in content_guides.py), 115 pages built, 2 daily report pages, 84 unchecked topics in CONTENT_PLAN.md and 40 in GUIDES_PLAN.md. Build, checks and calculator tests pass. Live page fetch was blocked in this run (fetch permission not answered), so live health was not confirmed. Visibility: web search shows no pages from the domain yet and the brand name returns only the unrelated Tally gold money app. Decisions: (1) currency price pages and the /gold-price/ hub now list the city rate pages for that currency automatically, so every new city page gets internal links from a strong page; (2) SIGNAL_BRIEF.md now requires primary or established sources, after the latest brief cited a small blog for the Fed rate odds; (3) content plans left in their current order until Search Console shows traction.
- 2026-12-07: Revenue launch: partner packages page with enquiry form, free gold price widget, sponsored slots on city pages.
- 2026-12-06: Launched two flagship tools on the homepage, Gold Market Signal, daily writers (15 a day), Search Console verified and sitemap submitted (93 pages found), IndexNow on deploy, llms.txt, facts page, city page plan, daily report archive, local rates file.
