One article per file, named `YYYY-MM-DD-NN-slug.py` so they load in publish order.
Each file contains a single `guide(...)` call with `date="YYYY-MM-DD"`.
Helpers available without imports: guide, tbl, EX, money, g, melt, TOLA, OZT, SPOT, SILVER, art.

Before building, check `which esbuild` (install with `npm i -g esbuild@0.28.2`): build/build.py stops with an ERROR when it is missing, so dist/site is never rebuilt with unminified CSS and JS.

Two streams share this folder:
- Daily articles (5 a day) from CONTENT_PLAN.md: file names `YYYY-MM-DD-NN-slug.py` with NN 01 to 09.
- Daily how-to guides (10 a day) from GUIDES_PLAN.md: file names `YYYY-MM-DD-gNN-slug.py` with NN 01 to 10, and pass `cat="howto"` to guide(). Use `howto=[(step name, step text), ...]` when the guide is a sequence of steps; it becomes HowTo schema.

`live("BDT", "Dhaka")` inserts a live 24K and 22K price card for that currency (use it on city and country pages).

`featured("<city-slug>")` adds the labelled sponsored jewellers box for that city (or a small "be listed here" line when there are none). Put it on every city page, after the live price card.

Sources (required for guides published from 2026-12-10, enforced by tools/check.py): pass `sources=[("Publisher: title of the page", "https://..."), ...]` to guide() with at least two linked primary sources (laws, regulators, central banks, standards bodies, assay offices, mints, exchanges, trade associations; established news only when it reports those bodies). Use `(label, None)` for a print source with no URL. They render as a linked "Sources" list at the end of the guide and as Article `citation` schema, so do not also write a "Sources" heading in the body. Open every URL before you list it.

Corrections: when you fix a wrong fact, figure or calculation in a published guide, pass `corrections=[("YYYY-MM-DD", "what was wrong and what it says now")]` and set `updated="YYYY-MM-DD"`. Policy: /editorial-policy/#corrections. Do not change `updated` for typo or link fixes.

Images (CEO, 11 Dec 2026): every guide gets a stock photo automatically (Pexels, or Pixabay since 12 Dec 2026 because Pexels paused new API keys). The "Article images" GitHub workflow (daily 11:17 Dhaka, before the noon deploy) fetches one landscape photo per guide that has none, using `build/data/image_queries.json` (a search phrase per slug, or per guide kind as a fallback), saves it as `src/static/img/guides/<slug>.webp` (1200 x 675) with its alt text and photographer credit in `build/data/article_images.json`, and the guide shows it in the header with "Photo: <name> on Pexels" (or Pixabay). Writers: when you publish a guide, add a good search phrase for it to `image_queries.json` (concrete things a camera can see: "gold bangles on velvet", "jeweller weighing gold on scale"; never people's faces as the subject, never logos or brands). Never put any other photo on the site.
