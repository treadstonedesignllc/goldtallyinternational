from registry import ref_mk
_m585 = "".join(f'<a class="mk" href="{{CURBASE}}{_c.lower()}/{{CURSUFFIX}}">{ref_mk(_c, _n, 14)}</a>' for _c, _n in (("USD", "United States"), ("EUR", "Euro area"), ("GBP", "United Kingdom"), ("AED", "United Arab Emirates")))
_m585 = f'<div class="markets" data-markets="USD,EUR,GBP,AED" data-base="{{CURBASE}}" data-suffix="{{CURSUFFIX}}" style="margin:18px 0">{_m585}</div>'
_r585 = [[f"{_w} g", f"{_w * 0.585:.3f} g", money(melt(_w, 14)), money(melt(_w, 14, "EUR"), "EUR"), money(melt(_w, 14, "GBP"), "GBP")] for _w in (1, 5, 10, 20, 50)]
_c585 = [[f"{_k}K", _f, f"{_p * 100:g}%", f"{10 * _p:.2f} g"] for _k, _f, _p in ((24, "999", 0.999), (22, "916", 0.916), (18, "750", 0.75), (14, "585", 0.585), (9, "375", 0.375))]

guide("what-is-585-gold", "What Is 585 Gold? 14 Karat, 58.5% Pure, Stamp Meaning", "585 gold",
      "585 gold is 14 karat gold, 58.5% pure. What the 585 stamp means in the UK, Europe, the US and the Gulf, the marks beside it, and its value per gram.",
      "karat", 6, EX + f'''
<p><strong>585 gold is 14 karat gold.</strong> The number means 585 parts of pure gold in every 1,000, or 58.5%. The other 41.5% is other metals, which make the piece harder and set its colour. A ring, chain or earring stamped 585 is being sold as 14K, and the gold in it is worth 58.5% of the price of the same weight of pure gold.</p>

<h2>Why 14K is stamped 585</h2>
<p>Karats count gold in parts of 24, so 14 karat means 14 parts gold out of 24. 14 divided by 24 is 0.5833. Hallmarks state purity in parts per thousand, and the legal standard for 14K in hallmarking systems is set at 585, a little above the exact fraction. You will see the same alloy called 585, 14K, 14 kt or 14 carat. The figures for every karat are in <a href="/guides/gold-karats-explained/">gold karats explained</a> and on our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page.</p>
{tbl(["Karat", "Hallmark", "Pure gold", "Pure gold in 10 g"], _c585, "585 compared with other gold hallmarks")}
<p>A 10 g piece of 585 gold holds 5.85 g of pure gold. The same weight in 750 (18K) holds 7.5 g, and in 916 (22K) about 9.16 g. That gap is why a 14K chain costs much less per gram than a 22K chain of the same weight. Our <a href="/guides/what-is-916-gold/">916 gold</a> guide explains the 22K mark in the same way.</p>

<h2>Where the 585 mark is used</h2>
{tbl(["Where", "How 14K is marked", "Rule or body"], [
    ["United Kingdom", "585 inside a hallmark struck by a UK assay office", "UK Assay Offices, Hallmarking Guidance Notes (2022)"],
    ["Countries in the Hallmarking Convention", "Common Control Mark showing the metal and 585", "International Hallmarking Convention"],
    ["United States", "14 Karat, 14K or 14 Kt.", "FTC Jewelry Guides, 16 CFR 23.3"],
    ["Dubai", "14K, sold at a published daily 14K rate", "Dubai Jewellery Group rate list"],
], "How 14K gold is marked in different markets")}
<ul>
<li><strong>United Kingdom:</strong> 585 is one of the UK standards of fineness for gold, listed in the hallmarking guidance notes published by the UK assay offices. A UK hallmark also carries a sponsor's mark for the maker or importer and the mark of the assay office that tested the piece. <a href="/guides/gold-hallmarks-explained/">Gold hallmarks explained</a> shows how to read each part.</li>
<li><strong>Hallmarking Convention countries:</strong> under the International Hallmarking Convention, gold 585 is one of five standards of fineness that are legal in every contracting state (the others are gold 750, platinum 950, silver 925 and silver 800). The Convention's Common Control Mark shows that an article has been tested, and its first type states the metal and the fineness in parts per thousand. UK assay offices strike it, and the UK has been a member of the Convention since 1976. Members accept marked articles only in a fineness that is legal in the importing country.</li>
<li><strong>United States:</strong> the Federal Trade Commission's Jewelry Guides describe gold content by karat, with marks such as "14 Karat", "14K" or "14 Kt." (see <a href="/guides/14k-gold-stamp-meaning/">14K stamp meaning</a>) The section applies the tolerances of the National Stamping Act, which the guide gives as three parts per thousand for an article without solder and seven parts per thousand when solder is present.</li>
<li><strong>Dubai:</strong> the Dubai Jewellery Group added a 14K rate to its daily retail rates in November 2025, alongside 24K, 22K, 21K and 18K. Our guide on <a href="/guides/how-to-buy-gold-in-dubai/">buying gold in Dubai</a> explains how those rates are set.</li>
</ul>

<h2>Marks you may see next to 585</h2>
<p>A number on its own is the maker's claim. What sits next to it tells you who tested the piece and whether the gold runs all the way through.</p>
<ul>
<li><strong>An assay office mark or the Common Control Mark</strong> means an independent office tested the metal before it was sold.</li>
<li><strong>A maker's or sponsor's mark</strong> (initials in a shield) names the business responsible for the piece.</li>
<li><strong>GF, GP, HGE or RGP</strong> beside 14K or 585 describe a layer of gold over another metal, not solid gold. The gold value of such a piece is a small fraction of a solid 14K piece. See <a href="/guides/gold-plated-vs-gold-filled-vs-vermeil/">gold plated, gold filled and vermeil</a>.</li>
<li><strong>A stamp with no other mark</strong> needs a test before you rely on it. <a href="/guides/how-to-tell-if-gold-is-real/">How to tell if gold is real</a> lists the tests a buyer or assay office uses.</li>
</ul>

<h2>585 gold price per gram today</h2>
<p>The 14K line on each card below is the live value of one gram of 585 gold, worked out from the world spot price and today's exchange rate. Shops add making charges and tax when they sell, and deduct a margin when they buy. The <a href="/gold-price/14k/">14K gold price</a> page shows the same figure per gram, per 10 grams and per ounce in 36 currencies.</p>
{_m585}
<p>The value of 585 gold is its weight times 0.585 times the price of pure gold. The table uses the example price to show the method.</p>
{tbl(["Weight", "Pure gold inside", "Value in USD", "Value in EUR", "Value in GBP"], _r585, "Example values of 585 gold")}
<p>For a figure at today's price, enter the weight and choose 14K in the <a href="/tools/gold-value-calculator/">gold value calculator</a>, or use the <a href="/tools/karat-purity-converter/">karat and purity converter</a> for any other fineness. <a href="/guides/how-much-is-a-14k-gold-chain-worth/">How much is a 14K gold chain worth</a> works through a full example with a buyer's margin.</p>

<h2>Is 585 gold good for jewellery?</h2>
<p>14K holds less gold than 18K or 22K, so it is harder wearing and costs less per gram, and its colour is paler. That suits rings, chains and other pieces worn every day. Higher karats hold more gold per gram and keep a deeper yellow colour, but scratch and bend more easily. Our <a href="/guides/18k-vs-14k-gold/">18K vs 14K gold</a> comparison sets out price, wear and resale side by side.</p>
<p>When you sell 585 gold, the buyer pays for the gold inside it. Work out the melt value from the weight and today's 14K price first, then compare each offer as a share of that figure. <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">Getting the best price for gold jewellery</a> explains the deductions buyers make.</p>''',
      faqs=[("Is 585 gold real gold?", "Yes. 585 gold is 14 karat gold, containing 58.5% pure gold. The rest is other metals that make it harder and set its colour."),
            ("Is 585 the same as 14K?", "Yes. 585 is the hallmark fineness for 14 karat gold. 14 divided by 24 is 0.5833, and the hallmarking standard for 14K is 585 parts per thousand."),
            ("How much is 585 gold worth per gram?", "One gram of 585 gold holds 0.585 g of pure gold, so it is worth 58.5% of the price of a gram of pure gold. The cards on this page show that figure live in US dollars, euros, pounds and dirhams."),
            ("Which is better, 585 or 750 gold?", "Neither is better in every way. 750 (18K) holds 75% gold and costs more per gram; 585 (14K) holds 58.5% gold, costs less and is harder wearing.")],
      tools=[("/gold-price/14k/", "14K gold price today"), ("/tools/karat-purity-converter/", "Karat and Purity Converter"), ("/tools/gold-value-calculator/", "Gold Value Calculator")],
      keyfigs=[("585 gold", "14 karat"), ("Pure gold", "58.5%"), ("Other metals", "41.5%")],
      sources=[("International Hallmarking Convention: How is the Convention working? (Common Control Mark; gold 585 legal in all contracting states)", "https://hallmarkingconvention.org/en/about-how-is-the-convention-working"),
               ("International Hallmarking Convention: country profile, United Kingdom (member since 1976)", "https://hallmarkingconvention.org/en/country-profile/united-kingdom"),
               ("UK Assay Offices: Hallmarking Guidance Notes, November 2022 (standards of fineness, Convention hallmark)", "https://assets.publishing.service.gov.uk/media/63a333b9d3bf7f37654767e0/hallmarking-guidance-notes.pdf"),
               ("US Code of Federal Regulations, 16 CFR 23.3: misrepresentation as to gold content (FTC Jewelry Guides)", "https://www.law.cornell.edu/cfr/text/16/23.3")],
      date="2026-12-21")
