_PUR = {22: 0.9167, 18: 0.75, 14: 0.585, 10: 0.417, 9: 0.375}
_MARK = {22: "916", 18: "750", 14: "585", 10: "417", 9: "375"}
_rows = [[f"{k}K", _MARK[k], f"{_PUR[k] * 100:.1f}%", f"{100 - _PUR[k] * 100:.1f}%", money(g(k)), money(g(k))] for k in (22, 18, 14, 10, 9)]

guide("white-gold-vs-yellow-gold", "White Gold vs Yellow Gold Value: Is White Gold Worth Less?", "White gold vs yellow gold",
      "Does white gold have the same value as yellow gold? Yes at the same karat: 14K or 18K has the same gold per gram. Why shop prices differ and what buyers pay.",
      "karat", 7, EX + f'''
<p><strong>At the same karat, white gold and yellow gold contain exactly the same amount of gold: 18K white and 18K yellow are both 75% gold, and 14K of either colour is 58.5% gold. So they have the same metal value per gram, and a gold buyer pays on that metal value whatever the colour.</strong> The difference is the other part of the alloy. White gold uses white metals such as palladium or nickel, and is usually plated with rhodium to look bright white. Yellow gold needs no plating, so it is simpler to look after.</p>
<p>Choosing between them is a question of look, wear and skin sensitivity, not of how much gold you get. The table below shows why the colour does not change the value.</p>

<h2>Gold content and value by karat</h2>
<p>Fineness marks are the same for both colours. The Birmingham Assay Office lists the common UK gold standards as 375 (9ct), 585 (14ct), 750 (18ct), 916 (22ct), 990 and 999, and none of these depends on colour. Values are at our <strong>example</strong> price.</p>
{tbl(["Karat", "Fineness mark", "Gold content", "Other metals", "Example value per gram, white", "Example value per gram, yellow"], _rows, "Gold content and example value of white and yellow gold by karat")}
<p>Pure 24K gold is always yellow, so white gold cannot be 999. You will normally see white gold sold as 9K, 14K or 18K. Every purity is listed in <a href="/guides/gold-facts-and-figures/">gold facts and figures</a>, and the <a href="/guides/gold-karats-explained/">gold karat chart</a> explains where each karat is sold. For today's figure, see the <a href="/gold-price/18k/">18K gold price</a> or <a href="/gold-price/14k/">14K gold price</a> pages.</p>

<h2>What carat is white gold?</h2>
<p>White gold is sold in the same karats as yellow gold below 24K, most often 9K, 14K and 18K, and the karat stamp is the only thing that tells you how much gold it holds. 9K white gold is 37.5% gold, 14K is 58.5% and 18K is 75%. The rules on how the karat is marked depend on where the piece is sold:</p>
{tbl(["Where sold", "Rule", "What it means for white gold"], [
    ["United Kingdom", "Hallmarking: the Birmingham Assay Office lists the gold standards 375, 585, 750, 916, 990 and 999", "A white gold piece carries the same fineness mark as yellow gold of that karat, such as 750 for 18ct"],
    ["United States", "FTC Jewelry Guides, 16 CFR 23.3(b)(2), revised 16 August 2018", "The word gold must be preceded by a correct karat, such as 14K white gold. Since 2018 solid gold alloy below 10K may also be called gold if the karat is shown"],
    ["United States", "16 CFR 23.3 tolerance, 2018 text", "A part with no solder may be at most 3 parts per thousand below the stated karat; with solder, 7 parts per thousand"],
    ["United States", "16 CFR 23.7, added in 2018", "A rhodium surface layer on a product marked or described as precious metal must be disclosed"],
    ["India", "BIS hallmarking FAQ, IS 1417:2016", "Grades listed: 14K (585), 18K (750), 20K (833), 22K (916), 23K (958) and 24KS (995); 9K (375) was added in July 2025, as our <a href='/guides/check-bis-hallmark-huid/'>BIS hallmark guide</a> explains"],
], "How white gold karat is marked in the UK, the US and India")}
<p>So "white gold carat" has no single answer: an 18K white ring and a 9K white ring look alike but the 18K ring holds twice as much gold per gram. Read the stamp, then use the <a href="/tools/karat-purity-converter/">karat and purity converter</a> to turn it into a percentage.</p>

<h2>What is white gold made of?</h2>
<p>White gold is gold alloyed with a white metal. The Museum of Fine Arts, Boston, in its CAMEO materials database, describes it as a gold alloy that is whiter and tougher than pure gold, used as a substitute for platinum in jewellery, and gives these example compositions:</p>
{tbl(["Example alloy", "Gold", "Other metals", "Character"], [
    ["18K palladium white gold", "75%", "25% palladium", "Soft white"],
    ["18K nickel white gold", "75%", "16.3% nickel, 3.7% copper, 5% zinc", "Hard white"],
    ["10K nickel white gold", "41% as given by CAMEO (10K is 41.7% gold by standard)", "59% nickel (as given by CAMEO)", "Hard white"],
], "Example white gold alloy compositions from the CAMEO database")}
<p>CAMEO describes the palladium alloy as soft and the nickel alloy as hard. Many white alloys still have a faint warm tint, which is where rhodium comes in.</p>

<h2>What is yellow gold made of?</h2>
<p>Yellow gold is gold alloyed with silver and copper, and sometimes a little zinc. Pure 24K gold is also yellow, so "yellow gold" can mean either pure gold or a yellow alloy; the karat stamp tells you which. CAMEO gives these example yellow alloys, with the density of each where it lists one (the pure gold figure is the LBMA's):</p>
{tbl(["Example alloy", "Gold", "Silver", "Copper", "Density (g/cm³)"], [
    ["24K", "100%", "None", "None", "19.32 (LBMA figure)"],
    ["22K yellow gold", "91.7%", "5.5%", "2.8%", "17.9"],
    ["18K yellow gold", "75%", "12.5%", "12.5%", "15.45"],
    ["18K pale yellow gold", "75%", "16.0%", "9.0%", "15.6"],
    ["14K yellow gold", "58.5%", "30.0%", "11.5%", "Not listed"],
], "Example yellow gold alloy compositions from the CAMEO database")}
<p>The London Bullion Market Association gives the density of pure gold as 19.32 at room temperature, and 15.4 for 18 carat gold made with equal parts of silver and copper. A lower karat is lighter for its size, as the table shows, because the metals mixed in are less dense than gold: the LBMA notes that gold is almost twice as dense as silver. Gold is priced by weight, though, so two pieces of the same karat and the same weight hold the same gold whatever their colour or size.</p>

<h2>Why white gold is rhodium plated</h2>
<p>The Sheffield Assay Office notes that white gold usually looks yellowish, so it is often plated with rhodium to give it a pure white colour. Under the UK hallmarking rules it sets out, gold articles may only be plated with gold, platinum or rhodium, and plating applied after hallmarking must not be more than 2 micrometres thick. A plating that thin wears where the piece rubs, such as the underside of a ring band, and the warmer alloy colour starts to show through. A jeweller can replate it. No official body sets a fixed interval; how often depends on how the piece is worn.</p>
<p>In the United States, the FTC added a rule in 2018 (16 CFR 23.7) that it is unfair or deceptive to fail to disclose a rhodium surface layer on a product marked or described as precious metal. The FTC notice names rhodium plated items sold as white gold as the reason. If a receipt or label does not say whether a white gold piece is plated, ask before you buy.</p>
<p>Yellow gold has no plating to wear away.</p>

<h2>Nickel and skin reactions</h2>
<p>Nickel is a common cause of skin allergy, which is why the European Union limits how much nickel jewellery may release. Under REACH Annex XVII entry 27, as set out by the European Chemicals Agency:</p>
{tbl(["Item", "Nickel release limit"], [
    ["Post assemblies inserted into pierced ears and other piercings", "Less than 0.2 micrograms per square centimetre per week"],
    ["Other jewellery in direct and prolonged contact with skin", "No more than 0.5 micrograms per square centimetre per week"],
    ["Items with a nickel free coating, such as rhodium", "The coating must keep release within the limit for at least two years of normal use"],
], "EU nickel release limits for jewellery under REACH")}
<p>The ECHA document also summarises a study in which 17% of one hundred nickel allergic people reacted to a white gold alloy releasing 0.4 micrograms per square centimetre per week. If you know you react to nickel, ask the seller whether the white gold is a palladium or nickel alloy and keep the answer with your receipt. A green mark on the skin is a different thing from an allergy: it comes from copper in the alloy or under plating, as explained in <a href="/guides/why-does-gold-turn-skin-green/">why gold can turn your skin green</a>.</p>

<h2>Which is better for everyday wear?</h2>
{tbl(["Point", "White gold", "Yellow gold"], [
    ["Gold content at the same karat", "Same", "Same"],
    ["Metal value per gram", "Same", "Same"],
    ["Plating", "Usually rhodium plated", "None needed"],
    ["Upkeep", "Replating when the white wears through", "Polishing only"],
    ["Highest common karat", "18K", "22K and 24K"],
], "White gold and yellow gold compared")}
<p>Harder wearing jewellery comes from a lower karat or a harder alloy, not from the colour. Our guide to <a href="/guides/18k-vs-14k-gold/">18K vs 14K gold</a> covers that trade off. To look after either colour, see <a href="/guides/how-to-clean-gold-jewellery/">how to clean gold jewellery</a>.</p>

<h2>Why can white gold cost more in a shop?</h2>
<p>The gold in it costs the same, but the finished piece can cost more. StoneX Bullion notes that palladium costs more than nickel, so pieces made with a palladium alloy can carry a higher price, and that white gold takes a slightly more involved production process, which is why some shops price white gold items above similar yellow gold items. Rhodium plating is an extra step at the start and a cost each time the piece is replated. None of this adds to what a gold buyer pays later. When you compare quotes, ask for the weight, the karat and the making charge to be shown separately, as explained in <a href="/guides/gold-making-charges-explained/">gold making charges explained</a>.</p>

<h2>Does white gold sell for less than yellow gold?</h2>
<p>A gold buyer pays on the gold content, so at the same weight and karat the metal value is the same. APMEX, a US bullion dealer, states in its guide to selling white gold that in most <a href="/guides/scrap-gold-explained/">scrap gold</a> transactions white and yellow gold of the same karat are treated alike, while offers still vary by buyer, alloy and payout method. The rhodium layer adds nothing to scrap value. Karat matters more than colour: an 18K white piece holds more gold than a 14K yellow piece of the same weight, so it is worth more as metal. Check the karat stamp, weigh the piece and run it through the <a href="/tools/gold-value-calculator/">gold value calculator</a>. If the stamp is unclear, our <a href="/guides/gold-hallmarks-explained/">hallmarks guide</a> lists marks by country.</p>''',
      faqs=[("What carat is white gold?", "White gold is real gold, usually sold as 9K (37.5% gold), 14K (58.5%) or 18K (75%). It is never 24K, because pure gold is yellow. The karat stamp, such as 585 or 750, shows how much gold the piece holds."),
            ("Does white gold have the same value as yellow gold?", "Yes, at the same karat. Both contain the same amount of gold, so the metal value per gram is the same and a gold buyer pays the same for it. A new white gold piece can cost more in a shop because of a palladium alloy and rhodium plating, but that does not raise its resale value."),
            ("Is 14K white gold the same price per gram as 14K yellow gold?", "The gold in it is worth the same: both are 58.5% gold, so the metal value per gram follows the 14K gold price whatever the colour. A shop price for a finished piece also includes making charges and, for white gold, rhodium plating."),
            ("Is yellow gold the same as pure gold?", "Not always. Pure 24K gold is yellow, but most yellow gold jewellery is an alloy of gold with silver and copper, such as 18K (75% gold) or 14K (58.5% gold). The karat stamp shows how much of the piece is gold."),
            ("Why is my white gold ring turning yellow?", "Most white gold is plated with rhodium to make it bright white. As the plating wears, the slightly yellow colour of the alloy underneath shows. A jeweller can replate it.")],
      tools=[("/tools/karat-purity-converter/", "Karat and Purity"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/18k/", "18K gold price")],
      keyfigs=[("18K gold content", "75%"), ("Max plating after hallmark (UK)", "2 micrometres"), ("EU nickel limit", "0.5 µg/cm²/week")],
      date="2026-12-11", updated="2027-01-01",
      sources=[("APMEX: How to sell white gold", "https://learn.apmex.com/selling-guide/how-to-sell-white-gold/"),
               ("StoneX Bullion: What is white gold?", "https://stonexbullion.com/en/blog/what-is-white-gold/"),
               ("Sheffield Assay Office: Is your plating breaking the rules?", "https://www.assayoffice.co.uk/news/is-your-plating-breaking-the-rules"),
               ("Birmingham Assay Office: Gold assay and hallmarking", "https://www.theassayoffice.co.uk/our-services/hallmarking/gold-assay-and-hallmarking/"),
               ("European Chemicals Agency: Nickel restriction, articles in prolonged contact with the skin", "https://echa.europa.eu/documents/10162/13641/nickel_restriction_prolonged_contact_skin_en.pdf/b6f35357-da40-4a04-8085-fe42f6f543ab"),
               ("Danish Environmental Protection Agency: Fact sheet, nickel", "https://eng.mst.dk/chemicals/chemicals-in-products/chemical-legislation/fact-sheets-on-legislation/fact-sheet-nickel"),
               ("Museum of Fine Arts, Boston, CAMEO: White gold", "https://cameo.mfa.org/wiki/White_gold"),
               ("Museum of Fine Arts, Boston, CAMEO: Yellow gold (alloy compositions and densities)", "https://cameo.mfa.org/wiki/Yellow_gold"),
               ("US Federal Register, 16 August 2018: FTC Guides for the Jewelry, Precious Metals, and Pewter Industries (16 CFR 23.3, 23.7)", "https://www.govinfo.gov/content/pkg/FR-2018-08-16/html/2018-17454.htm"),
               ("Bureau of Indian Standards: Hallmarking FAQ (IS 1417 grades)", "https://www.bis.gov.in/hallmarking-overview/hallmarking-faqs/hallmarking-faq/?lang=en"),
               ("London Bullion Market Association: Density of gold", "https://www.lbma.org.uk/wonders-of-gold/items/density-of-gold")])
