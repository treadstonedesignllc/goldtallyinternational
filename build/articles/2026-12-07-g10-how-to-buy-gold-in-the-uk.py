_uk_steps = [
    ("Decide what you want to hold", "Choose between investment bars, legal tender coins such as Britannias and sovereigns, other bullion coins, jewellery, or a gold fund."),
    ("Check the VAT position", "Investment gold that meets the HMRC definition is exempt from VAT. Jewellery and gold that does not qualify carry VAT."),
    ("Consider capital gains tax", "Gains on Britannias and sovereigns are exempt for UK residents. Gains on bars and most other coins can be taxable."),
    ("Choose a seller", "Buy from the Royal Mint, an established bullion dealer or a jeweller that displays the hallmarking dealer's notice. Check its address and buy back prices."),
    ("Compare the premium over spot", "Convert each quote into a percentage above the value of the gold it contains."),
    ("Check hallmarks on jewellery", "Gold articles over 1 g sold in the UK must be hallmarked by one of the four UK assay offices."),
    ("Keep your invoice", "You will need it to work out any gain when you sell and to prove what you bought."),
]

guide("how-to-buy-gold-in-the-uk", "How to buy gold in the UK: VAT, CGT and hallmarks", "Buying gold in the UK",
      "How to buy gold in the UK: VAT free investment gold, CGT free Britannias and sovereigns, hallmark rules, where to buy and how to compare dealer prices.",
      "mark", 9, live("GBP", "United Kingdom") + EX + f'''
<p><strong>In the UK, investment gold bars and qualifying coins are exempt from VAT, and UK legal tender coins such as Britannias and sovereigns are also free of capital gains tax for UK residents.</strong> Jewellery carries VAT and must be hallmarked if it weighs more than 1 g. Buy from the Royal Mint, an established bullion dealer or a jeweller, compare prices as a premium over the gold value, and keep the invoice.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _uk_steps)}</ol>

<h2>VAT: what counts as investment gold</h2>
<p>HMRC's VAT Notice 701/21 defines investment gold, which is exempt from VAT, as:</p>
<ul>
<li>gold bars or wafers of at least 995 fineness, in a weight accepted by the bullion markets; or</li>
<li>gold coins minted after 1800, of at least 900 fineness, that are or have been legal tender in their country of origin, and are normally sold for no more than 180% of the open market value of the gold they contain; or</li>
<li>coins on the list of investment gold coins in VAT Notice 701/21A, which HMRC last updated on 3 July 2026.</li>
</ul>
<p>Gold that does not meet the definition, including jewellery and most collectable items, is subject to VAT. Check the current notices on GOV.UK before relying on them.</p>

<h2>Capital gains tax: coins and bars</h2>
{tbl(["Item", "VAT on purchase", "CGT on gains for UK residents"], [
    ["Britannia (gold)", "Exempt as investment gold", "Exempt: UK legal tender"],
    ["Sovereign and half sovereign", "Exempt as investment gold", "Exempt: UK legal tender"],
    ["Foreign bullion coins (Krugerrand, Maple Leaf and others)", "Exempt if they qualify as investment gold", "Taxable above the annual exempt amount"],
    ["Gold bars of 995 fineness or more", "Exempt as investment gold", "Taxable above the annual exempt amount"],
    ["Gold jewellery", "VAT charged", "Depends on the item and value; check HMRC guidance"],
], "UK tax treatment of common gold purchases")}
<p>The Royal Mint gives the capital gains tax rates as 18% for basic rate taxpayers and 24% for higher rate taxpayers, following the October 2024 Budget, on gains above the annual exempt amount of £3,000. Rates and allowances change, so confirm them with HMRC or a tax adviser. Our <a href="/guides/how-to-buy-gold-coins/">bullion coins guide</a> compares the gold content of each coin.</p>

<h2>Hallmarks on UK gold jewellery</h2>
<p>Under the Hallmarking Act 1973, gold articles weighing more than 1 g must be hallmarked before they are sold as gold. A UK hallmark has three compulsory marks: the sponsor's mark, the metal and fineness mark, and the assay office mark. The date letter is now optional. There are four assay offices: London, Birmingham, Sheffield and Edinburgh.</p>
{tbl(["Fineness mark", "Karat", "Pure gold"], [["999", "24K", "99.9%"], ["990", "about 23.8K", "99%"], ["916", "22K", "91.6%"], ["750", "18K", "75%"], ["585", "14K", "58.5%"], ["375", "9K", "37.5%"]], "UK legal gold fineness standards")}
<p>Every dealer selling precious metal items must display the British Hallmarking Council's dealer's notice explaining these marks, and online sellers must show it on their websites. Our guide to <a href="/guides/gold-hallmarks-explained/">gold hallmarks</a> explains the numbers in more detail.</p>

<h2>Where to buy gold in the UK</h2>
<ul>
<li><strong>The Royal Mint.</strong> Sells Britannias, sovereigns and bars directly.</li>
<li><strong>Bullion dealers.</strong> Publish buy and sell prices for coins and bars. Check the business address, how long it has traded, and its delivery and insurance terms.</li>
<li><strong>Jewellers.</strong> Sell hallmarked jewellery, priced on gold plus making costs and VAT.</li>
<li><strong>Gold funds.</strong> Exchange traded products listed on the London Stock Exchange, bought through a broker. See <a href="/guides/gold-etfs-explained/">gold ETFs explained</a>.</li>
</ul>
<p>For checks on online sellers, read <a href="/guides/how-to-buy-gold-online-safely/">how to buy gold online safely</a>.</p>

<h2>Comparing prices</h2>
<p>A 1 oz coin contains 31.1035 g of pure gold, worth {money(OZT * g(24, "GBP"), "GBP")} at our example price. If a dealer charges {money(OZT * g(24, "GBP") * 1.05, "GBP")}, the premium is 5%. Compare dealers on the premium and on their buy back price, because the gap between them is your round trip cost. Our guide to the <a href="/guides/gold-premium-over-spot/">premium over spot</a> shows how to work it out, and the <a href="/gold-price/gbp/">gold price in pounds</a> page gives today's rate per gram and ounce.</p>

<h2>Paying and identity checks</h2>
<p>Expect dealers to ask for identification for large purchases, because businesses dealing in high value goods must follow money laundering rules. Pay by bank transfer or card so there is a record, and keep the invoice with the item's details.</p>
<p>For how gains are worked out and reported when you sell, see <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-uk/">capital gains tax on gold in the UK</a>. When you come to sell, see <a href="/guides/how-to-sell-gold-in-the-uk/">how to sell gold in the UK</a>.</p>''',
      faqs=[("Is there VAT on gold in the UK?", "Investment gold bars of at least 995 fineness and qualifying gold coins are exempt from VAT. Jewellery and other gold that does not meet HMRC's definition carry VAT."),
            ("Which gold coins are free of capital gains tax in the UK?", "Britannias and sovereigns, because they are UK legal tender. Gains on foreign coins and bars can be taxable for UK residents."),
            ("Does all gold jewellery in the UK have to be hallmarked?", "Gold articles weighing more than 1 g must be hallmarked before being sold as gold. There are four UK assay offices: London, Birmingham, Sheffield and Edinburgh."),
            ("Where is the safest place to buy gold in the UK?", "From the Royal Mint, an established bullion dealer with a physical address and published buy back prices, or a jeweller that displays the hallmarking dealer's notice.")],
      tools=[("/gold-price/gbp/", "Gold price in pounds"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[("Investment bar fineness", "995 or more"), ("Hallmark exemption", "1 g of gold"), ("CGT free coins", "Britannia, sovereign")],
      howto=_uk_steps, date="2026-12-07", cat="howto",
      sources=[("HMRC: Gold acquisitions, imports, investments and VAT (VAT Notice 701/21), definition of investment gold", "https://www.gov.uk/guidance/gold-acquisitions-imports-investments-and-vat-notice-70121"),
               ("HMRC: Investment gold coins (VAT Notice 701/21A), updated 3 July 2026", "https://www.gov.uk/guidance/investment-gold-coins-and-vat-notice-70121a"),
               ("HMRC Capital Gains Manual CG78305: sovereigns minted from 1837 and Britannias are sterling currency and exempt", "https://www.gov.uk/hmrc-internal-manuals/capital-gains-manual/cg78305"),
               ("UK Hallmarking Act 1973, Schedules (standards of fineness)", "https://www.legislation.gov.uk/ukpga/1973/43/schedules")])
