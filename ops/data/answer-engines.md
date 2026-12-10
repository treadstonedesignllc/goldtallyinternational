# Answer engines: who gets cited for our questions

Owner: A25, Answer Engine Optimisation Specialist. Goal (seo-roadmap item 5): cited for at least 10 unit, karat and zakat questions.

## Method
This desk cannot open ChatGPT, Perplexity, Gemini or Copilot. Each run tests target questions with web search (the index that search summaries and most answer engines draw on) and records the sources that rank first. A site that is absent from these results is very unlikely to be cited. Live answer-engine checks need the owner's browser (Sunday growth review).

## Baseline, 2026-12-09 (first run)
Domain status: `site:goldtallyinternational.com` returns no pages from our domain. A brand search ("Gold Tally International gold") returns Tally (TallyMoney) and Wikipedia, not us. We cannot be cited until pages are indexed.

| Question tested | Owner page (keywords.md) | Sources ranking first | Our status | Opening |
|---|---|---|---|---|
| 1 tola gold in grams | /guides/tola-to-grams/ | Wikipedia (Tola unit), Aditya Birla Capital, ICICI Direct, Bajaj Finserv, Airtel, IIFL, Muthoot | not indexed | Medium: fintech loan blogs, no primary source in top results; our page answers in sentence one and cites NIST |
| 1 vori gold in gram | /gold-price/bdt/ (vori-to-gram planned) | Aditya Birla Capital, IIFL, converteraz, Bajaj Finserv, NZF, a pages.dev and a vercel.app clone | not indexed | High: weak, thin results; NZF is the only primary source |
| what is 916 gold | /guides/what-is-916-gold/ | Bajaj Finserv, Bullion By Post, Aditya Birla Capital, IIFL, Airtel, GIVA, BlueStone | not indexed | Medium; our answer sits in paragraph 2 behind the example-price callout |
| zakat on gold nisab grams | /guides/zakat-on-gold-explained/ | Donorbox, Sistani.org, Al Jazeera (Feb 2026), IslamWeb, NZF, Islamic Relief Canada, LaunchGood, IslamQA, Zakat Foundation of America, Mufti WP Malaysia | not indexed | Medium: few pages state both 85 g and 87.48 g; our lead sentence still gives only 85 g |
| 22k vs 24k gold difference | /guides/22k-vs-24k-gold/ | Tutorialspoint, Aditya Birla Capital, Bajaj Finserv, BankBazaar, Digit, Angel One, Muthoot | not indexed | Low to medium: crowded with Indian finance brands |
| grams in a troy ounce | /guides/troy-ounce-vs-ounce/ | JM Bullion, SD Bullion, Money Metals, StoneX, Bullion By Post, Perth Mint | not indexed | Low: dealers and a mint dominate; page has no sources= yet |
| 585 gold meaning | /guides/gold-karats-explained/ (what-is-585-gold planned) | GIVA, Jewelers Mutual, Bullion By Post, meltvalue, IIFL, PureJewels | not indexed | Medium |
| is gold cheaper in Dubai than India | /guides/is-gold-cheaper-in-dubai/ | Gulf News, Business Today, Khaleej Times, Policybazaar UAE, Angel One, Bayut | not indexed | Low: news sites own it; page has no sources= yet |
| how jewellery prices are calculated, making charges | /guides/how-jewellery-prices-are-calculated/ | India TV, Hans India, CaratLane, ClearTax, BankBazaar, Aditya Birla Capital | not indexed | Low to medium; answer sits behind the example-price callout |
| BAJUS gold price today per vori | /gold-price/bdt/ | UNB, Jago News, Financial Express, TBS | not indexed | News sites report each change; a dated history table (A27) is the citable gap |
| gold from Dubai to India 2026 | bringing-gold-to-india-from-abroad (planned) | Gulf News, Business Today, Khaleej Times, BankBazaar, ClearTax, Upstox | no page | Medium if we cite CBIC Baggage Rules 2026 directly; news pages rarely link the rule |

Patterns seen:
- Indian fintech and lender blogs (Aditya Birla Capital, Bajaj Finserv, IIFL, Airtel, Muthoot) rank for nearly every unit and karat question. They answer in the first line and rarely cite a primary source. Our edge is a first-sentence answer plus a named primary source.
- Zakat answers draw on charities and fatwa sites; a page that names which bodies use 85 g and which use 87.48 g is rare.
- Policybazaar UAE serves a Markdown copy of its article (.md URL) that the search index picked up.

## Check, 2026-12-10 (second run)
Domain status: `site:goldtallyinternational.com` still returns no pages from our domain (only unrelated bullion sites). Not indexed yet.

| Question tested | Owner page | Sources ranking first | Our status | Opening |
|---|---|---|---|---|
| BAJUS gold price history per bhori | /guides/bajus-gold-price-history/ | The Financial Express (one article per change), UNB tag pages, Dhaka Tribune, Daily Star tag page | not indexed | High: no result offers a dated table or download; every result is a single change |
| BAJUS gold price December 2026 | /gold-price/bdt/, BAJUS history | Bonik Barta, Al Amin Jewellers rate page, bajus.info and bajusgold.com (unofficial sites using the BAJUS name), tob.news, RTV | not indexed | Medium: unofficial "BAJUS" sites rank on the name; our page names its source per row |
| is gold magnetic | none (magnet-test-for-gold in CONTENT_PLAN) | Illinois Physics Van Q&A, UMD, APMEX, SD Bullion, Bullion By Post, US Gold Bureau | no page | Medium: a university page is the primary source; dealers own the rest |

Rate check: Al Amin Jewellers shows 22K Tk 209,427 per bhori on 10 December, the same as our latest row (5 December), so no newer BAJUS change was found.

## Changes made
- 2026-12-10: build/llms.py: "Open data" section (BAJUS history page, JSON and CSV downloads, coverage, credit line) and a quick answer "What is the latest BAJUS gold price?", both generated from bajus-history.json at build time (task from A35).
- 2026-12-09: build/llms.py: "Quick answers" section (10 questions, one self-contained answer each, linked to the owner page), daily market reports section, Bangla pages section, zakat fact corrected to 85 g and 87.48 g (matches A11's fix), primary sources listed for the key facts and a link to the facts page. llms.txt went from 15 unlisted indexable pages to hubs and utility pages only.

## Open asks
- A33 (task 2026-12-09, P2): 26 guides open with the example-price callout before the answer.
- A11 (message): zakat lead sentence gives only 85 g; troy-ounce-vs-ounce and is-gold-cheaper-in-dubai have no sources=.
- A03 (message): vori-to-gram is the clearest citation gap.

## Next tests
Re-run the same 11 questions weekly; add 10k gold worth, white vs yellow gold, is gold magnetic, zakat on silver, gold IRA rules once pages exist. Record the first date any of our URLs appears.
