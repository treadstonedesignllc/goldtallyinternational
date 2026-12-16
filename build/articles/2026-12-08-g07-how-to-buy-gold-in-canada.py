_ca_steps = [
    ("Decide what you want to hold", "Choose between bullion coins such as the Gold Maple Leaf, gold bars or wafers, jewellery, or a gold exchange traded fund bought through a brokerage account."),
    ("Check the GST/HST position", "Gold bars, wafers and coins of at least 99.5% purity that meet the CRA's definition of precious metal are generally exempt. Jewellery is generally taxable."),
    ("Choose a seller", "Buy from a bank that sells bullion, a Royal Canadian Mint authorized Bullion DNA dealer, or another established dealer. Check its address and buy back prices."),
    ("Compare the premium over spot", "Turn each quote into a percentage above the value of the gold the item contains, and compare it across sellers."),
    ("Expect identity checks", "Dealers in precious metals must report cash of $10,000 or more to FINTRAC and keep client records, so bring identification for large purchases."),
    ("Pay by a traceable method", "Use a bank transfer or debit so there is a record of the purchase."),
    ("Keep the invoice", "You need it to work out your gain or income when you sell, and the CRA can ask for it."),
]

guide("how-to-buy-gold-in-canada", "How to buy gold in Canada: GST/HST, tax and dealers", "Buying gold in Canada",
      "How to buy gold in Canada: where to buy Maple Leafs and bars, the GST/HST exemption for 99.5% gold, how gains are taxed, and FINTRAC dealer rules.",
      "mark", 8, live("CAD", "Canada") + EX + f'''
<p><strong>To buy gold in Canada, most people buy bullion coins or bars from a bank, a Royal Canadian Mint authorized dealer or another bullion dealer, or buy a gold fund through a brokerage account.</strong> Gold bars, wafers and government issued coins refined to at least 99.5% purity are generally exempt from GST/HST, while jewellery is generally taxable. Compare sellers on the premium over the gold value, and keep the invoice for tax when you sell.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _ca_steps)}</ol>

<h2>Where to buy gold in Canada</h2>
<ul>
<li><strong>Banks.</strong> According to the Royal Canadian Mint's guide <a href="https://www.mint.ca/en/lets-talk-bullion/buying-gold-and-silver-from-a-bank" rel="noopener" target="_blank">Can I buy physical bullion from a Canadian bank?</a>, every major Canadian bank except Scotiabank offers physical bullion, and banks selling Mint products are authorized Bullion DNA dealers. The Mint also notes that bank premiums are often higher than at other sellers, especially on small coins, and that branch staff are generally not bullion specialists.</li>
<li><strong>Bullion dealers.</strong> The same Mint guide says there are more than 40 authorized Bullion DNA dealers across Canada, and the Mint publishes a list of them on its website. Other dealers sell coins and bars from Canadian and foreign mints and refiners.</li>
<li><strong>Gold exchange traded funds.</strong> Funds listed on Canadian exchanges that hold gold or track its price, bought through a brokerage account. You own fund units, not metal. See <a href="/guides/gold-etfs-explained/">gold ETFs explained</a>. You can check whether an adviser or firm is registered with the Canadian Securities Administrators' National Registration Search.</li>
<li><strong>Jewellers.</strong> Price jewellery on its gold content plus design and labour, with GST/HST added.</li>
</ul>
<p>Before buying from a website, read <a href="/guides/how-to-buy-gold-online-safely/">how to buy gold online safely</a>.</p>

<h2>The Gold Maple Leaf: specifications</h2>
<p>The Royal Canadian Mint's Gold Maple Leaf bullion coin is 99.99% pure gold. The 1 oz coin has a face value of $50, a minimum guaranteed weight of 1 troy oz (31.11 g) and a diameter of 30 mm. It carries security features: precisely machined radial lines, a laser micro engraved maple leaf with the two digit year at its centre, and the Mint's Bullion DNA technology, which lets authorized dealers check a coin against a secure database.</p>
{tbl(["Feature", "1 oz Gold Maple Leaf"], [
    ["Purity", "99.99% gold"],
    ["Weight", "1 troy oz (31.11 g)"],
    ["Face value", "$50"],
    ["Diameter", "30 mm"],
    ["Edge", "Serrated"],
    ["Security", "Radial lines, micro engraved maple leaf, Bullion DNA"],
], "Royal Canadian Mint 1 oz Gold Maple Leaf specifications")}
<p>Figures are from the Mint's 2026 product sheet. A troy ounce is 31.1035 g; see <a href="/guides/gold-facts-and-figures/">gold facts and figures</a>. To compare the Maple Leaf with other coins, read our <a href="/guides/how-to-buy-gold-coins/">bullion coins guide</a>.</p>

<h2>GST/HST: when gold is exempt</h2>
<p>The CRA's GST/HST Memorandum 17.1 explains that a precious metal is a financial instrument under the Excise Tax Act. It defines a precious metal as a bar, ingot, coin or wafer of gold, silver or platinum refined to a purity of at least 99.5% for gold and platinum, and 99.9% for silver. Bars, ingots and wafers should generally be of a kind recognised for trading on Canadian financial markets, and coins qualify only if a government authority issued them and they may be used as currency.</p>
{tbl(["What you buy", "GST/HST position", "Source"], [
    ["Gold bars, ingots and wafers of 99.5% purity or more", "Generally exempt", "CRA GST/HST Memorandum 17.1"],
    ["Government issued gold coins of 99.5% purity or more, such as the Maple Leaf", "Generally exempt", "CRA GST/HST Memorandum 17.1"],
    ["Gold below 99.5% purity, or not a bar, ingot, coin or wafer", "Generally taxable", "CRA GST/HST Memorandum 17.1"],
    ["Gold jewellery", "Generally taxable", "Not a precious metal under the definition"],
], "GST/HST on gold purchases in Canada")}
<p>The memorandum also says the first sale of newly refined metal by a refiner is zero rated, and later sales are exempt. This page reflects the version of the memorandum on the CRA website in December 2026. Confirm the current rules with the CRA or a tax adviser before relying on them.</p>

<h2>Comparing prices</h2>
<p>A 1 oz Maple Leaf contains 31.1035 g of pure gold, worth {money(OZT * g(24, "CAD"), "CAD")} at our example price. If a seller asks {money(OZT * g(24, "CAD") * 1.05, "CAD")}, the premium is 5%. Ask for the buy back price as well, because the gap between the two prices is your round trip cost. Our guide to the <a href="/guides/gold-premium-over-spot/">premium over spot</a> shows the method, the <a href="/tools/gold-value-calculator/">gold value calculator</a> does the arithmetic, and the <a href="/gold-price/cad/">gold price in Canadian dollars</a> page gives today's rate.</p>

<h2>Tax when you sell</h2>
<p>The CRA's capital gains guide (<a href="https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4037/capital-gains.html" rel="noopener" target="_blank">T4037, Capital Gains 2025</a>) says the facts of each transaction decide whether a gain is a capital gain or income. A capital gain is only partly taxable: the guide gives the inclusion rate as generally one half. A gain treated as business income, for example from frequent trading, is fully taxable. The same guide lists coins among listed personal property, a class of personal use property with its own rules for losses. How your gold is treated depends on your circumstances, so confirm the current rules with the CRA or a licensed tax adviser.</p>

<h2>FINTRAC rules for gold dealers</h2>
<p>Under Canada's anti money laundering law, dealers in precious metals and stones have duties to FINTRAC, Canada's financial intelligence unit. According to FINTRAC, a dealer takes on these duties when it buys or sells precious metals in a single transaction worth $10,000 or more. Dealers must report when they receive $10,000 or more in cash from the same person in one transaction, or in smaller amounts that add up to $10,000 or more within 24 consecutive hours. They must also report suspicious transactions and keep client identification records. Expect to show identification for large purchases. Splitting cash payments to avoid a report is itself a reason for a dealer to file a suspicious transaction report.</p>

<h2>Storing and checking your gold</h2>
<p>Decide where the gold will be kept before you buy: at home, in a bank safe deposit box, or in a dealer's or third party vault. Check insurance and storage fees. Our guides on <a href="/guides/how-to-store-gold-safely/">storing gold safely</a> and <a href="/guides/how-to-spot-fake-gold-bars/">spotting fake gold bars</a> cover the checks to make.</p>''',
      faqs=[("Is there GST/HST on gold in Canada?", "Gold bars, ingots, wafers and government issued coins refined to at least 99.5% purity are precious metals under the Excise Tax Act and are generally exempt from GST/HST. Jewellery and lower purity gold are generally taxable."),
            ("Can you buy gold at a Canadian bank?", "Yes. According to the Royal Canadian Mint, all major Canadian banks except Scotiabank offer physical bullion, although bank premiums are often higher than other sources, especially on small coins."),
            ("How pure is a Gold Maple Leaf?", "The Royal Canadian Mint's Gold Maple Leaf bullion coin is 99.99% pure gold. The 1 oz coin weighs a minimum of 31.11 g and has a face value of $50."),
            ("Do you pay tax on gold profits in Canada?", "Yes. The CRA says the facts decide whether a gain is a capital gain, which is generally one half taxable, or income, which is fully taxable. Confirm your position with a tax adviser."),
            ("Do gold dealers in Canada report cash purchases?", "Yes. Dealers in precious metals must report to FINTRAC when they receive $10,000 or more in cash from one person, including smaller amounts that total $10,000 or more within 24 hours.")],
      tools=[("/gold-price/cad/", "Gold price in Canadian dollars"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[("Maple Leaf purity", "99.99%"), ("GST/HST exempt gold", "99.5% or more"), ("FINTRAC cash report", "$10,000 or more")],
      sources=[("Canada Revenue Agency: GST/HST Memorandum 17-1, Definition of Financial Instrument (precious metals, paragraphs 29 to 34)", "https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/17-1/definition-financial-instrument.html"),
               ("FINTRAC: Operational brief, risks and indicators for dealers in precious metals and stones ($10,000 transaction and cash thresholds)", "https://fintrac-canafe.canada.ca/intel/operation/dpms-eng"),
               ("Royal Canadian Mint: Can I buy physical bullion from a Canadian bank? (24 October 2024; banks, premiums, more than 40 Bullion DNA dealers)", "https://www.mint.ca/en/lets-talk-bullion/buying-gold-and-silver-from-a-bank"),
               ("Canada Revenue Agency: T4037 Capital Gains 2025 (facts decide capital or income, inclusion rate, coins as listed personal property)", "https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4037/capital-gains.html")],
      howto=_ca_steps, date="2026-12-08", updated="2026-12-16", cat="howto")
