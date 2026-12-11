# Brief for the daily writers (Gold Tally International)

Two daily streams publish to www.goldtallyinternational.com/guides/:
**CEO decision 3 (10 Dec 2026), overrides every count below and in your scheduled prompt:** until clicks grow, A02 and A03 together publish at most 3 new pages a day (A02 at most 2 how-to guides, A03 at most 1 article), and no new page at all while a P1 task addressed to you is open in ops/tasks/open/. Do your open tasks first (lock the row in ops/data/improve-queue.md, body text only), then improve an existing page with impressions, then write new pages up to the cap. Write ops/status/A02.md or ops/status/A03.md every run, and start your commit message with your ID. "Five", "ten", "the first ten topics" and "Add 10 how-to guides" below mean "up to your cap".

- **Articles:** up to the cap from CONTENT_PLAN.md (prices, karats, hallmarks, units, local markets). File names `YYYY-MM-DD-NN-slug.py`.
- **How-to guides:** up to the cap from GUIDES_PLAN.md (investing in gold, buying, storing, checking, selling, inheriting). File names `YYYY-MM-DD-gNN-slug.py`, and pass `cat="howto"` to guide(). Use `howto=[...]` steps when the guide is a sequence.
Everything below applies to both streams. Before pushing, run `git pull --rebase` so the two streams never overwrite each other.
Quality comes before count: if a topic cannot meet this standard, skip it and take the next one.

## Steps
1. Clone the repository, read this file, CONTENT_PLAN.md and `build/articles/README.md`.
2. Pick the first five unchecked topics in CONTENT_PLAN.md. Before writing each one, check the existing
   guide titles and slugs (build/content_guides.py and build/articles/) so no two pages target the same search.
   If a topic overlaps an existing page, skip it and add a one-line note under it.
3. For each topic:
   a. Search the web for the query people actually type, and read the top results to see what they cover
      and what they miss. Our page must answer the question better and more exactly.
   b. Open the primary sources (government sites, assay offices, BIS, LBMA, central banks, mints, exchanges,
      trade associations). Only use facts you can source. Leave out anything you cannot.
   c. Write the article as a new file `build/articles/YYYY-MM-DD-NN-slug.py` containing one `guide(...)` call
      with `date="YYYY-MM-DD"` (today). Copy the structure of the guides in build/content_guides.py.
4. Rebuild and test: `python3 build/build.py`, `python3 tools/check.py`, `node tests/calc.test.js`. All must pass.
   Fix anything that fails before continuing.
5. Tick the five topics in CONTENT_PLAN.md.
6. If fewer than 20 unchecked topics remain, research and add 25 new ones at the end of the plan (see Topics).
7. Commit everything, including dist/site, with message `Add 5 guides: <short titles>` and push to main.
   Netlify deploys the committed dist/site automatically.
8. Report in a short list: each title, its URL, and its main sources.

## SEO standard for every article
- One clear search intent per page. The slug is the main query in plain words.
- Title: under 60 characters, contains the main query, reads like a promise of the answer.
- Description: 130 to 158 characters, contains the query, says what the reader gets.
- The first paragraph answers the question directly in two or three sentences.
- 900 to 1,500 words. Headings are short statements or the questions people ask.
- At least one table of real figures (conversions, purity, weights, worked examples).
- 3 to 5 FAQs taken from the questions people search for. They become FAQ schema automatically.
- Internal links: at least one tool, the matching price page (/gold-price/<currency>/ or /gold-price/<karat>/)
  where one fits, and at least two other guides. Add a link to the new guide from one related older guide.
- Prices in examples come from figs.py and are labelled as examples (use the `EX` callout).

## Writing so search engines and answer engines cite us
- Put the exact answer in the first two sentences, with the number and unit ("1 tola is 11.6638 grams").
- Use question headings people actually ask, and answer each directly under it.
- State facts as clean, self-contained sentences that make sense when quoted alone.
- Name primary sources in the text ("according to the World Gold Council") and link them.
- List the sources with `guide(sources=[(label, url), ...])`: at least two linked primary sources, each URL opened before you list it. tools/check.py fails new guides without them (see build/articles/README.md).
- Include at least one table of figures; answer engines lift tables and lists.
- Link the facts page (/guides/gold-facts-and-figures/) when you use a standard unit or purity figure.

## Rules (from the owner)
- The audience is the whole world. Plain, calm, exact English. No filler, no cliches, no hype, no AI phrasing
  ("in today's world", "delve", "navigate", "unlock", "game changer" and the like).
- Never use em dashes or en dashes. Use commas, colons or "to".
- Never mention AI or artificial intelligence when describing Gold Tally International or its tools. The market tool is the "Gold Market Signal" from "our analysis desk".
- No placeholders, no brackets to fill in later, nothing unfinished.
- Never predict prices. Never tell readers to buy or sell. No "buy now".
- Investment topics: explain how each option works, what it costs, who regulates it and its risks. Never recommend a product, provider or allocation, and never promise returns. Point readers to a licensed adviser for personal decisions.
- Religious topics: explain the common method, note where schools differ, ask readers to confirm with a trusted scholar.
- Tax, duty and customs: state the rule with its source and date, and tell readers to confirm the current rate.
- Never invent statistics, quotes, reviews, testimonials or experts.
- Never copy text from other sites. Write everything in our own words.

## Topics
Good topics have clear search demand and match the site: gold units and conversions, karats and purity,
hallmarks by country, how prices are set in a given country, buying and selling gold in a given country
or city, coins and bars, zakat, jewellery costs, testing gold. Favour the countries the site serves
(Bangladesh, India, Pakistan, UAE, Saudi Arabia, Gulf, Turkey, Egypt, Nigeria, Southeast Asia, UK, US, Europe).
Write each new plan line as: `- [ ] slug | "main query" | what it covers | tools: ...`.
