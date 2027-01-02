from registry import ref_mk
_m14 = "".join(f'<a class="mk" href="{{CURBASE}}{_c.lower()}/{{CURSUFFIX}}">{ref_mk(_c, _n, 14)}</a>' for _c, _n in (("USD", "United States"), ("CAD", "Canada"), ("GBP", "United Kingdom"), ("AED", "United Arab Emirates")))
_m14 = f'<div class="markets" data-markets="USD,CAD,GBP,AED" data-base="{{CURBASE}}" data-suffix="{{CURSUFFIX}}" style="margin:18px 0">{_m14}</div>'
_r14 = [[f"{_w} g", f"{_w * 0.585:.2f} g", money(melt(_w, 14)), money(melt(_w, 14, "GBP"), "GBP")] for _w in (1, 2, 5, 10, 20)]
_tol = [["14 karat as a fraction (14 ÷ 24)", "583.3", "58.33%"],
        ["Lowest allowed, article without solder (583.3 minus 3)", "580.3", "58.03%"],
        ["Lowest allowed, article with solder (583.3 minus 7)", "576.3", "57.63%"],
        ["Hallmark standard for 14K (585)", "585.0", "58.50%"]]

guide("14k-gold-stamp-meaning", "14K Stamp Meaning: What 14K, 14KT and 585 Mean on Gold", "14K stamp meaning",
      "A 14K stamp means the piece is sold as 14 karat gold: 14 parts gold in 24, about 58.3%. What 14KT, 585 and 14K GF mean, the US rules and the value per gram.",
      "karat", 6, EX + f'''
<p><strong>A 14K stamp means the maker is selling the piece as 14 karat gold: 14 parts of pure gold in every 24, or about 58.3% gold.</strong> 14K, 14KT, 14 Kt. and 14 Karat all mean the same thing, and 585 is the same alloy written in parts per thousand. A piece stamped only 14K is a claim of solid 14 karat gold. If letters such as GF, GP, RGP or HGE follow the 14K, the piece is a base metal with a layer of 14K gold on it.</p>

<h2>What each 14K stamp means</h2>
{tbl(["Stamp", "What it claims", "Where you see it"], [
    ["14K, 14KT, 14 Kt., 14 Karat", "Solid gold, 14 parts in 24", "United States, Canada and jewellery sold worldwide"],
    ["585", "Solid gold, 585 parts in 1,000 (14 karat)", "UK and European hallmarks, Gulf, Turkey and imported pieces"],
    ["14ct", "The same as 14K, with carat spelled the British way", "United Kingdom"],
    ["14K GF or 14K Gold Filled", "A layer of 14K gold bonded over a base metal", "Gold filled jewellery"],
    ["14K GP, 14K HGE, 14K RGP", "Base metal plated or electroplated with 14K gold", "Gold plated jewellery"],
], "Common 14K stamps and what they mean")}
<p>The US Federal Trade Commission's Jewelry Guides list "14 Karat", "14 Kt." and "14 K." as ways to state 14 karat fineness, with or without the word gold. The letters after 14K change everything for value: a gold filled or plated piece holds a small fraction of the gold in a solid piece of the same weight. Our guide to <a href="/guides/gold-plated-vs-gold-filled-vs-vermeil/">gold plated, gold filled and vermeil</a> explains each layer.</p>

<h2>Is 14K gold real gold?</h2>
<p>Yes. 14K gold is a real gold alloy: 58.3% gold by the karat fraction, mixed with metals such as silver, copper, zinc, nickel or palladium, which make it harder and set its colour. Yellow, white and rose 14K hold the same share of gold; only the other metals differ, as our <a href="/guides/white-gold-vs-yellow-gold/">white gold vs yellow gold</a> guide shows.</p>
<p>The stamp on its own is still only the maker's claim, so a 14K mark with nothing beside it deserves a test before you rely on it. <a href="/guides/how-to-tell-if-gold-is-real/">How to tell if gold is real</a> lists the tests jewellers and buyers use. In the UK and other countries with compulsory hallmarking, an assay office tests the piece and strikes 585 with its own mark.</p>

<h2>What US rules say about a 14K mark</h2>
<p>The FTC Jewelry Guides, 16 CFR 23.3 ("Misrepresentation as to gold content"), set out how gold may be described in the United States:</p>
<ul>
<li><strong>A karat number must come with the word gold on an alloy.</strong> Calling an alloy simply "gold", with no karat stated immediately before it, is treated as misleading. Pure 24 karat gold is the exception.</li>
<li><strong>Tolerances come from the National Gold and Silver Stamping Act.</strong> The guide gives a permitted tolerance of three parts per thousand for gold that contains no solder, and seven parts per thousand when the part tested contains solder.</li>
<li><strong>Gold layers must be disclosed.</strong> Gold filled, rolled gold plate and gold plate must be described as a layer over a base metal, and the gold used for these layers must be at least 10 karat.</li>
</ul>
<p>Applied to 14 karat, those tolerances give the lowest gold content a US piece stamped 14K may have. The figures are our arithmetic from the FTC rule:</p>
{tbl(["Measure", "Parts per thousand", "Gold content"], _tol, "Gold content of a piece stamped 14K under US rules")}
<p>The hallmark standard of 585 sits a little above the exact fraction of 14 ÷ 24. So a UK or European piece hallmarked 585 must hold at least 58.5% gold, while a US piece stamped 14K may hold slightly less. <a href="/guides/what-is-585-gold/">What is 585 gold</a> covers the 585 mark and the Hallmarking Convention in full. The <a href="/gold-price/14k/#stamp-tolerance">14K gold price per gram at each fineness</a> puts today's dollar value on every row of this table.</p>

<h3>Is 10K still the lowest karat in the US?</h3>
<p>Many guides still say that nothing under 10 karat may be sold as gold in the US. That changed in 2018. In the revised Jewelry Guides published in the Federal Register on 16 August 2018, the FTC removed the thresholds for gold and silver alloys, so solid gold below 10 karat may now be called gold if an accurate karat fineness is shown just as clearly. The 10 karat minimum still applies to the gold layer on plated and gold filled pieces. For what a low karat piece is worth, see <a href="/guides/10k-gold-worth/">how much 10K gold is worth</a>.</p>

<h2>14K gold value per gram today</h2>
<p>The 14K line on each card below is the live value of one gram of 14K gold, from the world spot price and today's exchange rate. A shop adds a making charge and tax when it sells, and a buyer deducts a margin when it buys. The <a href="/gold-price/14k/">14K gold price</a> page shows the figure per gram, per 10 grams and per ounce in 36 currencies.</p>
{_m14}
<p>The gold value of a 14K piece is its weight times 0.585 times the price of pure gold. The table uses the example price to show the method.</p>
{tbl(["Weight", "Pure gold inside", "Value in USD", "Value in GBP"], _r14, "Example gold value of 14K gold by weight")}
<p>Enter the weight and choose 14K in the <a href="/tools/gold-value-calculator/">gold value calculator</a> for the figure at today's price, or use the <a href="/tools/karat-purity-converter/">karat and purity converter</a> for any other mark. <a href="/guides/how-much-is-a-14k-gold-chain-worth/">How much is a 14K gold chain worth</a> works through a full example with a buyer's margin.</p>

<h2>14K compared with other karats</h2>
<p>14K holds less gold than 18K or 22K, so it costs less per gram and wears better, and its colour is paler. It holds more gold than 10K or 9K. The side by side comparison of price, wear and resale is in <a href="/guides/18k-vs-14k-gold/">18K vs 14K gold</a>, and every karat with its fineness mark is in <a href="/guides/gold-karats-explained/">gold karats explained</a> and on our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page.</p>
<p>When you sell a 14K piece, the buyer pays for the gold inside it, not for the stamp, the design or the making charge. Weigh it, check the full stamp for GF or GP letters, and compare each offer as a share of the melt value. <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">Getting the best price for gold jewellery</a> explains the deductions buyers make.</p>''',
      faqs=[("What does 14K mean on jewelry?", "It means the piece is sold as 14 karat gold: 14 parts of pure gold in 24, about 58.3% gold. The rest is other metals that make it harder and set its colour."),
            ("Is 14K gold real gold?", "Yes. A piece stamped only 14K is a solid gold alloy with about 58.3% gold. If the stamp also says GF, GP, RGP or HGE, it is base metal with a layer of 14K gold."),
            ("Is 14KT the same as 14K?", "Yes. 14K, 14KT, 14 Kt. and 14 Karat are different ways of writing 14 karat. The US Jewelry Guides list these forms as ways to state the fineness."),
            ("Is 14K the same as 585?", "Yes, they are the same alloy. 585 states 14 karat in parts per thousand. The hallmark standard of 585 is slightly above the exact fraction of 14 ÷ 24, which is 583.3.")],
      tools=[("/gold-price/14k/", "14K gold price today"), ("/tools/karat-purity-converter/", "Karat and Purity Converter"), ("/tools/gold-value-calculator/", "Gold Value Calculator")],
      keyfigs=[("14K gold", "14 parts in 24"), ("Gold content", "58.3% (585 hallmark: 58.5%)"), ("US tolerance, no solder", "3 parts per 1,000")],
      sources=[("US Code of Federal Regulations, 16 CFR 23.3: misrepresentation as to gold content (FTC Jewelry Guides)", "https://www.law.cornell.edu/cfr/text/16/23.3"),
               ("eCFR: Title 16, Part 23, section 23.3 (current text)", "https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-23/section-23.3"),
               ("Federal Register, 16 August 2018: Guides for the Jewelry, Precious Metals, and Pewter Industries (final revision)", "https://www.govinfo.gov/content/pkg/FR-2018-08-16/pdf/2018-17454.pdf")],
      date="2026-12-22")
