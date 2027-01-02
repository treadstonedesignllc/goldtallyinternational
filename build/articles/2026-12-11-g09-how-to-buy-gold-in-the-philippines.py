_ph_steps = [
    ("Check today's price per gram", "Work out the gold value of the karat you want from the price of pure gold, so you can see how much of the asking price is gold and how much is the seller's margin."),
    ("Read the karat mark", "Look for a mark such as 14K, 18K or 21K. Selling gold marked above its actual fineness is an offence under Article 187 of the Revised Penal Code."),
    ("Weigh the piece", "Ask for the weight in grams and watch it weighed."),
    ("Ask for a receipt", "Get a receipt that shows the karat, weight, price and the seller's name, and check how VAT is shown."),
    ("Check anyone offering a gold investment", "If someone promises a fixed return on gold, check the Securities and Exchange Commission's advisories before you pay."),
    ("Keep the receipt with the piece", "It helps when you resell, pawn or insure the gold."),
]

_php = g(24, "PHP")
_bars = [[f"{w} g", k, f"{w * p:g} g", money(_php * w * p, "PHP")] for w in (1, 5, 10) for k, p in (("24K", 1.0), ("18K", 0.75))]
_rows = [[k, f"{p * 100:.2f}%", money(_php * p, "PHP"), money(_php * p * 10, "PHP")] for k, p in [("24K", 1.0), ("22K", 0.9167), ("21K", 0.875), ("18K", 0.75), ("14K", 0.585)]]

guide("how-to-buy-gold-in-the-philippines", "How to buy gold in the Philippines: bars, karats, pawnshops", "Buy gold in the Philippines",
      "How to buy gold in the Philippines: small gold bars from pawnshop chains, jewellery, karat marks and the law, 12% VAT, scam warnings and gold value by karat.",
      "chain", 8, EX + f'''
<p><strong>In the Philippines, most people buy gold as jewellery from jewellers and pawnshops, priced by weight and karat. Before you pay, work out the gold value from today's price per gram, check the karat mark, and get a receipt showing weight and karat.</strong> Pawnshop chains also sell small gold bars from 1 gram, in 24K and in 18K, so check the karat of a bar before you compare prices. The Bangko Sentral ng Pilipinas (BSP) buys gold from small scale miners for the country's reserves, but we found no BSP programme that sells gold to the public.</p>
{live("PHP", "the Philippines")}

<h2>Where to buy gold bars in the Philippines</h2>
<p>Small gold bars are sold by the large pawnshop chains and their jewellery shops, in branches and online. Cebuana Lhuillier says it launched its own 24K gold bar in November 2022 and sells minted bars in 18K and 24K, some as light as 1 gram (<a href="https://platform.cebuanalhuillierjewelry.com/category/gold-bars" rel="noopener">Cebuana Lhuillier Jewelry</a>). Palawan Pawnshop launched Palawan Gold bars of 99.99% gold in 2024, sold first at about 600 of its branches and online, The Philippine Star reported on 13 December 2024 (<a href="https://philstar.com/lifestyle/2024/12/13/2407133/why-invest-gold-nowpawnshop-chain-explains" rel="noopener">The Philippine Star</a>). We name these sellers because the sources describe them, not as a recommendation, and we found no BSP programme that sells bars to the public.</p>
<p>A bar marked 18K holds 75% gold, so it contains a quarter less gold than a 24K bar of the same weight. The table shows the gold in each bar and its gold value at our <strong>example</strong> price. A seller's price is higher, because it includes minting, packaging and the seller's margin.</p>
{tbl(["Bar", "Karat", "Pure gold in the bar", "Gold value (example)"], _bars, "Gold content and gold value of small gold bars in Philippine pesos at an example price")}
<p>In Manila, Binondo's Ongpin Street is the traditional gold street; the <a href="/guides/gold-rate-in-manila-today/">gold rate in Manila today</a> covers its jewellers, the Japan, Italian and Chinese gold names and why rate sites show different figures. Before you pay for a bar, ask for its price per gram, the karat stamped on it and what the seller pays to buy it back, and compare each with the gold value from today's <a href="/gold-price/php/">gold price in pesos</a>. Our guide to <a href="/guides/gold-premium-over-spot/">the premium over spot</a> shows how to turn a price into a percentage above the gold value.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _ph_steps)}</ol>

<h2>Gold value by karat</h2>
<p>The table shows the gold value per gram and per 10 g of each karat at our <strong>example</strong> price. Shop prices are higher, because they include design, labour and the seller's margin. Comparing a shop price with the gold value shows how much of the price is gold.</p>
{tbl(["Karat", "Gold content", "Gold value per gram (example)", "Gold value of 10 g (example)"], _rows, "Gold value by karat in Philippine pesos at an example price")}
<p>See the live <a href="/gold-price/php/">gold price in pesos</a> for today's figures, and use the <a href="/tools/gold-value-calculator/">gold value calculator</a> for your own weights. Our guide to <a href="/guides/18k-vs-14k-gold/">18K vs 14K gold</a> compares the two most common jewellery karats, and <a href="/guides/21k-gold-explained/">21K gold explained</a> covers the karat often sold in the Gulf.</p>

<h2>What the law says about karat marks</h2>
<p>The Philippines has no national hallmarking office of the kind found in the UK or India, as far as we could find. The main protection is Article 187 of the Revised Penal Code, which punishes anyone who knowingly sells or disposes of gold or silver articles whose stamps or marks fail to show the actual fineness. For gold, a mark fails if the tested fineness is more than half a karat below what it claims. For gold watch cases and flatware, the limit is three thousandths. To see what a silver piece is worth by weight, the <a href="/silver-price/php/">silver price today in the Philippines</a> gives the value per gram in pesos.</p>
<p>The offence requires that the seller knew, so a mark is not a guarantee. If you are buying a costly piece, ask whether the seller will let it be tested, and read <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> for what each test can show. The same idea applies at the border: Section 118 of the Customs Modernization and Tariff Act prohibits importing gold items whose mark does not show the actual fineness, which matters if you buy jewellery abroad (see <a href="/guides/bringing-gold-to-the-philippines/">bringing gold to the Philippines</a>).</p>

<h2>Buying from pawnshops</h2>
<p>Pawnshops lend against gold jewellery, and some sell jewellery too. They are supervised by the BSP under the Pawnshop Regulation Act (Presidential Decree 114). Under that law:</p>
<ul>
<li>The pawnbroker must give a signed pawn ticket free of charge for each loan.</li>
<li>The borrower may redeem the item within 90 days after the loan matures.</li>
<li>Unredeemed items may be sold only at a public auction run by a licensed auctioneer, with notice published in at least two daily newspapers in the week before the sale.</li>
</ul>
<p>If you buy a second hand piece from a pawnshop, the same checks apply as at a jeweller: karat mark, weight and a receipt. If you are pledging your own gold rather than buying, compare the loan offered with the gold value in the table above.</p>

<h2>VAT on gold</h2>
<p>The standard VAT rate in the Philippines is 12%. Revenue Regulations 13-2018 list the sale of gold to the BSP as VAT exempt. We found no BIR rule that treats retail jewellery differently from other goods, so ask the seller whether VAT is included in the price and shown on the receipt.</p>

<h2>The BSP and small scale miners</h2>
<p>According to an LBMA account of the BSP's gold operations, small scale miners are required by law to sell their gold to the BSP, which buys at prevailing market prices through buying stations in Luzon, Mindanao and Metro Manila. The BSP's refinery began operating in 1977 and was accredited by the LBMA in 1979. Republic Act 11256 of 2019 exempts sales of gold to the BSP by registered small scale miners from excise tax and income tax. The BSP resells some gold to local jewellers and industrial users as grains and sheets, but the same account does not describe sales to the public.</p>

<h2>Gold tokens and crypto platforms</h2>
<p><strong>A gold token is a digital claim on gold held by the company that issues it, not gold you hold yourself.</strong> Some crypto platforms offer gold tokens such as PAX Gold (PAXG) to users in the Philippines. Paxos says each PAXG token is backed by one fine troy ounce of London Good Delivery gold held in custody by Paxos Trust Company in the United States, under the oversight of the US Office of the Comptroller of the Currency, and that PAXG can be redeemed for physical gold, unallocated gold in London or US dollars (<a href="https://paxos.com/paxg" rel="noopener">Paxos</a>).</p>
<p>One fine troy ounce is {OZT:g} grams of pure gold, worth about {money(_php * OZT, "PHP")} at our <strong>example</strong> price. Compare a token's price in pesos with that figure to see the platform's spread. Any company that offers crypto asset services in the Philippines must register with the Securities and Exchange Commission and hold a crypto asset service provider licence under rules the SEC issued on 30 May 2025, the Philippine Daily Inquirer reported on 4 June 2025 (<a href="https://business.inquirer.net/528898/sec-issues-regulations-for-crypto-service-providers" rel="noopener">Inquirer</a>). Check the SEC's list before you open an account, and read how redemption works, its minimum and its fees in the issuer's own terms.</p>

<h2>Watch for gold investment scams</h2>
<p>The Securities and Exchange Commission has issued advisories against schemes that use gold as a hook. In September 2023 it warned against "SPRHY Gold Investment", which promised returns of 15% to 30% after 30 days on amounts from PHP 5,000 to PHP 500,000. The SEC said the entity was not registered or licensed to solicit investments, that the scheme had the characteristics of a Ponzi scheme, and that recruiters could face criminal liability. A promised fixed return on gold is a warning sign. Check the SEC's advisories before you pay anyone, and read <a href="/guides/how-to-avoid-gold-scams/">how to avoid gold scams</a>.</p>''',
      faqs=[("Where can I buy gold in the Philippines?", "Most buyers use jewellers and pawnshops, which sell gold jewellery priced by weight and karat. Compare each price with the gold value worked out from today's price per gram."),
            ("Where can I buy gold bars in the Philippines?", "Pawnshop chains such as Cebuana Lhuillier and Palawan Pawnshop sell small gold bars in their branches and online; Cebuana Lhuillier lists bars as light as 1 gram. Some bars are 24K and some are 18K, so compare the price per gram of pure gold, not per gram of bar."),
            ("Does the Bangko Sentral ng Pilipinas sell gold to the public?", "We found no BSP programme selling gold to the public. The BSP buys gold from small scale miners and resells some to local jewellers and industrial users as grains and sheets."),
            ("Is it illegal to sell falsely marked gold in the Philippines?", "Yes. Article 187 of the Revised Penal Code punishes knowingly selling gold articles whose marks do not show the actual fineness. For gold, a mark fails if the actual fineness is more than half a karat below it."),
            ("Is there VAT on gold in the Philippines?", "The standard VAT rate is 12%. Revenue Regulations 13-2018 make the sale of gold to the BSP VAT exempt. Ask a seller whether VAT is included and shown on the receipt."),
            ("Can I buy gold tokens in the Philippines?", "Some crypto platforms offer gold tokens such as PAX Gold, which its issuer says is backed by one fine troy ounce of gold held in custody in the United States. A token is a claim on the issuer's gold, not gold in your hands. Companies offering crypto asset services in the Philippines must register with the SEC."),
            ("What rights do I have when I pawn gold in the Philippines?", "Under Presidential Decree 114, you receive a free signed pawn ticket, you may redeem the item within 90 days after maturity, and unredeemed items can be sold only at a public auction with published notice.")],
      tools=[("/gold-price/php/", "Gold price in Philippine pesos"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[("Standard VAT", "12%"), ("Pawn redemption", "90 days after maturity"), ("Mark tolerance", "Half a karat")],
      howto=_ph_steps, date="2026-12-11", updated="2027-01-02", cat="howto",
      sources=[("Lawphil: Act No. 3815, Revised Penal Code, Article 187", "https://lawphil.net/statutes/acts/act1930/act_3815_1930.html"),
               ("Lawphil: Presidential Decree No. 114, Pawnshop Regulation Act", "https://lawphil.net/statutes/presdecs/pd1973/pd_114_1973.html"),
               ("Supreme Court E-Library: Republic Act No. 11256", "https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/95834"),
               ("Bureau of Internal Revenue: Revenue Regulations No. 13-2018 (copy hosted by KPMG Philippines)", "https://frv.kpmg.us/content/dam/kpmg/ph/pdf/InTAX/2018/RR%20No.%2013-2018%20Corrected%20Copy.pdf"),
               ("LBMA Alchemist issue 96: The Bangko Sentral ng Pilipinas and gold", "https://www.lbma.org.uk/alchemist/issue-96/the-bangko-sentral-ng-pilipinas-and-gold"),
               ("Cebuana Lhuillier Jewelry: Gold bars", "https://platform.cebuanalhuillierjewelry.com/category/gold-bars"),
               ("The Philippine Star, 13 December 2024: Why invest in gold now? Pawnshop chain explains", "https://philstar.com/lifestyle/2024/12/13/2407133/why-invest-gold-nowpawnshop-chain-explains"),
               ("Paxos: Pax Gold (PAXG)", "https://paxos.com/paxg"),
               ("Philippine Daily Inquirer, 4 June 2025: SEC issues regulations for crypto service providers", "https://business.inquirer.net/528898/sec-issues-regulations-for-crypto-service-providers"),
               ("Securities and Exchange Commission: Advisory on SPRHY Gold Investment (September 2023)", "https://www.sec.gov.ph/wp-content/uploads/2023/09/2023Advisory_SPRHY-GOLD-INVESTMENT_SPRHY-CASH-PALUWAGAN.pdf")])
