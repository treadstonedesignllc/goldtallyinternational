_fc_steps = [
    ("Look up the official specification", "Find the weight, diameter and fineness the issuing mint publishes for that coin and year."),
    ("Weigh the coin", "Use a scale that reads to 0.01 g. A genuine 1 oz coin of 99.99% gold weighs about 31.1 g, and a 22 carat 1 oz coin about 33.9 g."),
    ("Measure the diameter", "Use digital callipers. A fake made of a lighter metal to the right weight must be thicker or wider than the real coin."),
    ("Check the design and security features", "Compare lettering, edge reeding and the mint's security marks with the mint's own images, under a magnifying glass."),
    ("Try a magnet, knowing its limits", "Gold is not magnetic. A coin that clings to a magnet is not solid gold, but a coin that does not cling can still be fake."),
    ("Have doubtful coins tested professionally", "Dealers and assay offices use density, electrical conductivity and X-ray fluorescence tests. Only a destructive assay is conclusive for a coin with a tungsten core."),
]

guide("how-to-spot-fake-gold-coins", "How to Spot Fake Gold Coins: 6 Checks With Official Specs", "Spot fake gold coins",
      "Is your gold coin real? Compare its weight and diameter with official specs for 8 bullion coins, check mint security marks, and see what a magnet can show.",
      "sell", 8, f'''
<p><strong>The quickest way to spot a fake gold coin is to weigh it and measure its diameter, then compare both with the specification the issuing mint publishes. Gold is so dense that a fake made of cheaper metal is almost always the wrong weight, the wrong size, or both.</strong> The exception is a gold plated tungsten core, which has almost the same density as gold. Only professional testing can rule that out.</p>
<p>The Royal Mint warns that higher gold prices give counterfeiters more reason to make fakes, and that some counterfeits contain real gold. In 2021 the FBI warned that buyers on auction, social media and retail sites were receiving near worthless foreign made counterfeit coins.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _fc_steps)}</ol>

<h2>Official specifications for common bullion coins</h2>
<p>These figures come from each mint's own product pages, except where noted. Where a mint does not publish a figure, the cell says so.</p>
{tbl(["Coin", "Fineness", "Gross weight", "Diameter", "Fine gold"], [
    ["American Gold Eagle 1 oz", "91.67% (22 carat)", "33.931 g (1.0909 troy oz)", "32.70 mm", "1 troy oz"],
    ["American Gold Buffalo 1 oz", "99.99% (24 carat)", "Not stated by the US Mint", "32.70 mm", "1 troy oz"],
    ["Canadian Gold Maple Leaf 1 oz", "99.99%", "31.11 g", "30 mm", "1 troy oz"],
    ["South African Krugerrand 1 oz", "91.67% (22 carat)", "33.930 g", "32.77 mm", "1 troy oz"],
    ["British Gold Sovereign", "91.67% (22 carat)", "7.98 g", "22.05 mm", "About 7.32 g by calculation"],
    ["British Gold Britannia 1 oz", "99.99%", "Not stated in grams by the Royal Mint", "32.69 mm", "1 troy oz"],
    ["Vienna Philharmonic 1 oz", "99.99%", "Not stated by the Austrian Mint", "37.00 mm", "31.10 g"],
    ["Australian Kangaroo 1 oz", "99.99%", "31.107 g minimum", "32.60 mm maximum", "1 troy oz"],
], "Official specifications of eight gold bullion coins")}
<p>The Krugerrand figures come from a Royal Mint listing of the coin; in South Africa the coin is sold by the South African Mint and authorised coin dealers, as our guide to <a href="/guides/how-to-buy-gold-in-south-africa/">buying gold in South Africa</a> explains. The US Mint gives the gross weight of the 1 oz American Eagle as 1.0909 troy ounces (33.931 g), one troy ounce of gold plus the silver and copper alloy. The Sovereign's fine gold is calculated from its weight and fineness: 7.98 g × 0.9167 is about 7.32 g. The Perth Mint also gives a maximum thickness of 2.95 mm for the 1 oz Kangaroo. A troy ounce is 31.1035 g; see <a href="/guides/troy-ounce-vs-ounce/">troy ounce vs ounce</a> and convert other units with the <a href="/tools/gold-unit-converter/">unit converter</a>.</p>

<h2>Why weight and size catch most fakes</h2>
<p>According to the LBMA, pure gold has a density of 19.32 g per cubic centimetre, and alloying lowers it: 18 carat gold is about 15.4. Most base metals used in fakes, such as brass or copper, are much lighter. A brass coin made to the right weight has to be noticeably thicker or wider than the real coin, and one made to the right size weighs too little. That is why a scale and a pair of callipers catch most counterfeits.</p>
<p>Tungsten is the problem. The Royal Society of Chemistry gives its density as 19.3 g per cubic centimetre, almost the same as gold, so a gold plated tungsten coin can match both weight and size. The LBMA notes that density testing struggles with tungsten for this reason, and that eddy current testing, which reads the metal below the surface, is the more precise check. The ICC Counterfeiting Intelligence Bureau has warned that gold plated tungsten can fool cheap, non invasive tests, including specific gravity, surface conductivity, scratch and touchstone tests, and that a conclusive result needs fire assay, optical emission spectroscopy or X-ray fluorescence on a drilled sample.</p>

<h2>What a magnet can and cannot tell you</h2>
<p>Gold is not magnetic, so a coin that sticks to a magnet is not a solid gold coin. The LBMA describes tungsten as only weakly magnetic, so a household magnet will not reliably show a tungsten core, and many other metals used in fakes, such as copper and brass, are not magnetic either. A magnet can rule a coin out. It cannot rule a coin in. Our <a href="/guides/magnet-test-for-gold/">magnet test guide</a> explains how to run the test and read the result.</p>

<h2>Mint security features</h2>
{tbl(["Coin", "Security feature", "How to check"], [
    ["Canadian Gold Maple Leaf", "Machined radial lines; laser micro engraved maple leaf showing the last two digits of the year", "Look under magnification; dealers can verify 2014 and later coins with Bullion DNA"],
    ["British Gold Britannia", "Latent image changing from a padlock to a trident; wave animation; micro text; tincture lines on the shield", "Tilt the coin in the light"],
    ["British Gold Sovereign (2026 bullion)", "Latent image of the Tudor rose and crown; micro text around the edge of the face; half tone pattern", "Tilt and magnify"],
    ["Australian Kangaroo", "Micro laser engraved letter on the reverse", "Look with a magnifying glass"],
], "Security features on gold bullion coins")}
<p>Security features help, but older coins and many designs lack them, so treat them as one check among several. Compare the coin with the mint's own images of the same year, paying attention to lettering, the edge and the fine detail of the design.</p>

<h2>Where to have a coin tested</h2>
<p>Bullion dealers and coin dealers often test coins with conductivity or X-ray fluorescence equipment, and assay offices offer formal testing. XRF reads the surface, so it confirms a plated layer but not the core, which is why the ICC bureau calls for a drilled sample in doubtful cases. The FBI advises buying from reputable, registered dealers or having coins authenticated by a certified organisation before buying, and reporting counterfeit bullion to the Anti-Counterfeiting Task Force. In the US, imitation coins must be marked COPY under the Hobby Protection Act, according to the US Mint.</p>
<p>For bars, which have their own checks, see <a href="/guides/how-to-spot-fake-gold-bars/">how to spot fake gold bars</a>. For jewellery and other gold, see <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a>. Our guide to <a href="/guides/how-to-buy-gold-coins/">buying gold coins</a> lists the main bullion coins, and <a href="/guides/how-to-avoid-gold-scams/">how to avoid gold scams</a> covers the selling methods that often come with fakes, and <a href="/guides/how-to-sell-gold-coins/">how to sell gold coins</a> explains where to sell a genuine coin and what lowers the offer. To check what a genuine coin should be worth, use the <a href="/tools/gold-value-calculator/">gold value calculator</a>.</p>''',
      faqs=[("How can I tell if a gold coin is real at home?", "Weigh it on a scale that reads to 0.01 g and measure its diameter with callipers, then compare both with the mint's published specification for that coin. Check the lettering, edge and security marks under a magnifying glass, and try a magnet. A coin that passes every home check can still have a tungsten core, so have doubtful coins tested by a dealer or assay office."),
            ("How much should a 1 oz gold coin weigh?", "It depends on the fineness. A 99.99% coin such as the Maple Leaf weighs about 31.1 g, because it is almost pure gold. A 22 carat coin such as the Krugerrand weighs 33.93 g, because it holds one troy ounce of gold plus alloy."),
            ("Does a magnet test show a fake gold coin?", "Only partly. Gold is not magnetic, so a coin that sticks is not solid gold. But tungsten is only weakly magnetic and copper and brass are not magnetic, so a coin that does not stick can still be fake."),
            ("Can a fake gold coin pass a weight test?", "Yes, if it has a tungsten core. Tungsten's density is 19.3 g per cubic centimetre against 19.32 for gold, so a plated tungsten coin can match weight and size. Eddy current testing or a destructive assay is needed."),
            ("What security features do gold coins have?", "Newer coins carry mint security marks, such as the Maple Leaf's radial lines and micro engraved leaf, the Britannia's latent image and tincture lines, and the Kangaroo's micro laser engraved letter."),
            ("Where can I get a gold coin tested?", "Bullion and coin dealers often test with conductivity or X-ray fluorescence equipment, and assay offices offer formal testing. For a suspected tungsten core, a drilled sample or fire assay is conclusive.")],
      tools=[("/tools/gold-unit-converter/", "Gold Unit Converter"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/24k/", "24K gold price")],
      keyfigs=[("Gold density", "19.32 g/cm³"), ("Tungsten density", "19.3 g/cm³"), ("Sovereign", "7.98 g, 22.05 mm")],
      howto=_fc_steps, date="2026-12-11", updated="2027-01-02", cat="howto",
      corrections=[("2027-01-02", "The specifications table said the US Mint does not state the gross weight of the 1 oz American Gold Eagle and gave about 33.93 g by calculation. The US Mint states it: 1.0909 troy ounces (33.931 g). The table and the note below it now give the published figure.")],
      sources=[("U.S. Mint: American Eagle gold proof coin specifications", "https://www.usmint.gov/learn/coins-and-medals/collectible-coins/american-eagle/gold-proof"),
               ("U.S. Mint: American Eagle 2025 one ounce gold uncirculated coin", "https://www.usmint.gov/american-eagle-2025-one-ounce-gold-uncirculated-coin-25EH.html"),
               ("U.S. Mint: American Buffalo 2025 one ounce gold proof coin", "https://www.usmint.gov/american-buffalo-2025-one-ounce-gold-proof-coin-25EL.html"),
               ("Royal Canadian Mint: 2025 1 oz Gold Maple Leaf", "https://www.mint.ca/en/shop/coins/2025/2025-gml-1-oz-9999-pure-gold-coin-bullion"),
               ("Royal Canadian Mint: Bullion DNA", "https://mint.ca/en/bullion/bullion-dna"),
               ("The Royal Mint: South African 2018 Krugerrand one ounce gold coin", "https://www.royalmint.com/collect/archive/south-african-2018-gold-krugerrand-one-ounce-gold-coin-7fa39e9e/"),
               ("The Royal Mint: Sovereign weight", "https://lifestyle.royalmint.com/sovereign/weight"),
               ("The Royal Mint: Britannia 2025 1 oz gold bullion coin", "https://www.royalmint.com/invest/bullion/bullion-coins/gold-coins/britannia-2025-1oz-gold-bullion-coin/"),
               ("The Royal Mint: Safeguarding the Sovereign, the 2026 gold bullion Sovereign", "https://www.royalmint.com/stories/sovereign/safeguarding-the-sovereign-the-history-behind-the-2026-gold-bullion-sovereign/"),
               ("Austrian Mint: 1 ounce gold Vienna Philharmonic", "https://www.muenzeoesterreich.at/eng/produkte/1-ounce-gold-vienna-philharmonic"),
               ("The Perth Mint: Australian Kangaroo 2025 1 oz gold bullion coin", "https://perthmint.com/shop/bullion/bullion-coins/australian-kangaroo-2025-1oz-gold-bullion-coin"),
               ("LBMA: Density of gold", "https://www.lbma.org.uk/wonders-of-gold/items/density-of-gold"),
               ("LBMA: Detection of fake 20 Mark Kaiser Wilhelm coins", "https://www.lbma.org.uk/wonders-of-gold/items/detection-offake-20-mark-kaiser-wilhelmcoins"),
               ("Royal Society of Chemistry: Tungsten", "https://periodic-table.rsc.org/element/74/tungsten"),
               ("Fastmarkets: ICC Counterfeiting Intelligence Bureau warning on tungsten posing as gold (2011)", "https://fastmarkets.com/insights/beware-tungsten-posing-as-gold-warns-anti-counterfeiting-bureau"),
               ("FBI and IC3: Public service announcement on counterfeit coins, 9 September 2021", "https://www.ic3.gov/PSA/2021/PSA210909"),
               ("U.S. Mint: Counterfeit and imitation coins", "https://www.usmint.gov/?p=1065")])
