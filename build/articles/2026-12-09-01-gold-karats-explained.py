_kc = [
    (24, "999 or 999.9", 1.0, "Bars and coins worldwide; some plain jewellery in China, Hong Kong and India"),
    (23, "958", 23 / 24, "Thai jewellery and bars (96.5%); a BIS grade in India"),
    (22, "916", 0.9167, "South Asian, Gulf and UK jewellery; sovereigns, Krugerrands, Eagles"),
    (21, "875", 0.875, "Saudi Arabia, the Gulf and Egypt"),
    (20, "833", 20 / 24, "A BIS grade in India; less common elsewhere"),
    (18, "750", 0.75, "Gem set and designer jewellery worldwide"),
    (14, "585", 0.585, "United States and Europe; a Dubai rate since November 2025"),
    (10, "417", 0.417, "United States, the lowest karat sold there as gold"),
    (9, "375", 0.375, "United Kingdom, Ireland and Australia; a BIS grade in India since July 2025"),
]
_kc_rows = [[f"{k}K", m, f"{p * 100:.2f}%".replace(".00%", "%"), f"{p * 100:.1f}%", money(SPOT / OZT * p), w] for k, m, p, w in _kc]

guide("gold-karats-explained", "Gold Karat (Carat) Chart: 24K to 9K Purity and Hallmarks", "Gold karat chart",
      "Gold karat chart: 24K is pure gold and the highest karat, so there is no 28K or 30K gold. Purity and hallmark of 24K to 9K (999 to 375) and value per gram.",
      "karat", 9, EX + f'''
<p><strong>A karat is one part in 24, so the karat number tells you how much of a piece is pure gold: 24K is pure gold, 22K is 91.67% gold, 18K is 75% and 9K is 37.5%.</strong> Hallmarks give the same figure in parts per thousand, which is why 22K is stamped 916, 21K is stamped 875, 18K is stamped 750, 14K is stamped 585 and 9K is stamped 375. The value of gold jewellery follows its purity, so a gram of 18K holds three quarters of the gold in a gram of 24K.</p>
<p>No gold goes above 24 karat, because 24 parts in 24 is already pure gold. A piece described as 27K, 28K, 30K or 34K gold is not a recognised gold standard, so treat that label with caution and test the piece as our guide to <a href="/guides/how-to-tell-if-gold-is-real/">telling if gold is real</a> explains. Carat with a C is the same purity measure in British and Indian English; it is also a separate unit of gemstone weight, 200 milligrams, so a 1 carat diamond set in 18 carat gold weighs 0.2 g, while the 18 carat describes the purity of the gold.</p>

<h2>The gold karat chart</h2>
<p>The table lists every karat in common use, its fineness mark, its share of pure gold, its value per gram as a share of 24K, and where it is mostly sold. The last price column applies our <strong>example</strong> spot price to show the method.</p>
{tbl(["Karat", "Fineness mark", "Pure gold", "Value vs 24K", "Gold value per gram (example)", "Where it is mostly sold"], _kc_rows, "Gold karat chart, 24K to 9K")}
<p>For today's figures in your currency, open the price page for each karat: <a href="/gold-price/24k/">24K</a>, <a href="/gold-price/22k/">22K</a>, <a href="/gold-price/21k/">21K</a>, <a href="/gold-price/18k/">18K</a>, <a href="/gold-price/14k/">14K</a>, <a href="/gold-price/10k/">10K</a> and <a href="/gold-price/9k/">9K</a>. The <a href="/tools/karat-purity-converter/">karat and purity converter</a> works out any other figure.</p>

{diagram("gold-karat-chart", "Gold karat chart: bars of 24 squares showing how many parts in 24 are pure gold for 24K, 23K, 22K, 21K, 20K, 18K, 14K, 10K and 9K, with fineness marks 999, 958, 916, 875, 833, 750, 585, 417 and 375", "Gold karat chart: each bar is 24 parts and the gold squares are pure gold. 22K is 916 (91.6%), 18K is 750 (75%), 9K is 375 (37.5%).")}
<h2>How karat and fineness relate</h2>
<p>Fineness is karat divided by 24, times 1,000. 18 ÷ 24 × 1,000 = 750, so an 18K ring carries a 750 mark. The 22K mark is rounded: 22 ÷ 24 is 0.91666, which the UK Hallmarking Act 1973 writes as 916.6 and stamps as 916. A 24K item is not always 1,000: bullion is usually 999.9 or 999, and the London Bullion Market Association accepts large Good Delivery bars from 995. Our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page has every standard purity and unit in one place.</p>

<h2>Who sets the legal standards</h2>
<ul>
<li><strong>United Kingdom.</strong> Schedule 2 of the Hallmarking Act 1973 sets six standards of fineness for gold: 375, 585, 750, 916, 990 and 999. Items of 1 gram or more described as gold must carry a hallmark from one of the four UK assay offices in Birmingham, Edinburgh, London and Sheffield.</li>
<li><strong>India.</strong> The Bureau of Indian Standards hallmarks gold jewellery to IS 1417 in 14, 18, 20, 22, 23 and 24 carat, and added 9 carat (375) from July 2025, as reported by Business Standard and Indian Jeweller. Our guide to <a href="/guides/check-bis-hallmark-huid/">checking a BIS hallmark and HUID</a> explains the marks.</li>
<li><strong>United States.</strong> The Federal Trade Commission's Jewelry Guides (16 CFR Part 23) say the word "gold" alone should only describe 24 karat gold, and an alloy should carry its karat before the word, as in "14 Karat Gold". Gold plate and gold filled marks must use an alloy of at least 10 karat.</li>
<li><strong>Hong Kong.</strong> The Trade Descriptions (Marking) (Gold and Gold Alloy) Order, Chapter 362A, lets gold be marked in carats, in parts per thousand, or as 足金 (Chuk Kam), which means at least 999 parts per thousand. Our guide to <a href="/guides/how-to-buy-gold-in-hong-kong/">buying gold in Hong Kong</a> lists the minimum fineness behind each mark.</li>
<li><strong>Thailand.</strong> The standard fineness is 965, or 96.5%, which BullionStar notes is commonly called 23 karat. The Gold Traders Association publishes prices for 965 and 9999 gold.</li>
</ul>

<h2>Colour and strength by karat</h2>
<p>Pure gold is deep yellow and soft. The metals added to make a lower karat, usually silver, copper and zinc, make the alloy harder and change its colour. Copper warms it towards red, which is how rose gold is made (it is also the copper in lower karats that can leave a <a href="/guides/why-does-gold-turn-skin-green/">green mark on the skin</a>), and nickel or palladium with rhodium plating gives white gold. As a rule of thumb:</p>
<ul>
<li><strong>24K and 23K</strong> are the richest yellow and scratch and bend easily, so they suit bars, coins and plain heavy pieces.</li>
<li><strong>22K and 21K</strong> keep a strong yellow and are hard enough for bangles and chains worn daily, which is why they dominate in South Asia and the Gulf.</li>
<li><strong>18K</strong> holds stones securely and comes in yellow, white and rose. It is the usual choice for diamond rings.</li>
<li><strong>14K, 10K and 9K</strong> are paler and the most hard wearing, and cost far less per gram because they hold less gold: 58.5% in 14K, 41.7% in 10K and 37.5% in 9K. Our guide to <a href="/guides/10k-gold-worth/">what 10k gold is worth</a> works through the value of a 10K ring or chain.</li>
</ul>
<p>Our comparisons of <a href="/guides/22k-vs-24k-gold/">22K vs 24K</a> and <a href="/guides/18k-vs-14k-gold/">18K vs 14K</a> go into price, durability and resale for each pair.</p>

<h2>How much is each karat worth?</h2>
<p>The gold in a piece is worth its weight times its purity times the price of pure gold. A 10 g bracelet in 22K holds 9.167 g of pure gold; the same bracelet in 14K holds 5.85 g. That is why the "Value vs 24K" column above is all you need to compare karats: at any price, a gram of 21K is worth 87.5% of a gram of 24K. A shop board can round away from the exact fraction: on 22 December 2026 the Joyalukkas board in Riyadh showed SAR 393 a gram for 21K against SAR 451 for 24K, 87.1%, as our <a href="/guides/gold-rate-in-riyadh-today/">gold rate in Riyadh</a> page records.</p>
{tbl(["10 g item in", "Pure gold inside", "Gold value (example)"], [[f"{k}K", f"{10 * p:.3f} g", money(10 * SPOT / OZT * p)] for k, _m, p, _w in _kc if k in (24, 22, 21, 18, 14, 9)], "Pure gold in a 10 gram item by karat")}
<p>What you pay in a shop is higher than this, because jewellery adds a making charge and often tax, and what a buyer pays you is lower, because they deduct refining and margin. See <a href="/guides/how-jewellery-prices-are-calculated/">how jewellery prices are calculated</a> and <a href="/guides/how-to-sell-gold-safely/">how to sell gold safely</a>. To value a piece you own, use the <a href="/tools/gold-value-calculator/">gold value calculator</a>.</p>

<h2>Guides to each karat</h2>
<ul>
<li><a href="/guides/what-is-916-gold/">What is 916 gold?</a> The 22K mark in India, the Gulf and the UK.</li>
<li><a href="/guides/21k-gold-explained/">21K gold explained</a>: the Saudi and Egyptian standard.</li>
<li><a href="/guides/how-much-is-a-14k-gold-chain-worth/">How much is a 14K gold chain worth?</a></li>
<li><a href="/guides/gold-hallmarks-explained/">Gold hallmarks: what 375, 585, 750, 916 and 999 mean</a></li>
<li><a href="/guides/gold-plated-vs-gold-filled-vs-vermeil/">Gold plated vs gold filled vs vermeil</a>, for marks such as GP and GF that do not mean solid gold.</li>
</ul>''',
      faqs=[("What does the karat number on gold mean?", "It is the number of parts of pure gold out of 24. 18K is 18 parts gold and 6 parts other metals, so it is 75% gold."),
            ("Which karat is the purest gold?", "24K, which is pure gold. Bullion is usually 999.9 or 999 fine. Anything marked 22K or lower has other metals mixed in."),
            ("Is 23K gold real gold?", "Yes. 23K is about 95.8% gold. In Thailand the standard is 96.5%, which is commonly called 23 karat, and India's BIS allows a 23 carat grade."),
            ("What is the lowest karat that counts as gold?", "It depends on the country. The UK hallmarks gold from 9K (375), and India added 9K to BIS hallmarking in July 2025. In the United States, 10K is the lowest karat commonly sold as gold, and the FTC requires gold plate and gold filled marks to use at least 10 karat alloy."),
            ("Is 18K gold worth more than 14K?", "Per gram, yes. 18K holds 75% gold and 14K holds 58.5%, so a gram of 18K contains about 28% more gold."),
            ("Is there 28, 30 or 999 karat gold?", "No. Karats only go up to 24, which is pure gold, so 28K, 30K or 34K gold does not exist. Numbers such as 999, 916 and 750 are fineness in parts per thousand, not karats, so 999 gold is 24K and 916 gold is 22K."),
            ("Is carat the same as karat?", "For gold, yes: 22 carat and 22 karat both mean 22 parts gold in 24. Carat is the British and Indian spelling. For gemstones, a carat is a weight of 200 milligrams, which has nothing to do with gold purity.")],
      tools=[("/tools/karat-purity-converter/", "Karat and Purity Converter"), ("/gold-price/22k/", "22K gold price"), ("/gold-price/18k/", "18K gold price"), ("/tools/gold-value-calculator/", "Gold Value Calculator")],
      keyfigs=[("1 karat", "1/24 of the total"), ("22K", "91.67%, mark 916"), ("18K", "75%, mark 750")],
      sources=[("MeltValue: Gold rate in Riyadh (as of 22 December 2026, 8 pm Riyadh time; Joyalukkas Saudi Arabia board)", "https://meltvalue.com/sa/gold-rate/riyadh.md"),
               ("Hong Kong Trade Descriptions (Marking) (Gold and Gold Alloy) Order, Cap. 362A (WIPO Lex)", "https://www.wipo.int/wipolex/en/text/187038"), ('UK Hallmarking Act 1973, Schedule 2: standards of fineness', 'https://www.legislation.gov.uk/ukpga/1973/43/schedules'), ('Office for Product Safety and Standards: Hallmarking practical guidance (weight exemptions and the four assay offices)', 'https://www.gov.uk/government/publications/hallmarking-guidance-notes/hallmarking-is-the-law-guidance-summary'), ('Bureau of Indian Standards: hallmarking FAQ (IS 1417 grades)', 'https://www.bis.gov.in/hallmarking-overview/hallmarking-faqs/hallmarking-faq'), ('US Federal Trade Commission: Guides for the Jewelry, Precious Metals, and Pewter Industries, 16 CFR 23.3 (Cornell LII)', 'https://www.law.cornell.edu/cfr/text/16/23.3'), ('Business Standard, 21 July 2025: 9 carat gold gets BIS hallmarking approval', 'https://www.business-standard.com/india-news/9-carat-gold-gets-bis-hallmarking-approval-affordable-jewellery-125072100728_1.html'), ('Indian Jeweller, 24 July 2025: India extends mandatory hallmarking to include 9 carat gold', 'https://www.indianjeweller.in/Indian-Jewellery-News/15573/india-extends-mandatory-hallmarking-to-include-9-carat-gold'), ('BullionStar: Thailand gold market', 'https://www.bullionstar.com/gold-university/thailand-gold-market'), ('NIST Handbook 44 (2026), Appendix C: General Tables of Units of Measurement (carat, 200 milligrams)', 'https://www.nist.gov/document/2026-nist-handbook-44-appendix-c'), ('14K rates in Dubai: Khaleej Times, 29 November 2025, reporting Dubai Jewellery Group data', None)],
      date="2026-12-09", updated="2026-12-20",
      corrections=[("2026-12-17", "The 14K, 10K and 9K line said most of the metal in these karats is not gold; 14K is 58.5% gold, so the line now gives the gold share of each."), ("2026-12-13", "India section: BIS hallmarking grades now include 9 carat (375), added in July 2025; the page listed six grades from 14 to 24 carat.")])
