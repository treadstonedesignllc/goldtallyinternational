_cl_steps = [
    ("Leave it as it is", "Do not polish, rub or dip a gold coin or bar. Cleaning can scratch the surface and lower what collectors and some dealers will pay."),
    ("Handle by the edges", "Hold coins by the rim between thumb and forefinger, over a soft towel, so a drop does not mark them."),
    ("Use cotton gloves", "Skin oils and moisture leave marks. The US Mint and the Royal Canadian Mint both advise soft cotton gloves."),
    ("Keep the original packaging", "Leave coins in their capsules or tubes and small bars in their sealed assay cards."),
    ("Store cool and dry in safe holders", "Use acid free and PVC free holders, and avoid sharp changes of temperature and moisture."),
    ("Ask a specialist before doing anything else", "If a coin has dirt, residue or a stain you are worried about, ask a professional conservator or a grading service first."),
]

guide("how-to-clean-gold-coins-and-bars", "Should you clean gold coins and bars? How to care for them", "Cleaning gold coins",
      "Should you clean gold coins or bars? Why cleaning can cut their value, what grading services say, how to handle and store them, and what spots on coins mean.",
      "mark", 7, f'''
<p><strong>In most cases you should not clean gold coins or bars.</strong> Cleaning does not add any gold, but it can leave fine scratches and change the surface, and grading services mark improperly cleaned coins with a lower "details" grade that sells for less. The safer approach is to handle gold by the edges with cotton gloves, keep it in its original capsule or assay card, and store it somewhere cool and dry.</p>

<h2>Step by step: caring for gold coins and bars</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _cl_steps)}</ol>

<h2>Why cleaning can lower the value</h2>
<p>A gold bullion coin is worth at least its gold content. Any extra value comes from its condition and, for older coins, its rarity. Cleaning attacks the condition.</p>
<ul>
<li><strong>NGC</strong>, the Numismatic Guaranty Company, says unskilled and improper cleaning is among the most common reasons a coin receives a "details" grade instead of a numeric grade. Light cleaning may still allow a numeric grade; harsher cleaning does not.</li>
<li><strong>PCGS</strong> marks problem coins as "Genuine" with a details grade, and one of its problem codes is harsh cleaning or polishing. It says such coins usually sell substantially below price guide values for the same grade.</li>
<li><strong>The US Mint</strong> warns that polishing or cleaning coins can lower their value.</li>
<li><strong>The Royal Canadian Mint</strong> says not to clean coins unless you are a specialist, because even a soft cloth can damage the finish and sharply reduce value.</li>
</ul>
<p>For a common bullion coin sold close to its gold value, the loss may be small, but a buyer can still pay less for a coin that looks damaged. For proof and collectable coins, where much of the price is condition, the loss can be large. Our guide on <a href="/guides/how-to-sell-gold-coins/">selling gold coins</a> explains how dealers price them.</p>

<h2>Bars and assay cards</h2>
<p>Small bars are usually sold sealed in an assay card that states the refiner, weight, fineness and serial number. Opening the card to clean the bar does not change its purity, but dealer Money Metals notes that a bar removed from its card is no longer "in assay", that buyers may want it tested, and that some dealers offer slightly less as a result. A sealed bar does not need cleaning. Our guide on <a href="/guides/how-to-read-a-gold-assay-card/">reading an assay card</a> explains what the seal protects.</p>

<h2>What causes spots on gold coins?</h2>
{tbl(["Coin", "Fineness", "Other metals", "Mint"], [
    ["American Gold Eagle", "91.67% (22K)", "Silver and copper", "US Mint"],
    ["Krugerrand", "91.67% (22K)", "Copper", "South African Mint"],
    ["Sovereign", "91.67% (22K)", "Copper", "Royal Mint"],
    ["Britannia (from 2013)", "99.99% (24K)", "Almost none", "Royal Mint"],
    ["Maple Leaf", "99.99% (24K)", "Almost none", "Royal Canadian Mint"],
    ["US gold coins before 1934", "90%", "Copper and silver", "US Mint"],
], "Fineness and alloy of common gold coins")}
<p>NGC explains that red or copper spots on gold coins are caused by concentrations of copper within the gold alloy, and are seen mainly on older US gold coins, which were 90% gold. NGC says it rarely lowers a grade for them. White "milk spots" are a silver coin problem: the <a href="https://www.royalmint.com/collect/get-into-coin-collecting/milk-spotting/" rel="noopener" target="_blank">Royal Mint</a> links them to the annealing process and says milk spotting typically does not devalue a bullion coin, which is bought mainly for its metal, although some grading companies weigh eye appeal. The <a href="https://www.mint.ca/en/blog/2018-03-solving-silver-bullion-white-spots" rel="noopener" target="_blank">Royal Canadian Mint</a> says white spots do not change the purity or composition of bullion coins. For more on coin types, see <a href="/guides/how-to-buy-gold-coins/">how to buy gold coins</a>, and for fineness numbers, <a href="/guides/gold-facts-and-figures/">gold facts and figures</a>.</p>

<h2>How to handle and store gold</h2>
{tbl(["Do", "Avoid", "Why"], [
    ["Hold coins by the edges, over a soft towel", "Touching the faces", "Skin oils and drops cause marks (US Mint)"],
    ["Wear soft cotton gloves", "Latex or plastic gloves", "Powders and lubricants can damage coins (Royal Canadian Mint)"],
    ["Use acid free, PVC free holders", "Soft PVC flips", "PVC can leave a sticky green residue (US Mint)"],
    ["Keep cool and dry", "Sharp changes in temperature and moisture", "They cause discoloration that lowers value (US Mint)"],
    ["Keep certificates and packaging", "Throwing away capsules and cards", "They support identity and resale"],
], "Handling and storage of gold coins and bars")}
<p>The US Mint and the Royal Canadian Mint also advise not talking directly over coins, because tiny drops of saliva can leave spots. Sources: <a href="https://usmint.gov/learn/collecting-basics/caring-for-your-coin-collection" rel="noopener" target="_blank">US Mint, caring for your coin collection</a>, <a href="https://www.mint.ca/en/get-started/coin-care" rel="noopener" target="_blank">Royal Canadian Mint, coin care</a> and <a href="https://ngccoin.com/coin-grading/details-grading" rel="noopener" target="_blank">NGC details grading</a>. For safes, lockers and vaults, read <a href="/guides/how-to-store-gold-safely/">how to store gold safely</a>.</p>

<h2>If a coin really is dirty</h2>
<p>The US Mint says that if you do decide to clean a coin, use only mild soap and water and pat it dry. Anything abrasive, such as metal polish or toothpaste, will scratch the surface. For a valuable or old coin, ask a professional conservator or a grading service before doing anything, since some cleaning cannot be undone.</p>

<h2>Gold jewellery is different</h2>
<p>Jewellery is worn and expected to be cleaned, and its value rests mainly on gold weight and making charges, not on a collector's grade. Gentle cleaning of a ring or chain is normal, and <a href="/guides/how-to-clean-gold-jewellery/">how to clean gold jewellery</a> gives the safe method. Check that the piece is real gold first with <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a>, and use the <a href="/tools/gold-value-calculator/">gold value calculator</a> to see what the gold in a coin or bar is worth today.</p>''',
      faqs=[("Does cleaning a gold coin reduce its value?", "It can. NGC says improper cleaning is one of the most common reasons coins get a lower details grade, and PCGS says such coins usually sell well below price guide values."),
            ("How should I handle gold coins?", "Hold them by the edges over a soft towel, wear soft cotton gloves, and keep them in their capsules or in acid free, PVC free holders."),
            ("What are red spots on gold coins?", "According to NGC, red or copper spots come from concentrations of copper in the gold alloy. They are seen mainly on older 90% gold coins, and NGC rarely lowers a grade for them."),
            ("Should I take a gold bar out of its assay card to clean it?", "No. The gold does not change, but a bar out of its card is no longer sealed, buyers may want it tested, and some dealers offer slightly less."),
            ("Can I clean a gold coin with soap and water?", "The US Mint says that if you do clean a coin, use only mild soap and water and pat it dry. Ask a specialist first for valuable or old coins.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity"), ("/gold-price/24k/", "24K gold price today")],
      keyfigs=[("Gold Eagle and Krugerrand", "22K (91.67%)"), ("Maple Leaf and Britannia", "99.99%"), ("Old US gold coins", "90% gold")],
      howto=_cl_steps, date="2026-12-09", updated="2027-01-02", cat="howto",
      sources=[('United States Mint: caring for your coin collection', 'https://usmint.gov/learn/collecting-basics/caring-for-your-coin-collection'),
               ('Royal Canadian Mint: coin care', 'https://www.mint.ca/en/get-started/coin-care'),
               ('NGC: details grading', 'https://ngccoin.com/coin-grading/details-grading'),
               ('The Royal Mint: milk spotting', 'https://www.royalmint.com/collect/get-into-coin-collecting/milk-spotting/'),
               ('Royal Canadian Mint: solving the silver bullion white spot problem (1 March 2018)', 'https://www.mint.ca/en/blog/2018-03-solving-silver-bullion-white-spots')])
