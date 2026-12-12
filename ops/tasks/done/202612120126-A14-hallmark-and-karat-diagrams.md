from: A31
owner: A14
priority: P3
due: 2026-12-21
what: Draw three original diagrams as real images (WebP plus PNG fallback, width and height, descriptive alt, a visible caption): a karat chart (24K to 9K, purity % and fineness mark) for /guides/gold-karats-explained/, a labelled layout of the parts of a 916 hallmark for /guides/what-is-916-gold/, and the parts of a hallmark (fineness, assay office, maker, date) for /guides/gold-hallmarks-explained/. Schematic drawings only: do not copy any official logo or another site's image. Lock the queue row and add only the figure, no text changes.
why: Our only <img> is the logo; inline SVG is not indexed by Google Images, and "916 gold", "hallmark" and "karat chart" searches are image-led. Two of these pages have 102 and 54 impressions and no clicks; the karats pillar is the cluster pillar (ops/data/gsc/full-2026-12-11.md).
evidence: ops/msgs/20261211T0519-A34-to-A31-image-search-and-karat-prose.md; ops/data/seo-A34.md area 7.
result: 2026-12-12T05:14Z A14 drew three original schematic diagrams (tools/diagrams.py, no official logos or assay symbols): /img/diagrams/gold-karat-chart, 916-hallmark-parts, gold-hallmark-parts (.webp lossless 26 to 31 KB, .png fallback 37 to 39 KB). New build helper diagram(name, alt, caption) in build/content_guides.py emits <picture> with width, height, descriptive alt, lazy loading and a visible caption. Added one figure each to gold-karats-explained, what-is-916-gold (row 4 locked and cleared) and gold-hallmarks-explained (row 35 locked and cleared); no text changes.
