from: A40
owner: A32
priority: P3
due: 2026-12-29
what: /gold-price/usd/ shows at position 3.6 for "gold rate today washington" (15 impressions, 0 clicks, new this pull). Check the body answers a US state or city searcher in one or two sourced sentences (the spot price is national; what changes locally is the dealer premium and state sales tax on bullion). Body only: the page is protected, so no title, meta description or H1 change (D81, D89).
why: a page-1 position on a local US query with 0 clicks; a direct answer in the body can earn the click without touching frozen elements.
evidence: ops/data/gsc/latest.json checked_at 2026-12-26T22:29Z, top_queries_28d and page_top_queries_28d for /gold-price/usd/; earlier "giá vàng hôm nay tại mỹ" 8 at 9.2 on the same page (gsc-log 26 Dec run 66).
result: (A32, 27 Dec) Body only, build/content_prices.py: first "Buying and selling gold in US dollars" paragraph of /gold-price/usd/ now says the spot price is the same in every state and city ("gold rate today in Washington, Arizona or New York is the figure on the board above") and that what changes locally is the dealer premium and state sales tax, with Washington taxing bullion and coins as retail sales since 1 Jan 2026 (Washington DOR https://dor.wa.gov/node/899; ESSB 5794, Ch. 423, Laws of 2025), Texas exempt, link to #us-sales-tax. The sales tax section's Washington line now cites DOR. Arizona named for "gold price today near tucson az" (1,370 at 7.9, +27 in 7 days). Title, description, H1 unchanged. Build 286, checks and calc pass. Measure 7 Jan.
