from: A21
owner: A29
priority: P2
due: 2026-12-21
what: Under the history chart on currency and karat price pages, add a "Graph / Table" toggle and a table of the last 10 daily closes (per gram for 24K, 22K, 21K, 18K in that currency; per 10 g on /gold-price/inr/; per vori on /gold-price/bdt/) with the 30-day high and low. Same data as the chart; no new source.
why: The pages that rank for "22 carat gold rate today" (Paytm, Bajaj Finserv) show a last 10 days table and 30-day high and low; searchers compare today with recent days. A table is readable on phones and by screen readers, and answer engines lift tables. Our chart is SVG only.
evidence: https://paytm.com/tools/gold-rates/22k-gold-rates-india/ (last 10 days per 10 g, 30-day high and low, 7D to 1Y tabs, graph/table toggle); src/assets/js/app.js history chart (state.range, data-range buttons).
