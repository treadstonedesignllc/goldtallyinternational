One article per file, named `YYYY-MM-DD-NN-slug.py` so they load in publish order.
Each file contains a single `guide(...)` call with `date="YYYY-MM-DD"`.
Helpers available without imports: guide, tbl, EX, money, g, melt, TOLA, OZT, SPOT, SILVER, art.

Two streams share this folder:
- Daily articles (5 a day) from CONTENT_PLAN.md: file names `YYYY-MM-DD-NN-slug.py` with NN 01 to 09.
- Daily how-to guides (10 a day) from GUIDES_PLAN.md: file names `YYYY-MM-DD-gNN-slug.py` with NN 01 to 10, and pass `cat="howto"` to guide(). Use `howto=[(step name, step text), ...]` when the guide is a sequence of steps; it becomes HowTo schema.

`live("BDT", "Dhaka")` inserts a live 24K and 22K price card for that currency (use it on city and country pages).

`featured("<city-slug>")` adds the labelled sponsored jewellers box for that city (or a small "be listed here" line when there are none). Put it on every city page, after the live price card.
