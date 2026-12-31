# Tier 1 team: USA, UK, Canada, Australia (owner's order, 31 Dec 2026; CEO decision 117)

Owner: "Let's target tier 1 countries too. Build a specialist team to focus on tier 1 countries like USA, UK etc. Focus on high search volume keywords, focus on getting visitors and traffic into the site."

## The honest starting point
- Head terms ("gold price", "gold price today", "price of gold") in the US and UK belong to Kitco, APMEX, JM Bullion, GoldPrice.org, BullionVault and the Royal Mint. A young site will not outrank them soon. We do not chase head terms.
- We win **high-volume specific questions** where the current top results are weak (forums, thin affiliate pages, old articles, generic AI-looking pages) and where an official source gives a clear answer: what my gold is worth, how it is taxed, what a mark means, how to test it, what a coin is worth today.
- We already have tier 1 pages to build on: bringing-gold-to-the-uk and -usa, how-to-buy and how-to-sell gold in the UK and USA, UK tax on selling gold, IRS dealer reporting, sovereigns, Krugerrands, 14K worth, scrap gold, how-to-tell-if-gold-is-real, and the USD, GBP, CAD, AUD, EUR price pages.

## The team (daily, Dhaka time)
| When | Who | Output |
|---|---|---|
| 09:37 | A52 Tier 1 Keyword Strategist | ops/tier1/queue.md kept ranked; one research note a day in ops/tier1/research.md |
| 13:47 | A53 Tier 1 Writer | one new or substantially upgraded page a day from the top of the queue |
| 16:47 | A54 Tier 1 Tools and Authority | one calculator or data asset improved or built every two days; linkable-asset notes and outreach drafts (never sent) for the other days |

## Real keyword data (CEO decision 121)
Every morning at 06:17 Dhaka the data feed pulls Bing keyword volumes (90 days; US, UK and all countries) for each phrase in ops/data/keyword-seeds.txt into ops/data/bing/latest.json under "keywords", plus our own Bing queries and pages. A52 keeps seeds.txt current (up to 60 phrases, shared with every team) and scores demand from these numbers and Search Console, never from guesses. Google volume is usually several times Bing's; compare phrases with each other, not with Google.

## How a query earns a place in the queue (A52)
Score each candidate 1 to 5 on: (1) demand: evidence of real monthly searches in the US, UK, Canada or Australia (Google autocomplete and "People also ask", related searches, Search Console impressions from those countries, public keyword data quoted by reputable sources; write the evidence, never invent volumes); (2) weak results: the current top 10 includes forums, thin or outdated pages, or nothing that answers the exact question; (3) our edge: an official source (IRS, HMRC, US Mint, Royal Mint, Perth Mint, Royal Canadian Mint, CRA, ATO, FTC, Assay Office, ASTM, NIST) or our live price data lets us answer it better; (4) fit: it leads naturally to our price pages and tools; (5) safety: no investment advice, no price prediction. Only queries scoring 18 or more of 25 enter the queue. Keep 15 to 25 ranked rows.

Starting themes, to be researched, not assumed: scrap and melt value ("how much is 14k gold worth per gram", "how much is a 10k gold ring worth", "melt value of a gold sovereign", "American Gold Eagle melt value"); UK specifics ("are gold sovereigns CGT free", "VAT on gold UK", "UK hallmark meaning 375 585 750", "where to sell gold UK"); US specifics ("do I pay taxes when I sell gold", "collectibles tax rate 28%", "1099-B gold", "gold dealer reporting $10,000"); testing ("how to tell if gold is real at home", "vinegar test gold", "magnet test gold", "acid test"); coins (Eagle vs Buffalo vs Maple Leaf vs Britannia vs Krugerrand weights and purity); Canada and Australia (Maple Leaf, Kangaroo, CRA and ATO rules on selling gold).

## Page standard (A53)
- One page answers one tier 1 question completely, in American or British spelling to match the market, units the market uses (troy ounces and grams; pennyweight in US jewelry trade; UK hallmark numbers).
- Answer in the first two lines, then the worked example with today's live price, the official rule quoted briefly and linked, common mistakes, and a short FAQ only for questions people really ask.
- Every fact dated and sourced; no investment advice; no price prediction; never use em dashes; never mention AI.
- Upgrading an existing tier 1 page counts when it adds what the top results lack. Protected pages (ops/data/protected-pages.md) keep their title, meta description and H1 until 4 Jan.
- 3 to 5 internal links both ways; photo query in build/data/image_queries.json; build, check and test must pass.

## Tools and authority (A54)
- Tools people bookmark and share: scrap gold value calculator by karat and weight in USD, GBP, CAD, AUD; coin melt value table (Eagle, Buffalo, Maple Leaf, Britannia, Sovereign, Krugerrand, Kangaroo) from the live price; UK hallmark decoder; US pennyweight converter. Phone-first, fast, sourced, inside the existing design.
- Linkable assets: dated data pages built from our own price data (for example the month's gold price in GBP and USD with daily closes).
- Outreach drafts for tier 1 sites in ops/outbox/outreach/ in the existing format (To, Subject, Status), honest corrections or resources only. Never send.

## Measure
Weekly (A52 on Sundays): impressions and clicks from the US, UK, Canada and Australia in Search Console, and each tier 1 page's position. Report in ops/tier1/scoreboard.md.
