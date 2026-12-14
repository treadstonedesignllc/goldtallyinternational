_my_steps = [
    ("Check the day's price", "Look up the 999 and 916 price per gram before you go, and ask the seller which rate it is using."),
    ("Choose the form of gold", "Decide between 916 or 999 jewellery, bullion bars and coins such as the Kijang Emas, or a bank gold investment account."),
    ("Check the fineness mark", "Under the Trade Descriptions rules, gold articles must be marked with their fineness in numbers, such as 916 or 999."),
    ("Ask for the upah in writing", "Get the workmanship charge as a figure for the piece, then compare it as a percentage of the gold value across shops."),
    ("Check the receipt", "The receipt must show the fineness, weight, gold price per gram, price and any making charge, in Bahasa Malaysia."),
    ("Understand what is protected", "Gold investment accounts are not protected by PIDM deposit insurance. Read the bank's terms on spreads and conversion."),
    ("Keep the receipt", "You will need it for any complaint about purity or weight and when you sell."),
]

guide("how-to-buy-gold-in-malaysia", "Where to Buy Gold in Malaysia: 916, 999 and Kijang Emas", "Buying gold in Malaysia",
      "Where to buy gold in Malaysia: jewellers for 916 and 999, Maybank for the Kijang Emas, bank gold accounts (not PIDM protected), upah, SST and the receipt.",
      "mark", 9, live("MYR", "Malaysia") + EX + f'''
<p><strong>In Malaysia you can buy gold from jewellers, which sell 916 (22K) and 999 (24K) jewellery; from selected Maybank branches, which sell Bank Negara Malaysia's Kijang Emas bullion coin; and through bank gold investment accounts, which record your gold in grams.</strong> Jewellery is priced on the gold weight plus an upah, or workmanship charge, and every gold article must be marked with its fineness. Whoever you buy from, compare the price with the gold value and ask for the buy back price. Gold investment accounts are not protected by PIDM, so read the terms before you open one.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _my_steps)}</ol>

<h2>916 and 999 gold</h2>
<p>916 gold is 91.6% pure gold, which is 22 karat. 999 gold is 99.9% pure, sold as 24 karat. Malaysia's Trade Descriptions (Articles Made of Precious Metals) Regulations 1994, published by the Ministry of Domestic Trade and Cost of Living (KPDN), set the permitted fineness standards for gold and require every gold article offered for sale to be marked clearly and permanently with its fineness in Arabic numerals.</p>
{tbl(["Fineness mark", "Karat", "Pure gold"], [["999", "24K", "99.9%"], ["950", "about 23K", "95%"], ["916", "22K", "91.66%"], ["875", "21K", "87.5%"], ["835", "about 20K", "83.5%"], ["750", "18K", "75%"], ["585", "14K", "58.5%"], ["375", "9K", "37.5%"]], "Gold fineness standards under Malaysia's Trade Descriptions regulations")}
<p>Under the same regulations, 916.6 gold is marked 916, an article that falls between two standards must be described by the lower one, and nothing below 375 may be called gold. Very small or thin articles under 1.5 g are exempt from marking, and coins and bullion are among the listed exemptions. Gold plated items must be described as plated ("disadur") and may not carry a fineness mark. Our <a href="/guides/what-is-916-gold/">guide to 916 gold</a> and the <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page give more detail on these purities, and <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> lists checks beyond the mark.</p>

<h2>Upah and the receipt you should get</h2>
<p>Upah is the workmanship charge a jeweller adds for making a piece. It is often quoted per gram or per piece and varies with the design and the shop. The regulations require the seller to give a receipt at the time of sale showing the seller's name and address, the date, the type of article, its fineness, the gold price per gram, its weight and price, and any making charge. The details must be in Bahasa Malaysia. Compare upah across shops as a percentage of the gold value; see <a href="/guides/gold-making-charges-explained/">gold making charges explained</a>.</p>
<p>At our example price, 10 g of 916 gold contains gold worth {money(10 * g(22, "MYR"), "MYR")}. With an upah of RM 30 per gram, the piece costs {money(10 * g(22, "MYR") + 300, "MYR")}, and the upah is {(300 / (10 * g(22, "MYR")) * 100):.1f}% of the gold value. Our <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> runs the same sum with today's rate.</p>

<h2>The Kijang Emas</h2>
<p>The Kijang Emas is Malaysia's gold bullion coin, issued by Bank Negara Malaysia and launched on 17 July 2001. According to the central bank, it was minted by the Royal Mint of Malaysia, is legal tender, and is bought and sold at prices that follow the international gold price. Maybank sells the coins at selected branches, and Bank Negara Malaysia publishes daily Kijang Emas prices.</p>
{tbl(["Size", "Face value", "Weight", "Purity", "Gold value at our example price"], [
    ["1 oz", "RM 200", "31.105 g", "99.99%", money(OZT * g(24, "MYR"), "MYR")],
    ["1/2 oz", "RM 100", "15.550 g", "99.99%", money(OZT / 2 * g(24, "MYR"), "MYR")],
    ["1/4 oz", "RM 50", "7.780 g", "99.99%", money(OZT / 4 * g(24, "MYR"), "MYR")],
], "Kijang Emas specifications from Bank Negara Malaysia")}
<p>The face value is far below the gold value, so the coin trades on its gold content. Compare the selling price with the gold value to find the premium, and ask for the buy back price at the same time. Our guide to the <a href="/guides/gold-premium-over-spot/">premium over spot</a> explains the method.</p>

<h2>Bank gold investment accounts</h2>
<p>Several banks offer a gold investment account (GIA) that records your holding in grams without you taking delivery. UOB Malaysia, for example, describes accounts held in grams or kilograms with buy and sell prices set by the bank and conversion to physical gold subject to approval and fees. Perbadanan Insurans Deposit Malaysia (PIDM) states that gold related investment products or accounts are not protected by PIDM, whose cover for eligible deposits is RM250,000 per depositor per member bank. A GIA is not principal protected: its value moves with the gold price, and the spread between the bank's buy and sell prices is a cost. Some banks offer Islamic versions. Compare it with other routes in <a href="/guides/how-to-invest-in-gold/">how to invest in gold</a>, and see how banks in other countries structure gold accounts in <a href="/guides/how-to-buy-gold-from-a-bank/">how to buy gold from a bank</a>.</p>

<h2>Shariah considerations</h2>
<p>For Muslim buyers, gold is a ribawi item, and its exchange for money is subject to conditions. The parameters agreed by the Muzakarah of the National Fatwa Council in October 2011, and published by Maybank Islamic, include that the price is known, the seller owns the gold, its purity and form are stated, and the exchange is completed on the spot, with possession (taqabudh) taking place before the parties part for gold bars and coins. Instalment and deferred payment for gold are not allowed under these parameters, though the council treats card payment as cash. In 2014 the Securities Commission Malaysia issued Shariah parameters, endorsed by its Shariah Advisory Council, for Islamic exchange traded funds based on gold and silver. Views differ between scholars on some details, such as accounts where no metal is delivered, so confirm a product with a trusted scholar. Our guide <a href="/guides/is-gold-investment-halal/">is gold investment halal?</a> sets out the wider debate.</p>

<h2>SST on gold</h2>
<p>On 1 July 2025 the Ministry of Finance revised the sales tax, applying rates of 5% or 10% to more discretionary goods, and widened the scope of service tax. Gold was not brought into the tax in that review: Treasury Secretary General Datuk Johan Mahmood Merican said in June 2025 that gold purchases, including gold bars and jewellery, would not be subject to SST. Royal Malaysian Customs Department sales tax material from 2018 also lists the manufacture of jewellery and goldsmiths' wares and the refining of gold among activities exempt from sales tax registration. Tax rules change, so confirm the current position on the MySST portal before relying on it.</p>

<h2>Comparing prices</h2>
<p>A 100 g bar of 999.9 gold contains gold worth {money(100 * g(24, "MYR"), "MYR")} at our example price. If a seller asks {money(100 * g(24, "MYR") * 1.03, "MYR")}, the premium is 3%. Compare sellers on the premium and their buy back price, since the gap between them is your round trip cost. The <a href="/gold-price/myr/">gold price in ringgit</a> page gives today's rate per gram, and <a href="/guides/how-to-buy-gold-bars/">how to buy gold bars</a> lists checks on refiner and packaging. For personal investment decisions, speak to a licensed adviser. Buying elsewhere in the region? See <a href="/guides/how-to-buy-gold-in-the-philippines/">how to buy gold in the Philippines</a> and <a href="/guides/how-to-buy-gold-in-vietnam/">how to buy gold in Vietnam</a>.</p>''',
      faqs=[("Where is the best place to buy gold in Malaysia?", "There is no single best seller. Jewellers sell 916 and 999 jewellery priced on gold weight plus upah, selected Maybank branches sell the Kijang Emas coin, and banks offer gold investment accounts, which PIDM does not protect. Compare each seller's price with the gold value and its buy back price, and get a receipt showing fineness, weight and price per gram."),
            ("What is the difference between 916 and 999 gold?", "916 gold is 91.6% pure gold, or 22 karat, and is mostly used for jewellery. 999 gold is 99.9% pure, or 24 karat, and is used for bars, coins and some jewellery."),
            ("Is there SST on gold in Malaysia?", "In June 2025 the Treasury Secretary General said gold purchases, including gold bars and jewellery, would not be subject to SST under the expanded tax from 1 July 2025. Confirm the current rules on the MySST portal."),
            ("Is a gold investment account protected by PIDM?", "No. PIDM states that gold related investment products or accounts are not protected by deposit insurance. Their value moves with the gold price."),
            ("What is upah in gold jewellery?", "Upah is the workmanship charge a jeweller adds to the value of the gold. Malaysian rules require any making charge to be shown on the receipt."),
            ("Where can I buy Kijang Emas?", "Maybank sells Kijang Emas coins at selected branches, at prices linked to the international gold price. Bank Negara Malaysia publishes daily Kijang Emas prices.")],
      tools=[("/gold-price/myr/", "Gold price in ringgit"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[("916 gold", "91.6% pure, 22K"), ("Kijang Emas purity", "99.99%"), ("PIDM cover for gold accounts", "None")],
      howto=_my_steps, date="2026-12-08", updated="2026-12-14", cat="howto")
