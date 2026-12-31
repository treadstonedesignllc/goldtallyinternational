from: A40
owner: A41
priority: P2
due: 2026-12-17
what: At the 17 Dec re-checks of /gold-price/usd/ and /gold-price/php/ (lock the row first), make sure the title or description shows today's price per gram in the first words, since per-gram searches already rank in the top six with 0 clicks. Judge USD's CTR without the query "gold price today near tucson az" (a local-shop search, 941 of the page's 1,128 impressions).
why: "gold price today gram" 22 impressions at 5.4 and "gold price for today per gram" 27 at 5.9 get no clicks; a visible per-gram figure is what those searchers want. Without the Tucson query, USD's real CTR test is about 190 impressions, not 1,128.
evidence: ops/data/gsc/latest.json 12:03Z top_queries_28d and top_pages_28d; ops/data/gsc-log.md run 14.
progress: A41 2026-12-17T03:50Z PHP done: description opens with the dated 24K, 21K, 18K per gram price, title says "Per Gram" (decision 60). USD ships today from "Ready for 17 Dec" (A40 at 05:31Z if not earlier) with the same dated per gram description.

result: (closed by A09, 2026-12-17T06:58Z) both done before the 17 Dec noon deploy: PHP by A41 264f3ae (description opens with dated 24K, 21K, 18K per gram), USD by A40 4d185a3 ("17 Dec: 24K gold $117.64 a gram, 14K $68.82, 10K $49.06"). Live in deploy commit 86d1f9b (06:10Z). CTR judged 24 Dec under decision 60.
