_uk_steps = [
    ("Decide what you want to hold", "Choose between investment bars, legal tender coins such as Britannias and sovereigns, other bullion coins, jewellery, or a gold fund."),
    ("Check the VAT position", "Investment gold that meets the HMRC definition is exempt from VAT. Jewellery and gold that does not qualify carry VAT."),
    ("Consider capital gains tax", "Gains on Britannias and on sovereigns minted from 1837 are exempt for UK residents. Gains on bars and most other coins can be taxable."),
    ("Choose a seller", "Buy from the Royal Mint, an established bullion dealer or a jeweller that displays the hallmarking dealer's notice. Check its address and buy back prices."),
    ("Compare the premium over spot", "Convert each quote into a percentage above the value of the gold it contains."),
    ("Check hallmarks on jewellery", "Gold articles of 1 g or more sold in the UK must be hallmarked by one of the four UK assay offices; items under 1 g are exempt."),
    ("Keep your invoice", "You will need it to work out any gain when you sell and to prove what you bought."),
]



def _uk_dated():
    """Dated gold value in pounds of the coins and bars UK buyers compare (A41, queue row 69), from the reference
    spot price and the dated exchange-rate snapshot; plain fallback without them. Gold value only, before premium."""
    from registry import REF, REF_FX, ref_has, money_ref, OZT_G
    if not REF or not ref_has("GBP"):
        return ('<p>To see what the gold in a coin or bar is worth today, multiply its pure gold weight by the live '
                '<a href="/gold-price/24k/">24K gold price</a> per gram, or use the <a href="/tools/gold-value-calculator/">gold value calculator</a>.</p>')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    fxd = REF_FX["updated"].strftime("%d %B %Y").lstrip("0")
    gr = REF["oz"] / OZT_G
    items = [("Britannia, 1 oz (999.9)", 31.1035), ("Sovereign (22 carat)", 7.3224), ("Half sovereign (22 carat)", 3.6612),
             ("20 g of pure gold in a bar", 20.0), ("100 g of pure gold in a bar", 100.0)]
    rows = [[n, f"{w:.4f} g".replace(".0000 g", " g"), money_ref(gr * w, "GBP", 0), money_ref(gr * w * 1.05, "GBP", 0)] for n, w in items]
    return (f'<p>At the last reported spot price of {money_ref(REF["oz"], "USD", 0)} an ounce ({when}) and the exchange rate of {fxd}, '
            f'a gram of pure gold was worth {money_ref(gr, "GBP")}. The gold in a 1 oz Britannia was worth {money_ref(gr * 31.1035, "GBP", 0)} '
            f'and the gold in a sovereign {money_ref(gr * 7.3224, "GBP", 0)}. Dealers sell above these figures; the last column shows a 5% premium as an example.</p>'
            + tbl(["Coin or bar", "Pure gold", "Gold value", "Example price at 5% premium"], rows, "Gold value in pounds of common UK coins and bars at the dated spot price")
            + '<p>For the live figures, see the <a href="/gold-price/24k/">24K gold price</a> and, for sovereigns, the <a href="/gold-price/22k/">22K gold price</a>.</p>')


def _uk_faq_sov():
    from registry import REF, ref_has, money_ref, OZT_G
    base = "A sovereign contains 7.3224 g of pure gold (7.988 g of 22 carat gold), so its gold value is 7.3224 times the price of a gram of pure gold. Dealers sell common dates at a premium above that value."
    if not REF or not ref_has("GBP"):
        return base
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    return base + f" At the spot price of {when}, the gold in a sovereign was worth {money_ref(REF['oz'] / OZT_G * 7.3224, 'GBP', 0)}."


guide("how-to-buy-gold-in-the-uk", "How to Buy Gold in the UK: VAT Free Bars, CGT Free Coins", "Buying gold in the UK",
      "How to buy gold in the UK: which bars and coins are VAT free and CGT free, the gold value of a sovereign and a Britannia in pounds, hallmarks and dealers.",
      "mark", 9, live("GBP", "United Kingdom") + EX + f'''
<p><strong>In the UK, investment gold bars and qualifying coins are exempt from VAT, and UK legal tender coins, Britannias and sovereigns minted from 1837, are also free of capital gains tax for UK residents.</strong> Jewellery carries VAT and must be hallmarked if it weighs 1 g or more. Buy from the Royal Mint, an established bullion dealer or a jeweller, compare prices as a premium over the gold value, and keep the invoice.</p>
{_uk_dated()}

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
    ["Sovereign and half sovereign minted from 1837", "Exempt as investment gold", "Exempt: UK legal tender"],
    ["Sovereign minted before 1837", "Depends on the coin", "Not currency: treated as a chattel, check HMRC guidance"],
    ["Foreign bullion coins (Krugerrand, Maple Leaf and others)", "Exempt if they qualify as investment gold", "Taxable above the annual exempt amount"],
    ["Gold bars of 995 fineness or more", "Exempt as investment gold", "Taxable above the annual exempt amount"],
    ["Gold jewellery", "VAT charged", "Depends on the item and value; check HMRC guidance"],
], "UK tax treatment of common gold purchases")}
<p>The Royal Mint gives the capital gains tax rates as 18% for basic rate taxpayers and 24% for higher rate taxpayers, following the October 2024 Budget, on gains above the annual exempt amount of £3,000. HMRC's Capital Gains Manual treats sovereigns minted in 1837 and later and Britannias as sterling currency, which is why gains on them are exempt; foreign legal tender coins such as Krugerrands are chargeable assets. Rates and allowances change, so confirm them with HMRC or a tax adviser. Our guide to <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-uk/">tax on selling gold in the UK</a> shows how to work out the gain and report it. Our <a href="/guides/how-to-buy-gold-coins/">bullion coins guide</a> compares the gold content of each coin.</p>

<h2>Hallmarks on UK gold jewellery</h2>
<p>Under the Hallmarking Act 1973, gold articles weighing 1 g or more must be hallmarked before they are sold as gold; articles under 1 g are exempt. A UK hallmark has three compulsory marks: the sponsor's mark, the metal and fineness mark, and the assay office mark. The date letter is now optional. There are four assay offices: London, Birmingham, Sheffield and Edinburgh.</p>
{tbl(["Fineness mark", "Karat", "Pure gold"], [["999", "24K", "99.9%"], ["990", "about 23.8K", "99%"], ["916", "22K", "91.6%"], ["750", "18K", "75%"], ["585", "14K", "58.5%"], ["375", "9K", "37.5%"]], "UK legal gold fineness standards")}
<p>Every dealer selling precious metal items must display the British Hallmarking Council's dealer's notice explaining these marks, and online sellers must show it on their websites. Our guide to <a href="/guides/gold-hallmarks-explained/">gold hallmarks</a> explains the numbers in more detail.</p>

<h2>Where to buy gold in the UK</h2>
<ul>
<li><strong>The Royal Mint.</strong> Sells Britannias, sovereigns and bars directly. Our guide on <a href="/guides/how-to-buy-physical-gold/">how to buy physical gold</a> lists the checks to make with any seller.</li>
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
            ("Which gold coins are free of capital gains tax in the UK?", "Britannias and sovereigns minted in 1837 or later, because HMRC treats them as sterling currency. Gains on foreign coins such as Krugerrands, on bars and on pre-1837 sovereigns can be taxable for UK residents."),
            ("How much is a gold sovereign worth in pounds?", _uk_faq_sov()),
            ("Does all gold jewellery in the UK have to be hallmarked?", "Gold articles weighing 1 g or more must be hallmarked before being sold as gold; articles under 1 g are exempt. There are four UK assay offices: London, Birmingham, Sheffield and Edinburgh."),
            ("Where is the safest place to buy gold in the UK?", "From the Royal Mint, an established bullion dealer with a physical address and published buy back prices, or a jeweller that displays the hallmarking dealer's notice.")],
      tools=[("/gold-price/gbp/", "Gold price in pounds"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[("Investment bar fineness", "995 or more"), ("Hallmark exemption", "Under 1 g of gold"), ("CGT free coins", "Britannia, sovereign")],
      howto=_uk_steps, date="2026-12-07", updated="2026-12-15", cat="howto",
      corrections=[("2026-12-15", "The page said gold articles over 1 g must be hallmarked. Under the Hallmarking Act 1973 the exemption covers gold articles under 1 g, so articles of exactly 1 g must be hallmarked too; it now says so."), ("2026-12-13", "The page said all sovereigns are free of capital gains tax. HMRC treats only sovereigns minted in 1837 and later as sterling currency; it now says so.")],
      sources=[("HMRC: Gold acquisitions, imports, investments and VAT (VAT Notice 701/21), definition of investment gold", "https://www.gov.uk/guidance/gold-acquisitions-imports-investments-and-vat-notice-70121"),
               ("HMRC: Investment gold coins (VAT Notice 701/21A), updated 3 July 2026", "https://www.gov.uk/guidance/investment-gold-coins-and-vat-notice-70121a"),
               ("HMRC Capital Gains Manual CG78305: sovereigns minted from 1837 and Britannias are sterling currency and exempt", "https://www.gov.uk/hmrc-internal-manuals/capital-gains-manual/cg78305"),
               ("UK Hallmarking Act 1973, Schedules (standards of fineness; Schedule 1 exemption for gold articles under 1 g)", "https://www.legislation.gov.uk/ukpga/1973/43/schedules")])
