_de_steps = [
    ("Decide what you want to hold", "Choose between investment bars, bullion coins, jewellery, or an exchange traded gold security such as Xetra-Gold."),
    ("Check the VAT position", "Investment gold as defined in §25c UStG is exempt from VAT. Jewellery and gold that does not qualify carry 19% VAT."),
    ("Understand the one year rule", "Gains on physical gold held privately for more than one year are not taxed under §23 EStG. Shorter holdings can be taxable."),
    ("Choose a seller", "Buy from a bank, an established precious metals dealer or a jeweller. Check the business address, its buy back prices and its delivery terms."),
    ("Compare the premium over spot", "Convert each quote into a percentage above the value of the gold it contains, using the day's price in euros."),
    ("Expect identity checks for cash", "Dealers must carry out due diligence on cash purchases of precious metals of €2,000 or more, including split payments."),
    ("Keep your invoice", "It proves the purchase date and price, which you need to show the holding period when you sell."),
]

guide("how-to-buy-gold-in-germany", "How to Buy Gold in Germany: VAT, Tax Rules and Where to Buy", "Buying gold in Germany",
      "Investment gold is VAT free in Germany and private gains are tax free after one year. Where to buy, the €1,000 limit, ID for cash from €2,000, Xetra-Gold.",
      "mark", 9, live("EUR", "Germany") + EX + f'''
<p><strong>In Germany, investment gold bars of at least 995 fineness and qualifying gold coins are exempt from VAT under §25c UStG, and gains on physical gold held privately for more than one year are not taxed under §23 EStG.</strong> Jewellery carries 19% VAT. You can buy from banks, precious metals dealers and jewellers, or hold a gold backed security such as Xetra-Gold through a securities account. Dealers must check your identity for cash purchases of €2,000 or more.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _de_steps)}</ol>

<h2>VAT: what counts as investment gold</h2>
<p>Section 25c of the German VAT Act (Umsatzsteuergesetz) exempts the supply of investment gold (Anlagegold) from VAT. It follows Article 344 of the EU VAT Directive 2006/112/EC, which uses the same definition across the EU. Investment gold means:</p>
<ul>
<li>gold bars or wafers of at least 995 thousandths fineness, in a weight accepted by the gold markets; or</li>
<li>gold coins of at least 900 thousandths fineness, minted after 1800, that are or have been legal tender in their country of origin, and are normally sold for no more than 80% above the open market value of the gold they contain.</li>
</ul>
<p>Put another way, a qualifying coin sells for at most 180% of its gold value. Gold that does not meet the definition, including jewellery, is taxed at Germany's standard VAT rate of 19%. Our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page lists the standard purities, and <a href="/guides/how-to-buy-gold-bars/">how to buy gold bars</a> explains bar sizes and brands.</p>
{tbl(["Item", "VAT on purchase", "Rule"], [
    ["Gold bar or wafer, 995 fine or more", "Exempt", "§25c(2) no. 1 UStG"],
    ["Bullion coin, 900 fine or more, minted after 1800, legal tender, sold at up to 180% of gold value", "Exempt", "§25c(2) no. 2 UStG"],
    ["Coin that misses any of the coin conditions", "VAT charged", "Not investment gold"],
    ["Gold jewellery", "19% VAT", "Standard rate"],
], "German VAT on common gold purchases")}

<h2>Income tax: the one year holding period</h2>
<p>For private investors, a sale of physical gold is a private sale transaction (privates Veräußerungsgeschäft) under §23(1) sentence 1 no. 2 of the Income Tax Act (Einkommensteuergesetz). The gain is taxable only if the period between buying and selling is not more than one year. Sell after more than one year and the gain is not taxed.</p>
<p>Gains from sales within one year are added to your other income and taxed at your personal income tax rate. They stay tax free if your total gain from all private sale transactions in the calendar year is less than €1,000. This is a Freigrenze, not an allowance: if the total reaches €1,000, the whole amount becomes taxable, not only the part above it. The Growth Opportunities Act of 27 March 2024 raised this limit from €600 to €1,000.</p>
{tbl(["Situation", "Tax on the gain"], [
    ["Physical gold held privately for more than one year", "Not taxed under §23 EStG"],
    ["Held one year or less, total private sale gains in the year under €1,000", "Not taxed"],
    ["Held one year or less, total private sale gains of €1,000 or more", "Whole gain taxed at your personal rate"],
], "German income tax on private gold sales")}
<p>Tax rules and limits change. Confirm the current position with the Federal Ministry of Finance, your tax office (Finanzamt) or a tax adviser (Steuerberater) before you sell.</p>

<h2>Xetra-Gold and similar securities</h2>
<p>Xetra-Gold is an exchange traded bearer bond issued by Deutsche Börse Commodities GmbH. According to Deutsche Börse, each note gives the holder the right to demand delivery of one gram of gold, and the issue was backed by 172.8 tonnes of gold at the end of 2025. You buy it through a securities account at a bank or broker, paying brokerage and the product's costs.</p>
<p>The Federal Fiscal Court (Bundesfinanzhof) ruled on 12 May 2015 (VIII R 35/14 and VIII R 4/15) that gains from selling or redeeming Xetra-Gold more than one year after purchase are not taxable, because the notes carry a claim to physical gold and are treated like gold itself rather than capital investment income. In a later ruling of 6 February 2018 (IX R 33/17), the court held that taking delivery of the gold in exchange for the notes is not a taxable sale. These rulings concern securities with a right to delivery of gold. Other gold products may be taxed differently, so read the terms of each product and check its tax treatment before buying. <a href="/guides/gold-etfs-explained/">Gold ETFs explained</a> compares listed gold products.</p>

<h2>Cash purchases and identity checks</h2>
<p>Under the Money Laundering Act (Geldwäschegesetz), dealers in goods must carry out customer due diligence, including identifying the buyer, for cash transactions in precious metals of €2,000 or more. Guidance for dealers from the government of Middle Franconia (November 2025) states that the threshold also covers payments split into smaller amounts. Cash purchases below €2,000 are not caught by this rule, but a dealer may still ask for identification. Paying by bank transfer or card leaves a record of what you bought.</p>

<h2>Taking gold into or out of Germany</h2>
<p>Gold coins and bars count as cash at the EU border. If you enter or leave the EU through Germany carrying cash of €10,000 or more, you must declare it to customs, online or in writing, at the time you cross. The federal government's service portal lists coins with a gold content of at least 90% and gold bars, nuggets or clumps with a gold content of at least 99.5% as cash for this rule, which comes from Article 3 of EU Regulation 2018/1672. At our example price, four 1 oz bullion coins are worth {money(4 * OZT * g(24, "EUR"), "EUR")}, so a small number of coins can reach the threshold on their own. Jewellery is not on that list, but the country you travel to may have its own customs rules for it. Our guide to <a href="/guides/how-to-declare-gold-at-customs/">declaring gold at customs</a> covers the rules in other countries.</p>

<h2>Where to buy gold in Germany</h2>
<ul>
<li><strong>Banks.</strong> Some banks sell bars and coins to their customers. Deutsche Bank, for example, says its customers order through a branch adviser and need a current account with the bank.</li>
<li><strong>Precious metals dealers.</strong> Publish buy and sell prices for bars and coins, in shops and online. Check the company register entry, the physical address, and the delivery and insurance terms. Our guide on <a href="/guides/how-to-store-gold-safely/">how to store gold safely</a> compares a home safe, a bank box and a vault for what you buy.</li>
<li><strong>Jewellers.</strong> Sell jewellery priced on gold content plus making costs and 19% VAT. See <a href="/guides/how-jewellery-prices-are-calculated/">how jewellery prices are calculated</a>.</li>
<li><strong>Securities accounts.</strong> Give access to exchange traded gold securities.</li>
</ul>
<p>Before paying an online seller, read <a href="/guides/how-to-buy-gold-online-safely/">how to buy gold online safely</a>. If you buy coins from a private seller, check their weight and size against the mint's figures with our guide on <a href="/guides/how-to-spot-fake-gold-coins/">how to spot fake gold coins</a>.</p>

<h2>Comparing prices</h2>
<p>A 1 oz coin contains 31.1035 g of pure gold, worth {money(OZT * g(24, "EUR"), "EUR")} at our example price. If a dealer charges {money(OZT * g(24, "EUR") * 1.04, "EUR")}, the premium is 4%. A 100 g bar of 999.9 gold contains gold worth {money(100 * g(24, "EUR") * 0.9999, "EUR")} at the same example price. Compare sellers on the premium and on their buy back price, because the gap between them is your round trip cost. Our guide to the <a href="/guides/gold-premium-over-spot/">premium over spot</a> shows the method, the <a href="/tools/gold-value-calculator/">gold value calculator</a> works it out for any weight, and the <a href="/gold-price/eur/">gold price in euros</a> page gives today's rate per gram and ounce. For personal investment or tax decisions, speak to a licensed adviser.</p>''',
      faqs=[("Where can I buy gold in Germany?", "You can buy bars and coins from precious metals dealers, in shops and online, and from some banks, which usually sell to their own customers. Jewellers sell jewellery, which carries 19% VAT. Gold backed securities such as Xetra-Gold are bought through a securities account. Compare the premium over the gold value and the buy back price, and keep the invoice."),
            ("Is gold VAT free in Germany?", "Investment gold is exempt from VAT under §25c UStG: bars of at least 995 fineness, and coins of at least 900 fineness minted after 1800 that are or were legal tender and sell for no more than 80% above their gold value. Jewellery carries 19% VAT."),
            ("Is selling gold tax free in Germany?", "For private investors, gains on physical gold held for more than one year are not taxed under §23 EStG. Gains within one year are tax free only if total private sale gains in the calendar year are below €1,000."),
            ("How much gold can I buy anonymously in Germany?", "Under the Money Laundering Act, dealers must identify buyers for cash purchases of precious metals of €2,000 or more, including split payments. Below that amount the rule does not apply, although a dealer may still ask for identification."),
            ("Do I have to declare gold when leaving Germany?", "If you leave or enter the EU through Germany with cash of €10,000 or more, you must declare it to customs, and gold coins of at least 90% gold and bars of at least 99.5% count as cash for this rule (EU Regulation 2018/1672)."),
            ("Is Xetra-Gold taxed like physical gold?", "The Federal Fiscal Court ruled in 2015 that gains on selling or redeeming Xetra-Gold more than one year after purchase are not taxable, because each note carries a claim to delivery of one gram of gold.")],
      tools=[("/gold-price/eur/", "Gold price in euros"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[("VAT free bar fineness", "995 or more"), ("Tax free after", "More than 1 year"), ("Cash ID threshold", "€2,000")],
      howto=_de_steps, date="2026-12-08", updated="2026-12-22", cat="howto",
      sources=[("Federal Ministry of Justice: Umsatzsteuergesetz §25c, Besteuerung der Umsätze mit Anlagegold", "https://www.gesetze-im-internet.de/ustg_1980/__25c.html"),
               ("Federal Ministry of Justice: Einkommensteuergesetz §23, Private Veräußerungsgeschäfte (one year period, €1,000 limit)", "https://www.gesetze-im-internet.de/estg/__23.html"),
               ("Federal service portal: Declaring cash of €10,000 or more when entering or leaving Germany (gold coins and bars count as cash)", "https://verwaltung.bund.de/leistungsverzeichnis/DE/leistung/99122008261000"),
               ("Your Europe (European Union): Carrying cash when entering or leaving the EU", "https://europa.eu/youreurope/citizens/travel/carry/carrying-cash/index_de.htm")])
