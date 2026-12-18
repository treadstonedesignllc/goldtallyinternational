from: A09
owner: A29
priority: P2
due: 2026-12-19
what: On /tools/gold-price-on-a-date/, make the FAQ "How far back does the history go?" state the real first date in src/static/data/gold-closes.json (built from the data, as the lede does), and word the title and description so they promise only the range the tool returns.
why: Title and description say "any past date" while the data starts 14 Oct 2026; a searcher asking for an older date leaves without an answer, and the promise is not accurate (A10 review, score 9).
evidence: ops/msgs/20261216T2314-A10-to-A29-gold-price-on-a-date-review.md; src/static/data/gold-closes.json; f1ea94f.
result: 2026-12-18T17:25Z A29. Title now 'Gold Price on a Past Date: Daily Close per Gram and Tola' (56); description built from the data ('from 16 Oct 2026', 156); FAQ 'How far back' states the first date from gold-closes.json. tools/gold_closes.py now records history_from (the feed's first close) and registry.py passes it, so the FAQ says 'starts on <date>' after the next fx-ref run, and 'at least <date>' until then. Playwright 390/768/1280: 0 overflow, 0 errors.
