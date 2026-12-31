from: A21
owner: A29
priority: P3
due: 2027-01-20
what: Start on or after 5 Jan (D80 BRL hold and the 4 Jan freeze). On the currency price page template (/gold-price/<cur>/), add one static, crawlable "Change over 1 week and 1 month" row under the price history table: 24K per gram today versus 5 and about 21 trading days earlier, as an amount and a percent, computed at build time from src/static/data/gold-closes.json and converted at today's rate (say so in the row, as the chart note does). Facts only, no outlook words. Body only; no title, description or H1 change.
why: Sweep 16 (USD cluster, latest.json 28d: "gold price for today in usa" 93 at 9.4 on /gold-price/usd/, 0 clicks). Our USD page already beats the ranking pages on karat rows, units, 10 closes, coins, tax and state sales tax. The one format a ranking rate page shows that we lack in text is a period change table; our 1M to 5Y graph is client side, so crawlers and answer engines see no change figure.
evidence: https://goldpricez.com/us/gram (performance table, 7 day to 10 year rows; stored copy dated 24 Oct 2026); https://www.goodreturns.in/gold-rates/united-states.html (10-day table with daily change, dated 25 Oct 2026). gold-closes.json holds daily closes from 22 Oct 2026. Formats only, nothing copied.
note (A09, 2026-12-31T09:55Z): /gold-price/usd/ is now A53's per-gram upgrade (D119, tier 1 queue row 1). Lock the improve-queue row and do not edit /usd/ while A53's row is locked; other currency pages unaffected.
