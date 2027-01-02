_PUR = {24: 1.0, 22: 0.9167, 21: 0.875, 18: 0.75, 14: 0.585, 10: 0.417, 9: 0.375}
_MARK = {24: "999", 22: "916", 21: "875", 18: "750", 14: "585", 10: "417", 9: "375"}
_rows = [[f"{k}K", _MARK[k], f"{_PUR[k] * 100:.1f}%", money(g(k)), money(10 * g(k))] for k in (24, 22, 21, 18, 14, 10, 9)]
_lot = [("Broken 9K chain", 9, 6.0), ("Odd 14K earrings and a ring", 14, 12.0), ("18K ring with worn shank", 18, 8.0), ("22K bangle", 22, 20.0)]
_lot_rows = []
_pure_tot = 0.0
for _n, _k, _w in _lot:
    _p = _w * _PUR[_k]
    _pure_tot += _p
    _lot_rows.append([_n, f"{_k}K", f"{_w:g} g", f"{_p:.2f} g", money(_w * g(_k))])
_melt = _pure_tot * g(24)
_DWT_G = 1.55517384
_OZT_G = 31.1034768
_unit_rows = [[f"{k}K", money(g(k)), money(g(k) * _DWT_G), money(g(k) * _OZT_G)] for k in (9, 10, 14, 18, 22)]
_lot_rows.append(["Total", "Mixed", f"{sum(w for _, _, w in _lot):g} g", f"{_pure_tot:.2f} g", money(_melt)])


def _scrap_dated(kind="p"):
    """Dated metal value per gram of scrap gold by karat at the reference spot price (A41, queue row 85).
    Gold value only, before any buyer's deduction; empty (or a plain answer for the FAQ) without a reference price."""
    from registry import REF, ref_has, money_ref, OZT_G
    if not REF:
        return "" if kind == "p" else ("Multiply the weight by the karat's purity and by today's price of one gram of pure gold. "
                                       "A buyer then pays a share of that metal value. See the karat price pages for today's figures.")
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    gr = REF["oz"] / OZT_G
    at = f"At the last reported spot price of {money_ref(REF['oz'], 'USD')} an ounce ({when})"
    usd = ", ".join(f"{k}K {money_ref(gr * _PUR[k], 'USD')}" for k in (9, 14, 18, 22))
    if kind == "faq":
        return (f"{at}, the gold in 1 gram of scrap was worth about {usd}. "
                "That is the full metal value; a buyer pays a share of it, so ask each buyer for its percentage.")
    gbp = ""
    if ref_has("GBP"):
        gbp = (f" In pounds, 9ct was {money_ref(gr * _PUR[9], 'GBP')} and 18ct {money_ref(gr * _PUR[18], 'GBP')} a gram "
               '(<a href="/gold-price/gbp/">gold price in pounds</a>).')
    return (f'<p>{at}, the gold in 1 gram of scrap was worth {usd}, before any buyer\'s deduction.{gbp} '
            f'The mixed lot in the example below would hold {money_ref(_pure_tot * gr, "USD")} of gold at that price. '
            'Prices move every day: the <a href="/gold-price/usd/#per-gram">gold price per gram by karat in US dollars</a> shows the live figure, per gram and per pennyweight.</p>')


guide("scrap-gold-explained", "Scrap Gold Price Today: How Much Is Old Gold Worth?", "Scrap gold price",
      "Scrap gold price today: what old and broken gold is worth per gram from 9K to 22K, what buyers and refiners deduct, and how to compare offers.",
      "sell", 8, EX + f'''
<p><strong>The scrap gold price is the value of the pure gold in your old or broken items, less what the buyer and the refiner keep. To find the metal value, multiply the weight in grams by the karat's purity and by the price of one gram of pure gold; a buyer then offers a share of that figure.</strong> How large that share is depends on the buyer, the amount you bring and how much testing and refining the lot needs, so the same 10 grams can fetch quite different offers on the same day.</p>
{_scrap_dated()}
<p>Run your own pieces through the <a href="/tools/gold-value-calculator/">gold value calculator</a> before you visit a buyer. It gives the full metal value at today's price, which is the number every offer should be compared with.</p>

<h2>What counts as scrap gold?</h2>
<p>The LBMA, the body that sets standards for the London bullion market, defines old scrap as gold from a previously made product that returns to the market as bullion. Its recycling study gives the main sources:</p>
<ul>
<li><strong>Jewellery</strong>, which the LBMA puts at well over 90% of old scrap worldwide. Broken chains, single earrings, outdated rings and pieces that no longer fit all count.</li>
<li><strong>Electronics</strong>, which it estimates at no more than 5% of scrap and more likely closer to 3%.</li>
<li><strong>Dental gold</strong>, which it puts at easily less than 1%.</li>
</ul>
<p>Bars are never counted as scrap in these statistics, because reformatting bullion is not recycling. Gold plated and gold filled items carry only a thin layer of gold over base metal, so their scrap value is small; our guide to <a href="/guides/gold-plated-vs-gold-filled-vs-vermeil/">plated, filled and vermeil</a> explains the marks.</p>

<h2>Scrap gold value per gram by karat</h2>
<p>The figures below are the full metal value at our <strong>example</strong> price, before any buyer's deduction. For today's numbers, use the karat price pages such as <a href="/gold-price/22k/">22K</a>, <a href="/gold-price/18k/">18K</a> and <a href="/gold-price/14k/">14K</a>; US buyers who quote per pennyweight can be checked against the <a href="/gold-price/14k/#per-gram">14K price per pennyweight and gram</a>.</p>
{tbl(["Karat", "Fineness mark", "Gold content", "Example metal value per gram", "Example metal value of 10 g"], _rows, "Scrap gold metal value by karat at an example price")}

<h2>Per gram, per pennyweight or per ounce?</h2>
<p>Buyers quote scrap gold in different units, and an offer only means something once you know which one. Many buyers in the United States quote per pennyweight (dwt), while most of the world quotes per gram, and refiners and bullion dealers quote per troy ounce. According to the US National Institute of Standards and Technology (NIST), 1 pennyweight is 1.55517384 g, and 1 troy ounce is 20 pennyweights or 31.1034768 g. So a price per pennyweight is for about one and a half grams, and a price per troy ounce is for about 31 grams.</p>
{tbl(["Karat", "Example metal value per gram", "Per pennyweight (1.555 g)", "Per troy ounce (31.103 g)"], _unit_rows, "Scrap gold metal value per gram, pennyweight and troy ounce at an example price")}
<p>All figures are <strong>examples</strong> of full metal value, before any buyer's deduction. To compare two offers, convert both to the same unit with the <a href="/tools/gold-unit-converter/">gold unit converter</a>. Our guide to <a href="/guides/gold-weight-units-around-the-world/">gold weight units</a> covers the tola, bhori, tael and other local units, and <a href="/guides/how-to-sell-gold-in-the-usa/">selling gold in the USA</a> shows how American buyers set their offers.</p>

<h2>Worked example: a mixed karat lot</h2>
<p>Most people bring a bag of different karats. Sort them by karat first, because each karat has a different value per gram. All prices are <strong>examples</strong>.</p>
{tbl(["Item", "Karat", "Weight", "Pure gold", "Example metal value"], _lot_rows, "Example scrap gold lot with mixed karats")}
<p>This lot holds {_pure_tot:.2f} g of pure gold with an example metal value of {money(_melt)}. A buyer offering 70% of that would pay {money(_melt * 0.7)}; one offering 90% would pay {money(_melt * 0.9)}. Those two percentages are illustrations of how offers differ, not typical rates. If a buyer weighs everything together and prices it all at the lowest karat, the 22K bangle is paid as if it were 9K, so ask for each karat to be weighed and priced separately.</p>

<h2>What a buyer deducts and why</h2>
<p>A scrap buyer does not keep the gold. It sells it on, directly or through a collector, to a refinery that melts, assays and purifies it. The LBMA describes most jewellery scrap reaching refiners through intermediary collectors, and says larger collectors may melt items into a crude bar before sending them. In North America, its refining study says large retailers and pawnbrokers usually deal directly with refiners on the LBMA Good Delivery List, while smaller shops use aggregators.</p>
<p>Each step takes a cut. Trade magazine JCK reported in September 2026 that one New York refiner, United Precious Metal Refining, charges a flat $100 or 2% to 3% of the gold's value, whichever is larger. In the same article, a buyer advised jewellers to pay the public 50% to 70% of gold content. Those figures describe one refiner and one adviser, not a rule, but they show why a high street offer sits well below the full metal value.</p>
<p>Market buyers work the same way. In Lagos and Abuja, used gold is often bought by traders known as "Aboki" testers, who test it, buy it and resell it at a margin, as a Lagos jewellery retailer describes them (Azarai, April 2026). Their offer sits below the world value of the gold content, so work that value out first: our <a href="/guides/gold-rate-in-lagos-today/">gold rate in Lagos</a> page gives it per gram in naira for 24K to 18K.</p>

<h2>How buyers test scrap gold</h2>
<p>The JCK article lists the checks a careful buyer makes before paying:</p>
<ul>
<li>A strong magnet to find steel clasps, springs and cores, which are not gold. See <a href="/guides/magnet-test-for-gold/">does gold stick to a magnet</a>.</li>
<li>Filing a small notch before an acid or XRF test, because plating can hide base metal and XRF only reads a few microns deep.</li>
<li>Testing several links of a chain, especially near the clasp, and allowing for solder, which may be a lower karat than the piece.</li>
</ul>
<p>Our guide on <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> explains each method. Stamps help, but a buyer pays on the test result, not the stamp.</p>

<h2>How much scrap gold is sold?</h2>
<p>The World Gold Council reports recycled gold supply each quarter. In the third quarter of 2026, recycling was 314.5 tonnes, down 8% from 342.7 tonnes a year earlier and the lowest quarterly total since the fourth quarter of 2023. The Council said India's recycling fell 12% year on year as households pledged gold for loans and exchanged old jewellery for new instead of selling it. Exchange has no net effect on supply, so it is not counted. Recycling rose 12% in Europe and 8% in the United States over the same period.</p>
<p>Exchange matters for sellers too. In India, the Gulf and much of Asia, a jeweller will often credit old gold against a new piece. Compare that credit with a cash offer, and check the making charge on the new item, explained in <a href="/guides/gold-making-charges-explained/">gold making charges</a>. Some local trade bodies publish their buy-back figure: the Coimbatore Jewellers Association's list of 19 December 2026 gave a 22K return rate of ₹10,633 per gram against a selling rate of ₹11,685, about 91% of it, as our <a href="/guides/gold-rate-in-coimbatore-today/">gold rate in Coimbatore</a> page records.</p>

<h2>Getting a fair scrap offer</h2>
<ol>
<li>Weigh each piece at home on a scale that reads to 0.01 g and note the karat stamp.</li>
<li>Work out the metal value per karat with the <a href="/tools/gold-value-calculator/">gold value calculator</a>.</li>
<li>Ask each buyer what percentage of metal value they pay for each karat, and get the offer in writing.</li>
<li>Watch the item being weighed and tested, and take back anything you decide not to sell.</li>
</ol>
<p>For the full selling process, read <a href="/guides/how-to-sell-gold-safely/">how to sell gold safely</a> and <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">how to get the best price for gold jewellery</a>.</p>''',
      faqs=[("How much is 1 gram of scrap gold worth today?", _scrap_dated("faq")),
            ("How is the scrap gold price calculated?", "Multiply the weight in grams by the karat's purity and by the price of one gram of pure gold. That is the metal value. A buyer pays a share of it to cover testing, refining and margin."),
            ("What percentage of spot do scrap gold buyers pay?", "It varies by buyer and lot size. JCK reported in September 2026 that one adviser told jewellers to pay the public 50% to 70% of gold content. Ask each buyer for their percentage in writing."),
            ("Is broken gold worth less than whole gold?", "As scrap, no. Buyers pay on weight and purity, so a broken 18K chain is worth the same per gram of gold as an unbroken one."),
            ("Can I mix different karats when selling scrap gold?", "You can bring them together, but ask for each karat to be weighed and priced separately so higher karats are not paid at a lower rate.")],
      tools=[("/tools/scrap-gold-calculator/", "Scrap Gold Calculator"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity"), ("/gold-price/22k/", "22K gold price"), ("/tools/gold-unit-converter/", "Gold Unit Converter")],
      keyfigs=[("Jewellery share of old scrap", "over 90%"), ("Recycling Q3 2026", "314.5 t"), ("Change on a year earlier", "minus 8%")],
      date="2026-12-11", updated="2026-12-26",
      sources=[("LBMA: Spotlight on Gold Recycling, chapter 2, profile of recycling", "https://www.lbma.org.uk/publications/spotlight-on-gold-recycling/chapter-2-profile-of-recycling"),
               ("LBMA: Spotlight on North American Gold and Silver Refining, chapter 3, recycling", "https://www.lbma.org.uk/publications/spotlight-on-north-american-gold-silver-refining/chapter-3-recycling"),
               ("World Gold Council: Gold Demand Trends Q3 2026, supply", "https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-q3-2026/supply"),
               ("JCK, 16 September 2026: When the gold rush broke the refining pipeline", "https://www.jckonline.com/editorial-article/refining-pipeline-scrap-gold/"),
               ("NIST Office of Weights and Measures: Conversion factors for precious metal sales", "https://www.nist.gov/document/precious-metals-conversion-information-march2015pdf"),
               ("Azarai: Dubai gold vs Italian gold vs Saudi gold in Nigeria (April 2026, retailer's guide)", "https://www.azarai.com/blogs/learn/dubai-gold-vs-italian-gold-vs-saudi-gold-nigeria")])
