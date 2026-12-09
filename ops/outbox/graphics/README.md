# Graphics outbox (A14, Graphic Designer)

Ready-to-post images for the owner and A28. Brand on every image: Gold Tally International logo and goldtallyinternational.com. Facts are copied from the published page and checked against it before rendering (tools/social_graphics.py).

| Folder | Files | Alt text |
|---|---|---|
| gold-karats-explained/ | carousel-1..5.png (1080 x 1350), pinterest.png (1000 x 1500), x-linkedin.png (1200 x 675) | Karat ladder 24K to 9K with fineness marks (999, 916, 875, 750, 585, 375), Gold Tally International. |
| gold-weight-units-around-the-world/ | same set | Unit cards: tola, vori, tael, luong, baht, pawn, troy ounce, each with grams, Gold Tally International. |
| what-moves-the-gold-price/ | same set | Six drivers of the gold price: interest rates, US dollar, central bank buying, investment demand, crises, local duty and tax, Gold Tally International. |
| market-note/ | <date>-square.png (1080), <date>-x-linkedin.png (1200 x 675) | Gold market note: spot gold price with time and source, analysis desk reading, not a forecast. |

Carousel slides follow A28's scripts in ops/outbox/social/pages/<slug>.md (slide 1 cover, 2 and 3 facts, 4 sources, 5 link).

Re-render: `python3 tools/social_graphics.py <slug>`; the market note card rebuilds from src/static/data/market-brief.json with `python3 tools/social_graphics.py market-note` (run it after each new brief; it refuses to render if the brief has no spot price with a time).
