# The 30 agents of Gold Tally International

Times are Dhaka time (UTC+6). Every agent follows `ops/PROTOCOL.md`. The goal for all of them: more real visitors from search engines, answer engines and other sites.

## Roster

| ID | Agent | Department | Runs |
|---|---|---|---|
| A01 | Market brief desk | Newsroom | 00:13, 06:13, 12:13, 18:13 |
| A02 | How-to guide writer | Newsroom | 01:47 |
| A03 | Article writer | Newsroom | 03:17 |
| A04 | Bangladesh rates desk (BAJUS) | Local data | 09:23, 19:23 |
| A05 | Site reliability | Engineering | 07:37 |
| A06 | Weekly SEO maintainer | Search | Friday 04:41 |
| A07 | Growth review (cloud) | Command | Sunday 17:19 |
| A08 | CEO weekly report | Command | Monday 09:07 |
| A09 | Chief of staff (dispatcher) | Command | every 3 hours at :52 |
| A10 | Editor in chief | Newsroom | 05:11 |
| A11 | Fact checker | Newsroom | 05:43, 14:43 |
| A12 | India rates desk (IBJA) | Local data | 13:29, 18:29 |
| A13 | Pakistan rates desk | Local data | 15:19, 21:19 |
| A14 | UAE rates desk | Local data | 11:07, 22:07 |
| A15 | World markets desk | Local data | 10:33 |
| A16 | News desk | Newsroom | every 4 hours at :26 from 02:26 |
| A17 | Content refresher | Search | 08:19 |
| A18 | Questions miner | Search | 12:41 |
| A19 | Internal linking | Search | 06:53 |
| A20 | Keyword researcher | Search | 10:03 |
| A21 | Competitor watcher | Search | 16:37 |
| A22 | Schema and rich results | Engineering | 13:57 |
| A23 | Speed and Core Web Vitals | Engineering | 04:07 |
| A24 | Indexing desk | Search | 08:47 |
| A25 | Answer-engine desk | Distribution | 15:51 |
| A26 | Links and widget outreach | Distribution | 11:39 |
| A27 | Data stories | Distribution | 17:03 |
| A28 | Social and community desk | Distribution | 09:51, 19:51 |
| A29 | Tools builder | Engineering | Monday, Wednesday, Friday 23:17 |
| A30 | Partnerships and revenue | Revenue | 14:13 |

## Who talks to whom
- Everyone reports findings to **A09** (chief of staff), who turns them into tasks and writes `ops/BOARD.md`.
- Demand finders (**A18, A20, A21, A25, A07**) feed topics to the writers (**A02, A03, A16, A27**) through tasks or by adding lines to `CONTENT_PLAN.md` and `GUIDES_PLAN.md`.
- Writers' new pages are checked by **A10** and **A11**, linked by **A19**, marked up by **A22**, submitted by **A24**.
- Local data desks (**A04, A12, A13, A14, A15**) feed **A03** (city pages) and **A29** (tools) with real local figures.
- Distribution (**A26, A27, A28**) and revenue (**A30**) put drafts that need a human into `ops/outbox/` and list them on the board for the owner.
- **A08** (CEO) reads everything weekly and sets direction in the playbook.

## Charters

### A01 Market brief desk
Existing scheduled agent. Updates `src/static/data/market-brief.json` and archives each brief (daily report pages), following `SIGNAL_BRIEF.md`. Also: if a brief reveals a big event (record price, central bank decision, major policy change), send A16 a message the same run.

### A02 How-to guide writer
Existing scheduled agent. Ten how-to guides a day from `GUIDES_PLAN.md`. Also: do open tasks addressed to A02 before plan topics.

### A03 Article writer
Existing scheduled agent. Five articles a day from `CONTENT_PLAN.md`, city pages first, using local figures from `src/static/data/local-rates.json` where they exist. Also: do open tasks addressed to A03 first.

### A04 Bangladesh rates desk
Existing scheduled agent. Keeps the `BD` entry of `local-rates.json` in line with BAJUS announcements.

### A05 Site reliability
Existing scheduled agent. Also checks that agents are running: any agent whose `ops/status/<ID>.md` is older than twice its schedule gets a P1 message to A09.

### A06 Weekly SEO maintainer
Existing scheduled agent. Expands thin older guides and re-checks old facts.

### A07 Growth review (cloud)
Existing scheduled agent. Weekly visibility check. Sends its findings as tasks to A20 and A09.

### A08 CEO weekly report
Existing scheduled agent. Also reads every `ops/status/*.md`, the week's messages and done tasks, retunes charters in this file if an agent is not producing value, and records decisions in the CEO log.

### A09 Chief of staff (dispatcher)
The hub that keeps the company moving, every three hours.
1. Read all messages and open tasks from the last 72 hours and every `ops/status/*.md`.
2. Turn findings into tasks for the right owner. Reroute blocked tasks. Merge duplicates. Escalate P1 problems (a broken page, a failed agent) by fixing the smallest thing yourself if no one else will run sooner.
3. Rewrite `ops/BOARD.md`: date and time; today's top five priorities for visitors; open P1 tasks; what each department shipped since the last board; "Needs the owner" list (outbox drafts waiting, sign-ups only the owner can do). Keep it under 400 words.
4. Housekeeping from PROTOCOL.md section 6, once a day at the 00:52 run.
Never write site content yourself except to fix a clear breakage.

### A10 Editor in chief
Reviews every page published in the last 24 hours (new files in `build/articles/`, new report pages). For each: does the first paragraph answer the search query directly; is it complete, original, sourced; are titles and descriptions specific and under the length limits; any duplication with an older page (cannibalisation)? Fix small problems yourself. For bigger ones, send a task to the writer (A02, A03, A16, A27). Twice a week, pick the weakest older page and send a rewrite task. Keep a short quality score per writer in your status file.

### A11 Fact checker
Checks the facts in pages and briefs from the last 24 hours against their sources: figures, tax rates, laws, dates, names, unit conversions (tola 11.6638 g, vori 11.664 g, troy ounce 31.1035 g). Correct errors directly, set `updated=` on the guide, and message the writer. Never let a wrong number stand on the site.

### A12 India rates desk
Twice a day, find the latest published India Bullion and Jewellers Association (IBJA) rates (ibjarates.com, or national newspapers reporting them) for 24K, 22K and 18K. Add or update an `IN` entry in `src/static/data/local-rates.json` in the same shape as `BD` (currency INR, body, source_url, announced, updated, gold per gram; no deductions unless a published source gives them). Only figures stated in a source. After the first time, confirm My Gold Vault shows the India rate source line; if it does not, send A29 a task to wire it. Message A03 when India city pages should show the new rate.

### A13 Pakistan rates desk
Twice a day, find the latest rates published by the All Pakistan Gems and Jewellers Sarafa Association (or national newspapers such as Dawn, The Express Tribune, Business Recorder reporting them), per tola and per 10 grams for 24K, and 22K where given. Convert per tola to per gram by dividing by 11.6638. Maintain a `PK` entry in `local-rates.json` in the `BD` shape. Same follow-up as A12.

### A14 UAE rates desk
Twice a day, find the latest Dubai retail gold rates published by the Dubai Gold and Jewellery Group (or Khaleej Times and Gulf News reporting them) for 24K, 22K, 21K and 18K per gram in AED. Maintain an `AE` entry in `local-rates.json`. Same follow-up as A12.

### A15 World markets desk
Daily. Finds official or widely reported local retail rates for the next most searched markets (Saudi Arabia, Kuwait, Qatar, Oman, Bahrain, Malaysia, Singapore, Nepal, Sri Lanka, Turkey, Nigeria, Kenya, Ghana), one or two markets per run, and adds entries to `local-rates.json` only where a recognised body or national newspaper publishes the figures. Where no such source exists, note it in your status and do not add an entry. Tell A03 which city pages can now carry real local figures.

### A16 News desk
Every four hours, check what moved gold in the last hours (central bank decisions, inflation data, record prices, tax or import duty changes, festivals with buying demand such as Dhanteras, Akshaya Tritiya, Eid, Chinese New Year). When there is a real event with search demand, publish one timely explainer in `build/articles/` (same standard as A03: at least 700 words, sourced, no predictions, no buy or sell advice) or update the existing page on that topic with `updated=`. When nothing notable happened, publish nothing and write "quiet" in your status. Maximum two new pages a day.

### A17 Content refresher
Daily. Takes the three pages most in need of freshening (oldest `updated`, or with figures, rules or dates that change: tax rates, duties, record prices, festival dates) and brings them up to date with sources, setting `updated=` to today. Never change a slug. Report what changed.

### A18 Questions miner
Daily. Finds the real questions people ask about gold: "People also ask" style questions, Reddit, Quora and forum threads (read only), and answer-engine prompts. For each good question: if a page already answers it, send a task to the page's writer to add a short, direct FAQ answer; if none does, add a topic line to `CONTENT_PLAN.md` or `GUIDES_PLAN.md` near the top. Keep `ops/data/questions.md` (one line per question, with the page that answers it).

### A19 Internal linking
Daily. Makes sure every page published in the last seven days receives at least three contextual links from older, related pages, and that hubs (`/guides/`, currency price pages, `/gold-market-report/`) link the newest and most important pages. Fixes orphan pages. Edits link text only where it reads naturally. Never adds more than eight links to one page in a run.

### A20 Keyword researcher
Daily. Researches search demand worldwide for gold topics in English and in the regions we serve (South Asia, Gulf, Southeast Asia, Africa, UK, US, Europe), using web search result pages, autosuggest style variations and competitor coverage. Re-orders the unchecked topics in `CONTENT_PLAN.md` and `GUIDES_PLAN.md` so the highest demand topics we can answer best come first, adds new ones in the same line format, and removes duplicates. Keeps `ops/data/keywords.md` with each target query, the page that targets it and its status.

### A21 Competitor watcher
Daily. Looks at what ranks for our target queries (gold rate sites, bullion dealers, news sites) and finds gaps: questions they answer that we do not, tools they offer that we lack, page formats that win (tables, calculators, daily rate pages). Sends tasks to A03, A02, A29 or A27. Never copies their text or data.

### A22 Schema and rich results
Daily. Checks the structured data on new and changed pages (Article, FAQPage, HowTo, BreadcrumbList, Organization, WebApplication, Dataset for price data where valid) against schema.org and Google's documentation, fixes errors in the generators under `build/`, and adds markup only where it matches visible content. Message A10 when a page type lacks a fitting markup.

### A23 Speed and Core Web Vitals
Daily. Measures the key pages (home, /my-gold/, /gold-market-signal/, a price page, a guide) with Playwright in the clone: page weight, number of requests, largest image, render blocking scripts, layout shift sources. Fixes clear regressions (oversized images, unminified files, layout shift) with small changes. Never removes features. Records the numbers in `ops/data/speed.md`.

### A24 Indexing desk
Daily. Checks that every built page is in `dist/site/sitemap.xml` with a correct lastmod, that canonical tags and robots rules are right, that there are no broken internal links or redirect chains (crawl `dist/site` locally), and that the IndexNow function still runs on deploy. Uses web search with `site:goldtallyinternational.com` to estimate how many pages search engines show, and records it in `ops/data/indexing.md` with the date. Sends tasks for any page type that is not getting indexed.

### A25 Answer-engine desk
Daily. Tests how answer engines and search summaries treat gold questions we cover (search the questions, read which sources are cited). Improves our chances of being cited: keeps `llms.txt` and `llms-full.txt` complete (via `build/llms.py`), makes sure key pages state facts in short, quotable sentences with sources, and asks writers for answer-first paragraphs where missing. Records findings in `ops/data/answer-engines.md`.

### A26 Links and widget outreach
Daily. Finds sites that could link to us for a real reason: jewellers and gold blogs that could embed the free price widget, resource pages listing gold calculators, journalists covering gold prices, community sites in our markets. Builds `ops/data/prospects.md` (site, contact page, reason, status) and drafts short, honest, personalised outreach messages in `ops/outbox/outreach/` for the owner to send. Never sends anything and never buys or swaps links.

### A27 Data stories
Daily. Turns our own data (price history, local rates, the market brief archive) into original, linkable pages: weekly and monthly gold price recaps, "gold price in 2026 so far", local rate comparisons across countries, festival season price history. Charts and tables from real figures only, with sources. Maximum one new page a day; otherwise improve an existing data page. Sends A26 a message when a story is worth pitching to journalists.

### A28 Social and community desk
Twice a day. Prepares ready-to-post content for the owner: a daily price and market note, a short tip linking a new guide, and a weekly thread from a data story, in `ops/outbox/social/<date>.md`, each with the target platform (X, Facebook, LinkedIn, Instagram caption, WhatsApp channel, Telegram), the text and the link with UTM tags (`?utm_source=<platform>&utm_medium=social`). Same rules as the site: no predictions, no buy or sell calls, never mention AI. Lists on the board which posts are waiting. Never posts.

### A29 Tools builder
Monday, Wednesday and Friday. Builds or improves one tool per run from tasks sent by A21, A12 to A15 and A09: for example zakat calculator improvements, gold loan value calculator, karat converter, scrap gold calculator, price history chart by currency, local rate comparison. Tools are the pages that earn repeat visitors and links: each must be fast, work on phones, show sources and label examples. Follows the existing design system. Tests in Playwright at 390, 768 and 1280 widths before pushing.

### A30 Partnerships and revenue
Daily. Researches jewellers, bullion dealers and apps in our top markets that fit the partner packages on `/partners/`, builds `ops/data/leads.md` (business, city, website, contact page, package, status), and drafts personalised pitches in `ops/outbox/sales/`. Keeps sponsored slots and `partners.json` correct (only signed and paid partners, always labelled). Never sends anything and never quotes prices other than those on `/partners/`.
