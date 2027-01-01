_PUR = {24: 0.999, 22: 0.9167, 21: 0.875, 18: 0.75, 14: 0.585, 10: 0.417, 9: 0.375}
_MARK = {24: "999", 22: "916", 21: "875", 18: "750", 14: "585", 10: "417", 9: "375"}
_alloy = [[f"{k}K", _MARK[k], f"{_PUR[k] * 100:.1f}%", f"{100 - _PUR[k] * 100:.1f}%", f"{10 * (1 - _PUR[k]):.2f} g"] for k in (24, 22, 21, 18, 14, 10, 9)]

guide("magnet-test-for-gold", "How to Tell If Gold Is Real With a Magnet: The Magnet Test", "Does gold stick to a magnet",
      "Does gold stick to a magnet? No, pure gold is weakly repelled. How to do the magnet test on rings, chains and bars, why clasps stick, and what to test next.",
      "mark", 7, f'''
<p><strong>To tell if gold is real with a magnet, hold a strong magnet against each part of the piece in turn. Real gold is not attracted, so if the body of a ring, chain, coin or bar pulls firmly towards the magnet, it is not solid gold.</strong> Gold does not stick to a magnet because pure gold is diamagnetic, which means it is very weakly pushed away by a magnetic field, far too weakly to notice with an ordinary magnet. So if a piece sold as solid gold is pulled firmly towards a magnet, the part that moved is not gold. The test only works one way, though: a piece that does not react is not proven to be gold, because many common fakes are not magnetic either.</p>
<p>The physics department of the University of Illinois explains it in plain terms in its Ask the Van service: the magnet test only shows whether an item is made of iron or another strongly magnetic material. If it is attracted, it is certainly not pure gold; if it is not attracted, that does not show it is gold.</p>

<h2>What the magnet test shows and what it does not</h2>
{tbl(["Result", "What it means", "Next step"], [
    ["Strong pull on the whole piece", "Not solid gold. Likely steel or iron, perhaps gold plated", "Treat it as base metal unless a test says otherwise"],
    ["Pull only at the clasp or spring", "The clasp or spring may contain iron or steel; the rest may still be gold", "Test the chain or band away from the clasp"],
    ["Faint or no reaction", "Could be gold, or a non magnetic fake", "Check marks, weight and a proper test"],
], "What a magnet test result means for gold")}
<p>The <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> guide covers the tests that can confirm gold, from acid and electronic testers to XRF. The magnet test is only a first screen. Where no assay office marks jewellery, buyers lean on traders' own checks: our <a href="/guides/gold-rate-in-lagos-today/">gold rate in Lagos</a> page sets out how market traders in Aguda and Tejuosho test a piece, and why a stamp alone can be faked.</p>

<h2>Why gold is not magnetic</h2>
<p>Most materials respond to a magnet in one of three ways. Ferromagnetic metals such as iron and nickel are strongly attracted. Paramagnetic materials are attracted very weakly. Diamagnetic materials are very weakly repelled. The sources below place the metals you are most likely to meet:</p>
{tbl(["Material", "Response to a magnet", "Source"], [
    ["Gold", "Diamagnetic: very weakly repelled", "University of Illinois Physics Van; Bullion By Post"],
    ["Copper", "Very weakly diamagnetic", "University of Illinois Physics Van"],
    ["Silver", "Diamagnetic", "Bullion By Post"],
    ["Tungsten", "Paramagnetic: weakly attracted, too weak to feel with a standard magnet", "Silver Bullion (Singapore)"],
    ["Manganese (as an impurity)", "Paramagnetic", "University of Illinois Physics Van"],
    ["Iron and nickel", "Ferromagnetic: strongly attracted", "Silver Bullion (Singapore); Bullion By Post"],
], "How common metals respond to a magnet")}
<p>The Illinois physicists add that gold alloyed with a large share of iron can become magnetic, but only when very cold, so this does not affect normal jewellery. They also note that impurities can hide gold's weak repulsion, so not seeing it does not prove a piece is fake.</p>

<h2>Why the test misses most good fakes</h2>
<p>Serious counterfeiters choose metals that pass easy checks. Tungsten is the main example: its density is close to gold's, so a tungsten core inside a gold skin can match a real bar's weight and size. Silver Bullion, a Singapore bullion dealer, says almost all high end fake bars use tungsten as a filler, and that tungsten's weak attraction cannot be detected with a standard magnet. Copper, which is diamagnetic like gold, does not stick to a magnet either. That is why a bar or coin that passes the magnet test still needs checking; see <a href="/guides/how-to-spot-fake-gold-bars/">how to spot fake gold bars</a> and <a href="/guides/how-to-spot-fake-gold-coins/">how to spot fake gold coins</a>.</p>
<p>Some dealers use more sensitive magnetic methods. Silver Bullion describes placing a strong neodymium magnet under a plastic cover on a kitchen scale, then setting the coin or bar on top without touching the magnet: the scale reading shows whether the item is slightly pushed away, as gold should be, or slightly pulled, as tungsten would be. This needs care and a reference piece, and it does not replace an assay.</p>

<h2>The magnet test on gold coins</h2>
<p>The US Mint and the LBMA name silver and copper as the other metals in the American Eagle and the Krugerrand. Neither is attracted by a magnet, so a genuine coin should not move towards one. A coin that clings to a magnet is not what it claims to be. The table lists the published specifications of three common 22 carat coins, which you can also use to check the size and weight of a coin that passes the magnet test.</p>
{tbl(["Coin", "Published alloy", "Weight", "Diameter", "Gold content", "Expected result for a genuine coin"], [
    ["American Eagle 1 oz (US Mint)", "91.67% gold, 3% silver, balance copper", "Not stated by the US Mint", "32.70 mm", "1.000 troy ounce", "Not attracted"],
    ["Krugerrand 1 oz (South African Mint, as listed by the Royal Mint)", "22 carat, fineness 916.7; copper gives its reddish colour (LBMA)", "33.930 g", "32.77 mm", "1 troy ounce", "Not attracted"],
    ["Sovereign (Royal Mint)", "22 carat, fineness 916.7", "7.980 g", "22.05 mm", "About 0.235 troy ounce", "Not attracted"],
], "Published specifications of three 22 carat gold coins")}
<p>The sovereign's gold content is our calculation from the Royal Mint's weight and fineness (7.980 g times 0.9167, divided by 31.1035 g). A coin that does not react to the magnet but is lighter, smaller or thicker than its published figures still needs a proper test, because a non magnetic fake can pass the magnet check. See <a href="/guides/how-to-spot-fake-gold-coins/">how to spot fake gold coins</a> for the full checks, the <a href="/gold-price/22k/">22K gold price today</a> for what the gold in a 22 carat coin is worth, and <a href="/guides/how-to-sell-gold-coins/">how to sell gold coins</a> for what buyers test before they pay.</p>

<h2>How karat affects the test</h2>
<p>Jewellery is rarely pure gold. The rest of the alloy can be silver, copper, zinc, palladium or nickel, depending on the karat and colour. The lower the karat, the more of the piece is other metal:</p>
{tbl(["Karat", "Fineness mark", "Gold content", "Other metals", "Other metals in a 10 g piece"], _alloy, "Share of non gold metal in each karat")}
<p>A firm pull on a piece stamped 18K or 14K is a warning sign. When a reader asked about a ring marked 18K that stuck to a magnet, the Illinois physicists suggested it might be gold plating on a steel ring. Every purity is listed in <a href="/guides/gold-facts-and-figures/">gold facts and figures</a>, and the <a href="/tools/karat-purity-converter/">karat and purity converter</a> translates between marks and percentages.</p>

<h2>How to do the magnet test properly</h2>
<ol>
<li><strong>Use a strong magnet.</strong> A strong magnet makes small steel parts easier to find. Trade magazine JCK reports that careful scrap buyers use a rare earth magnet to find steel clasps and cores.</li>
<li><strong>Test each part separately.</strong> Clasps, springs and pins can contain steel or iron. Move the magnet along a chain and around a ring, not only at one point.</li>
<li><strong>Watch, do not just feel.</strong> Hang a light chain and bring the magnet close. A pull shows a magnetic part; no movement shows nothing either way.</li>
<li><strong>Read the marks.</strong> A karat stamp or hallmark, checked with our <a href="/guides/gold-hallmarks-explained/">hallmarks guide</a>, tells you what the piece claims to be.</li>
<li><strong>Get a real test for anything valuable.</strong> A jeweller's acid or XRF test, or an assay for bars, is the only way to know the gold content. JCK notes XRF reads only a few microns deep, so plated items need filing first.</li>
</ol>
<p>If a piece passes and the marks look right, weigh it and use the <a href="/tools/gold-value-calculator/">gold value calculator</a> to see its metal value before you sell or insure it.</p>''',
      faqs=[("How do you tell if gold is real with a magnet?", "Hold a strong magnet, such as a neodymium magnet, against each part of the piece in turn. If the body of a ring, chain or bar is pulled firmly, it is not solid gold. If nothing happens, the piece may be gold or a non magnetic fake, so check the marks and have it tested with acid, XRF or an assay."),
            ("Does real gold stick to a magnet?", "No. Pure gold is diamagnetic and is very weakly repelled by a magnet. If a piece is strongly attracted, it is not solid gold."),
            ("If gold does not stick to a magnet, is it real?", "Not necessarily. Copper does not stick to a magnet, and tungsten, the usual filler in fake bars, is attracted too weakly to feel with a standard magnet, so a piece that does not react still needs a proper test."),
            ("Why does my gold chain stick to a magnet only at the clasp?", "The clasp or its spring may contain iron or steel. Test the chain away from the clasp; if the links do not react, the clasp alone is the magnetic part."),
            ("Is white gold magnetic?", "Gold alloys made with silver are non magnetic, as Bullion By Post notes. If a white gold piece is pulled firmly by a magnet, have it tested by a jeweller.")],
      tools=[("/tools/karat-purity-converter/", "Karat and Purity"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/22k/", "22K gold price today")],
      keyfigs=[("Gold's response", "Diamagnetic"), ("Proves real gold?", "No"), ("Proves not solid gold?", "Yes, if strongly attracted")],
      date="2026-12-11", updated="2027-01-01",
      corrections=[("2027-01-01", "The karat table gave 24K, fineness mark 999, as 100.0% gold with 0.0% other metals and 0.00 g of other metal in a 10 g piece. A 999 mark means 99.9% gold, so the row now reads 99.9% gold, 0.1% other metals and 0.01 g.")],
      sources=[("University of Illinois, Ask the Van: Is gold magnetic?", "https://van.physics.illinois.edu/qa/listing.php?id=378"),
               ("University of Illinois, Ask the Van: Diamagnetic gold?", "https://van.physics.illinois.edu/ask/listing/17267"),
               ("University of Illinois, Ask the Van: Magnetic test for gold?", "https://van.physics.illinois.edu/ask/listing/16445"),
               ("Silver Bullion: Detecting fake gold and silver with magnetism", "https://www.silverbullion.com.sg/Articles/Detail/Detecting-Fake-Gold-Silver-With-Magnetism-Can/2903"),
               ("Bullion By Post: Is gold magnetic?", "https://www.bullionbypost.co.uk/index/gold/is-gold-magnetic/"),
               ("US Mint: American Eagle 2025 One Ounce Gold Uncirculated Coin (composition, diameter, gold fine weight)", "https://www.usmint.gov/american-eagle-2025-one-ounce-gold-uncirculated-coin-25EH.html"),
               ("Royal Mint: South African 2018 Gold Krugerrand one ounce gold coin (specifications)", "https://www.royalmint.com/collect/archive/south-african-2018-gold-krugerrand-one-ounce-gold-coin-7fa39e9e/"),
               ("Royal Mint: The Sovereign 2018 gold bullion coin (specifications)", "https://www.royalmint.com/collect/archive/the-sovereign-2018-gold-bullion-coin/"),
               ("LBMA, Wonders of Gold: The Krugerrand", "https://www.lbma.org.uk/wonders-of-gold/items/the-krugerrand"),
               ("JCK, 16 September 2026: When the gold rush broke the refining pipeline", "https://www.jckonline.com/editorial-article/refining-pipeline-scrap-gold/")])
