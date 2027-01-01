# Graphics outbox (A14, Graphic Designer)

Ready-to-post images for the owner and A28. Brand on every image: Gold Tally International logo and goldtallyinternational.com. Facts are copied from the published page and checked against it before rendering (tools/social_graphics.py).

| Folder | Files | Alt text |
|---|---|---|
| gold-karats-explained/ | carousel-1..5.png (1080 x 1350), pinterest.png (1000 x 1500), x-linkedin.png (1200 x 675) | Karat ladder 24K to 9K with fineness marks (999, 916, 875, 750, 585, 375), Gold Tally International. |
| gold-weight-units-around-the-world/ | same set | Unit cards: tola, vori, tael, luong, baht, pawn, troy ounce, each with grams, Gold Tally International. |
| what-moves-the-gold-price/ | same set | Six drivers of the gold price: interest rates, US dollar, central bank buying, investment demand, crises, local duty and tax, Gold Tally International. |
| travel-gold/ | carousel-1..5.png (cover with 4 countries, then UAE, India, Bangladesh, Pakistan), pinterest.png, x-linkedin.png | How much gold can you carry: UAE no weight limit, declare over AED 60,000; India 40 g or 20 g of jewellery duty free, bars up to 1 kg at 10%; Bangladesh 100 g of jewellery duty free, one 117 g bar at Tk 5,000 per bhori; Pakistan reasonable quantity, no gram limit. Gold Tally International. |
| how-to-pay-zakat-on-gold-step-by-step/ | carousel-1..5.png, pinterest.png, x-linkedin.png | Seven step zakat flow ending with pay 2.5% and record it, Gold Tally International. (The page has seven steps, not six.) |
| how-to-avoid-gold-scams/ | carousel-1..5.png, pinterest.png, x-linkedin.png | Six red flags of a gold scam: courier pickup, pressure and secrecy, price far below or far above spot, guaranteed returns, seller not on a regulator's register, Gold Tally International. |
| bajus-gold-price-history/ | square.png (1080), pinterest.png, x-linkedin.png, carousel-1..5.png | Step chart of the BAJUS 22K gold price per bhori from 20 June to 24 December 2026: high Tk 247,743 from 25 August, low Tk 194,964 from 22 November, latest Tk 202,079 from 24 December (about Tk 17,325 per gram), Gold Tally International. Rebuilt 26 Dec from src/static/data/bajus-history.json. |
| fed-rate-decision-and-gold/ | square.png (1080), x-linkedin.png | Bar chart of gold's average real return a year by US 10-year Treasury yield trend (World Gold Council, 1970 to March 2021): yield rising minus 1.34%, on hold 6.84%, falling 4.33%; the Fed raised its target range to 4.00% to 4.25% on 9 December 2026, next decision 27 January 2027, Gold Tally International. Rows relabelled 11 Dec from Fed stance to 10-year yield (A11). |
| how-to-pay-tax-on-selling-gold-in-the-uk/, -india/, -us/ | square.png (1080), x-linkedin.png each | (A28's alt text in each page file.) |
| gold-yearly-average-2021-2025/ | square.png (1080), x-linkedin.png (1200 x 675) | Bar chart of the yearly average gold price in US dollars per troy ounce, LBMA Gold Price PM, World Gold Council: 2021 $1,799; 2022 $1,800.09; 2023 $1,940.54; 2024 $2,386.2; 2025 $3,431.5; per gram of 24K $57.84 in 2021 and $110.33 in 2025. Gold Tally International. Page: /guides/gold-price-history-explained/. |
| gold-price-2026/ | square.png (1080), x-linkedin.png (1200 x 675) | Bar chart of the quarterly average gold price in US dollars per troy ounce, LBMA Gold Price PM, World Gold Council: Q3 2025 $3,456.5; Q4 2025 $4,135.2; Q1 2026 $4,872.9 (highest quarterly average on record); Q2 2026 $4,506.3; Q3 2026 $4,262.2 (23.3% above Q3 2025). Gold Tally International. Page: /guides/gold-price-2026/ (live from the 1 Jan noon deploy). A14, 1 Jan, for A27. |
| market-note/ | <date>-square.png (1080), <date>-x-linkedin.png (1200 x 675) | Gold market note: spot gold price with time and source, analysis desk reading, not a forecast. |

Carousel slides follow A28's scripts in ops/outbox/social/pages/<slug>.md (slide 1 cover, 2 and 3 facts, 4 sources, 5 link).

Re-render: `python3 tools/social_graphics.py <slug>`; the market note card rebuilds from src/static/data/market-brief.json with `python3 tools/social_graphics.py market-note` (run it after each new brief; it refuses to render if the brief has no spot price with a time).

New sets (10 Dec): `python3 tools/social_more.py [name]` re-renders travel-gold, the zakat and scams sets, the BAJUS chart (reads src/static/data/bajus-history.json, so a re-run picks up new rows) and the four single cards; it checks every figure against dist/site first.
