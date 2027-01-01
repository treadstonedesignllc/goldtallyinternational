_sg_steps = [
    ("Decide what you want to hold", "Choose between investment bars and coins, 916 jewellery, a bank gold account or certificate, or a gold fund listed on SGX."),
    ("Check whether the item is IPM", "Investment precious metals that meet the IRAS definition are exempt from GST. Jewellery and other gold that does not qualify carry GST at 9%."),
    ("Choose a seller", "Buy from a bank, a dealer registered with the Ministry of Law under the PSPM Act, or a jeweller. Check its address and buy back terms."),
    ("Compare the premium over the gold value", "Convert each quote into a percentage above the value of the pure gold it contains, using the day's price per gram."),
    ("Check purity, weight and refiner", "For bars, check the refiner's mark, the fineness and the weight. For jewellery, ask for the purity and weight on the receipt."),
    ("Pay by a traceable method", "Dealers must report cash payments above S$20,000, so bank transfer or card leaves a clearer record."),
    ("Keep the invoice and any assay card", "You will need them when you sell and to show what you bought."),
]


def _sg_when():
    from registry import REF
    return REF["updated"].strftime("%d %B %Y").lstrip("0") if REF else ""


def _sg_ref_line():
    """Dated answer-first gold value per gram in SGD (A41, queue row 78); empty without a reference price."""
    from registry import REF, ref_has, money_ref, OZT_G
    if not REF or not ref_has("SGD"):
        return ""
    pg = REF["oz"] / OZT_G
    return (f'<p>To check a quote, compare it with the gold value at the last reported spot price ({_sg_when()}): 999 gold {money_ref(pg * 0.999, "SGD")} per gram, '
            f'916 gold {money_ref(pg * 0.916, "SGD")} per gram, and the gold in a 1 oz coin {money_ref(pg * OZT_G, "SGD", 0)}. '
            'Shops sell above these figures and buy back below them. The <a href="/gold-price/sgd/">gold price in Singapore today</a> page shows the live rate for every purity.</p>')


guide("how-to-buy-gold-in-singapore", "How to Buy Gold in Singapore: GST, 916 Jewellery, Dealers", "Buying gold in Singapore",
      "How to buy gold in Singapore: GST free investment bars and coins, 9% GST on 916 jewellery, registered dealers and how to check a quote against the gold value.",
      "mark", 9, live("SGD", "Singapore") + EX + f'''
<p><strong>In Singapore, gold bars, wafers and qualifying coins of at least 99.5% purity count as investment precious metals (IPM) and have been exempt from GST since 1 October 2012.</strong> Gold jewellery, including 916 pieces, does not qualify and carries GST at 9%. You can buy from banks, dealers registered with the Ministry of Law, and jewellers, or hold a gold fund listed on SGX through a broker.</p>
{_sg_ref_line()}

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _sg_steps)}</ol>

<h2>GST: what counts as investment gold</h2>
<p>The Inland Revenue Authority of Singapore (IRAS) sets out the rules in its e-Tax guide on the GST exemption of investment precious metals (twentieth edition, published 30 January 2026). The exemption was announced in Budget 2012 and took effect on 1 October 2012. According to IRAS, gold counts as IPM when it is a bar, ingot, wafer or coin that meets these conditions:</p>
<ul>
<li>it is gold of at least 99.5% purity;</li>
<li>bars, ingots and wafers are made by a refiner on the current or former LBMA Good Delivery list, or one endorsed by Enterprise Singapore, and bear an accepted mark such as the refiner's hallmark;</li>
<li>it is not a decorative or collector's item: IRAS gives bars with a hole or hanger and odd shaped pieces as examples that do not qualify;</li>
<li>coins must be, or have been, legal tender in their country of origin and appear on the IRAS list of qualifying coins, and proof and numismatic versions are excluded.</li>
</ul>
<p>The IRAS coin list includes the Singapore Lion, Canadian Maple Leaf, Austrian Philharmonic, American Buffalo, Australian Kangaroo Nugget, Chinese Panda, Mexican Libertad, UK Britannia and Malaysia's Kijang Emas, among others. IRAS names jewellery, scrap and numismatic coins as examples of gold that is not IPM. A sale of non IPM gold is a taxable supply, so a GST registered seller charges GST on it. IRAS confirms the standard GST rate has been 9% since 1 January 2024. Check the current e-Tax guide on the IRAS website before relying on these details.</p>
{tbl(["Item", "IPM?", "GST on purchase from a GST registered seller"], [
    ["Bar or wafer, 99.5% or more, LBMA Good Delivery refiner", "Yes", "Exempt"],
    ["Bullion coin on the IRAS list, 99.5% or more", "Yes", "Exempt"],
    ["Proof or numismatic coin", "No", "9% GST"],
    ["Bar with a hole, hanger or decorative shape", "No", "9% GST"],
    ["916 (22K) jewellery", "No", "9% GST"],
    ["Scrap gold", "No", "9% GST"],
], "GST treatment of gold in Singapore")}

<h2>Bringing gold into Singapore</h2>
<p>Singapore Customs says IPM imported for personal use is exempt from GST. Up to 0.5 kg in total needs no permit. Above 0.5 kg, a GST relief permit (an In-Non Payment permit) is needed before you import, and travellers should use the red channel on arrival and declare the metal with invoices and purity certificates. The Customs page (last updated 28 May 2026) sets different rules for other routes:</p>
{tbl(["How the IPM arrives", "Customs permit"], [
    ["Hand carried for personal use, 0.5 kg or less", "Not needed"],
    ["Hand carried for personal use, more than 0.5 kg", "GST relief permit, obtained before import"],
    ["By post", "Not needed"],
    ["By air freight, value (CIF) S$400 or less", "Not needed"],
    ["By air freight, value above S$400", "GST relief permit"],
    ["By sea or land freight, any value", "GST relief permit"],
], "Singapore Customs permits for importing investment precious metals")}
<p>Whether an item counts as IPM is decided by the IRAS rules above. Confirm the current rules with Singapore Customs before you travel or ship.</p>

<h2>Dealer rules under the PSPM Act</h2>
<p>Dealers in precious stones and precious metals are regulated by the Anti-Money Laundering and Countering the Financing of Terrorism Division of the Ministry of Law, under the Precious Stones and Precious Metals (Prevention of Money Laundering, Terrorism Financing and Proliferation Financing) Act 2019, known as the PSPM Act. Regulated dealers must register unless exempt, for example pawnbrokers and firms regulated by the Monetary Authority of Singapore. According to the Singapore Police Force, a regulated dealer must file a cash transaction report when it receives more than S$20,000 in cash or cash equivalent from a customer, including two or more sales to the same customer on the same day that add up to more than S$20,000. The Ministry of Law's page on transaction based requirements (updated 2026) says the report goes to the Suspicious Transaction Reporting Office within 15 business days. Expect identity checks on large purchases. The Ministry of Law publishes the complete list of registered dealers, and a separate table of suspended and cancelled ones, on its AML/CFT Division website, so you can check a seller's name before you pay. Exempt sellers, such as pawnbrokers, are not on that list.</p>

<h2>Where to buy gold in Singapore</h2>
<ul>
<li><strong>Banks.</strong> Some banks sell physical bars and coins, gold savings accounts held in grams, and gold certificates. Our guide to <a href="/guides/how-to-sell-a-gold-certificate/">selling a gold certificate</a> explains how those holdings are sold back to the issuer. UOB, for example, states that its gold and silver investments are not insured under the Deposit Insurance Scheme. For silver, the <a href="/silver-price/sgd/">silver price today in Singapore</a> gives the metal value per ounce and kilo in Singapore dollars. Read the terms on storage, conversion to physical metal and the buy and sell spread. Our guide to <a href="/guides/how-to-buy-gold-from-a-bank/">buying gold from a bank</a> compares what banks in five countries publish.</li>
<li><strong>Bullion dealers.</strong> Sell bars and coins, often with published buy back prices and storage options. Check registration, address, and delivery and insurance terms. See <a href="/guides/how-to-buy-gold-bars/">how to buy gold bars</a>.</li>
<li><strong>Jewellers.</strong> Sell 916 and 999 jewellery, priced on the gold plus a workmanship charge and GST.</li>
<li><strong>Gold funds on SGX.</strong> SPDR Gold Shares is cross listed on the Singapore Exchange, with a US dollar line (code O87) and a Singapore dollar line (code GSD), according to its issuer. You buy units through a broker, and you do not hold metal yourself. See <a href="/guides/gold-etfs-explained/">gold ETFs explained</a>.</li>
</ul>

<h2>916 jewellery</h2>
<p>916 gold is 22 karat: 91.6% pure gold. 999 gold is 24 karat, at least 99.9% pure. These standard purity figures are listed on our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page, and <a href="/guides/what-is-916-gold/">what is 916 gold</a> explains the alloy. Jewellery is not IPM, so the price normally includes the gold value, a workmanship charge and 9% GST. Ask for a receipt that states the purity, weight and each charge.</p>
<p>At our example price, 10 g of 916 gold contains gold worth {money(10 * g(22, "SGD"), "SGD")}. If a jeweller adds a workmanship charge of S$150, the price before GST is {money(10 * g(22, "SGD") + 150, "SGD")}, and with 9% GST the total is {money((10 * g(22, "SGD") + 150) * 1.09, "SGD")}. Our <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> runs the same sum with today's rate.</p>

<h2>Comparing prices</h2>
<p>A 1 oz bullion coin contains 31.1035 g of pure gold, worth {money(OZT * g(24, "SGD"), "SGD")} at our example price. If a dealer asks {money(OZT * g(24, "SGD") * 1.04, "SGD")}, the premium is 4%. Because qualifying coins and bars are GST exempt, there is no GST to add on top. Compare sellers on the premium and on their buy back price, since the gap between the two is your round trip cost. Our guide to the <a href="/guides/gold-premium-over-spot/">premium over spot</a> shows the method, and the <a href="/gold-price/sgd/">gold price in Singapore dollars</a> page gives today's rate per gram and ounce.</p>
{tbl(["Item", "Pure gold", "Gold value at our example price"], [
    ["1 g bar, 999.9", "1 g", money(g(24, "SGD"), "SGD")],
    ["10 g bar, 999.9", "10 g", money(10 * g(24, "SGD"), "SGD")],
    ["1 oz coin or bar", "31.1035 g", money(OZT * g(24, "SGD"), "SGD")],
    ["100 g bar, 999.9", "100 g", money(100 * g(24, "SGD"), "SGD")],
    ["10 g of 916 jewellery", "9.16 g", money(10 * g(22, "SGD"), "SGD")],
], "Gold content and example value of common items in SGD")}

<h2>Storage and safety</h2>
<p>Bars and coins kept at home need a safe and suitable insurance, while bank and dealer storage comes with fees and terms you should read. Our guide to <a href="/guides/how-to-store-gold-safely/">storing gold safely</a> covers the options, and <a href="/guides/how-to-spot-fake-gold-bars/">how to spot fake gold bars</a> lists the checks to make on delivery. For decisions about how much to hold, speak to a licensed financial adviser.</p>''',
      faqs=[("Is there GST on gold in Singapore?", "Investment precious metals, meaning gold bars, wafers and listed coins of at least 99.5% purity from approved refiners, have been exempt from GST since 1 October 2012. Jewellery and other gold that does not qualify carries GST at 9%."),
            ("Is 916 gold jewellery GST free in Singapore?", "No. IRAS lists jewellery as an example of gold that is not an investment precious metal, so GST at 9% applies when it is sold by a GST registered business."),
            ("Do gold dealers in Singapore need a licence?", "Dealers in precious stones and precious metals must register with the Ministry of Law under the PSPM Act unless they are exempt, such as pawnbrokers and firms regulated by the Monetary Authority of Singapore."),
            ("Can I pay cash for gold in Singapore?", "Yes, but a regulated dealer must file a cash transaction report when it receives more than S$20,000 in cash or cash equivalent from a customer, including several same day sales to that customer."),
            ("How much gold can I bring into Singapore?", "According to Singapore Customs, investment precious metals for personal use up to 0.5 kg need no permit. Above 0.5 kg a GST relief permit is needed. Check the current rules before travel.")],
      tools=[("/gold-price/sgd/", "Gold price in Singapore dollars"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator")],
      keyfigs=[("IPM minimum gold purity", "99.5%"), ("GST on jewellery", "9%"), ("Cash report threshold", "Above S$20,000")],
      howto=_sg_steps, date="2026-12-08", updated="2026-12-27", cat="howto",
      sources=[("IRAS: GST Guide on Exemption of Investment Precious Metals, twentieth edition (30 January 2026)", "https://www.iras.gov.sg/media/docs/default-source/e-tax/gst-guide-on-exemption-of-investment-precious-metals7f0062ff-780a-4a53-90fa-e1f3b1e25770.pdf"),
               ("Singapore Customs: Importing Investment Precious Metals", "https://www.customs.gov.sg/doing-business/import-operations/import-procedures/importing-investment-precious-metals/"),
               ("Ministry of Law, AML/CFT Division: Regulatory Regime", "https://acd.mlaw.gov.sg/regulated-dealers/regulatory-regime/"),
               ("Ministry of Law, AML/CFT Division: Transaction-Based Requirements", "https://acd.mlaw.gov.sg/compliance/transaction-based-requirements/"),
               ("Singapore Police Force: Cash Transaction Reporting for precious stones and precious metals dealers", "https://www.police.gov.sg/advisories/commercial-crimes/suspicious-transaction-reporting-office/cash-transaction-reporting"),
               ("Ministry of Law, AML/CFT Division: List of Registered Dealers", "https://acd.mlaw.gov.sg/regulated-dealers/list-of-registered-dealers/")])
