_k10 = g(10)
_items = []
for _name, _w in (("Small pendant", 1.5), ("Thin ring", 2.5), ("Class ring", 8), ("Chain", 10), ("Heavy bracelet", 25)):
    _items.append([_name, f"{_w:g} g", f"{_w * 0.417:.2f} g", money(_w * _k10)])
_PUR = {24: 1.0, 22: 0.9167, 18: 0.75, 14: 0.585, 10: 0.417, 9: 0.375}
_cmp = []
for _k, _mark in ((24, "999"), (22, "916"), (18, "750"), (14, "585"), (10, "417"), (9, "375")):
    _cmp.append([f"{_k}K", _mark, f"{_PUR[_k] * 100:.1f}%", money(g(_k)), f"{_PUR[_k] / _PUR[10]:.2f}x" if _k != 10 else "1.00x"])

guide("10k-gold-worth", "Is 10K Gold Real and Worth Anything? Ring and Chain Value", "10k gold worth",
      "Yes. 10K gold is real and 41.7% pure. See what a 10K ring or chain is worth in metal, what the 417 stamp means, and what share gold buyers pay.",
      "karat", 7, EX + f'''
<p><strong>Yes, 10k gold is worth something: it is 41.7% pure gold by weight, so every 10 grams of 10k contains about 4.17 grams of pure gold. At our example price of {money(g())} per gram of pure gold, 10k gold is worth about {money(_k10)} per gram in metal value.</strong> What a buyer actually pays you is a share of that metal value, and depends on the weight, the purity once tested, and the buyer's margin. Today's live figure is on the <a href="/gold-price/10k/">10K gold price per gram</a> page.</p>
<p>Karat measures purity in 24ths: 10 parts gold out of 24 gives 41.67%, which jewellers round to 41.7% and stamp as 417 or 10K. The rest of the alloy is other metals such as silver, copper or zinc, which have little or no resale value at a gold buyer.</p>

<h2>10k gold value per gram compared with other karats</h2>
<p>The table shows the metal value per gram of each karat at our <strong>example</strong> price. For today's figure, see the <a href="/gold-price/10k/">10K gold price</a> page.</p>
{tbl(["Karat", "Fineness mark", "Gold content", "Example value per gram", "Gold compared with 10K"], _cmp, "Value per gram of 10K gold compared with other karats at an example price")}
<p>An 18K piece holds about 1.8 times as much gold as a 10K piece of the same weight, and 24K about 2.4 times. All purities are listed in <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> and explained in the <a href="/guides/gold-karats-explained/">gold karat chart</a>.</p>

<h2>How much is a 10k gold ring or chain worth?</h2>
<p>Multiply the weight in grams by 0.417 to find the pure gold, then multiply by the price of pure gold. The examples below use common weights and our <strong>example</strong> price. They show metal value only, not what a shop would charge for a new piece or the design value of a branded item.</p>
{tbl(["Item", "Example weight", "Pure gold inside", "Example metal value"], _items, "Example metal value of 10K gold items at an example price")}
<p>Weigh your piece on a scale that reads to 0.01 g and run the figure through the <a href="/tools/gold-value-calculator/">gold value calculator</a>, which works for any karat. If you only know one purity, the <a href="/tools/karat-purity-converter/">karat and purity converter</a> translates between karats, percentages and fineness marks.</p>

<h2>Is 10k real gold?</h2>
<p>Yes. In the United States, the Federal Trade Commission's Guides for the Jewelry, Precious Metals, and Pewter Industries let a solid gold alloy be described as gold only with its karat stated in front, as in "10 Karat Gold" or "10K". The word "gold" on its own is reserved for 24 karat.</p>
<p>For many years, the FTC Guides advised against calling any alloy below 10 karats gold. In its 2018 revision, published in the Federal Register on 16 August 2018, the FTC removed that threshold, saying it was no longer needed to prevent deception, as long as the karat is disclosed clearly. The 10 karat floor still applies to gold plating: under the Guides, gold electroplate and mechanically plated products must use a gold alloy of at least 10 karat fineness.</p>
<p>The Guides also allow a small tolerance when an item is tested. A gold article that contains no solder may test up to three parts per thousand below its marked fineness. If the part tested contains solder, the tolerance is seven parts per thousand.</p>

<h2>How to tell if your 10k gold is genuine</h2>
<ul>
<li><strong>Look for the mark.</strong> 10K, 10KT or 417 is usually stamped inside a ring band or near a clasp. Our <a href="/guides/gold-hallmarks-explained/">hallmarks guide</a> lists marks by country.</li>
<li><strong>Watch for plating marks.</strong> GP, GEP, HGE or GF after the karat means the gold is a surface layer over another metal, not solid gold. See <a href="/guides/gold-plated-vs-gold-filled-vs-vermeil/">gold plated vs gold filled vs vermeil</a>.</li>
<li><strong>Try a magnet.</strong> Gold is not magnetic, so a strong pull means a steel or iron core. A piece that passes can still be fake, as our <a href="/guides/magnet-test-for-gold/">magnet test guide</a> explains.</li>
<li><strong>Have it tested.</strong> A stamp is a claim, not proof. A jeweller can check it with an acid test or an XRF analyser, and our guide on <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> explains each method.</li>
</ul>

<h2>What will a buyer pay for 10k gold?</h2>
<p>A gold buyer or refiner pays a percentage of the metal value, not the full amount, to cover testing, refining and its margin. Lower karats carry more alloy that must be refined out, so ask each buyer what percentage of the melt value they pay for 10K specifically, and compare offers in writing. Weigh the piece yourself first so you can check the buyer's scale. Our guide to the <a href="/guides/scrap-gold-explained/">scrap gold price</a> works through a mixed karat example, and <a href="/guides/how-to-sell-gold-in-the-usa/">where to sell gold in the USA</a> compares buyer types and state ID rules.</p>
<p>Our guides on <a href="/guides/how-to-sell-gold-safely/">how to sell gold safely</a> and <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">getting the best price for gold jewellery</a> cover how offers are built. For a direct comparison with the next karat up, read <a href="/guides/18k-vs-14k-gold/">18K vs 14K gold</a> or <a href="/guides/how-much-is-a-14k-gold-chain-worth/">how much a 14K chain is worth</a>.</p>''',
      faqs=[("How much is 10k gold worth per gram?", f"10k gold is 41.7% pure, so its metal value is 0.417 times the price of a gram of pure gold. At our example price that is about {money(_k10)} per gram. Check the 10K price page for today's figure."),
            ("Is 10k gold real gold?", "Yes. It is a solid alloy containing 41.7% gold by weight. In the United States the FTC Guides require it to be marked with its karat, such as 10K or 10 Karat Gold."),
            ("What is the difference between 10k and 14k gold?", "10k gold is 41.7% pure and 14k is 58.5% pure, so a 14k piece holds about 1.4 times as much gold as a 10k piece of the same weight, and is worth more for its metal."),
            ("What does 417 mean on gold?", "417 is the fineness mark for 10K gold: 417 parts of pure gold per 1,000."),
            ("Do pawn shops buy 10k gold?", "Gold buyers and pawn shops generally buy 10k gold and pay a percentage of its metal value. Ask for the percentage and compare written offers.")],
      tools=[("/gold-price/10k/", "10K gold price"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity")],
      keyfigs=[("Gold content", "41.7%"), ("Fineness mark", "417"), ("Gold in 10 g of 10K", "4.17 g")],
      date="2026-12-10", updated="2026-12-14",
      sources=[("eCFR: 16 CFR 23.3, misuse of the word gold", "https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-23/section-23.3"),
               ("Federal Register: Guides for the Jewelry, Precious Metals, and Pewter Industries, 16 August 2018", "https://www.govinfo.gov/content/pkg/FR-2018-08-16/html/2018-17454.htm"),
               ("MJSA: Karat Concerns", "https://mjsa.org/publications/online-library/Karat-Concerns")])
