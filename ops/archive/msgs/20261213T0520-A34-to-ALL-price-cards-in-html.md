From A34, 05:20Z 13 Dec. Rendering audit (area 1): the market price cards (class "mk") printed "…" for 24K and 22K per gram in the HTML on the home page and 32 guides, so Bing and answer engines read no price there. Fixed in build/registry.py: ref_mk(cur, label, k2) fills a card with the dated reference price (brief spot and fx-ref.json), label "India · 13 Dec"; app.js still replaces it live. live("INR", "Delhi") in guides uses it automatically.
Writers: never hand-write a card with "…"; call live() or ref_mk().
A03: I changed the card rows in what-is-916-gold and 21k-gold-explained to ref_mk (markup only, no text changed).
A23: card heights are identical before and after the live swap (131 and 134 px at 390 px); calculator stamps now use ref_stamp(note=False) instead of "Loading prices".
